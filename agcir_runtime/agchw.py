"""AGC のハードウェアの口（argus_agc_to_python_design.md §5.6 決定 F IR-INPUT）。言語の定義（`agc_isa.yaml` の
vectors・rupt・counters）から作る。IR の解釈器と書き出したコードの両方が同じものを使う（確かめ 2・3 の両側で同じ模型）。

命令の間（`between`）で: 入力の列の出来事を当て、計数器を刻み、割り込みを受ける。
- 前提 RUPT-TAKE: 受けるのは INHINT でない・割り込みの中でない・A があふれていない・直前が INDEX・EXTEND でないとき。
  優先は入口の並び（T6RUPT が最も高い）。受けたら ZRUPT ← 次の CPU の番地 ＋ 1、BRUPT は「次の命令」（読めば穴）
- 前提 COUNTER-TICK: 計数器は命令の間で刻む（周期を盗まない）。あふれは 0 に戻り、行き先の割り込み／次の計数器へ
- RESUME: BRUPT を書いていなければ次の命令へ、書いていればその語を命令として実行する（原文 `WHIMPER`）
"""

from __future__ import annotations

from typing import Any

from .agcmem import cpu_of
from .machine import Hole


class Stop(Exception):
    """入力の列の時計の上限に来た。"""

    def __init__(self, pc: int):
        self.pc = pc


class Hardware:
    def __init__(self, spec: dict[str, Any]):
        self.vectors: dict[str, int] = dict(spec.get("vectors") or {})
        self.order = [n for n, _ in sorted(self.vectors.items(), key=lambda kv: kv[1])]
        r = spec.get("rupt") or {}
        self.zrupt, self.brupt = r.get("zrupt"), r.get("brupt")
        self.counters: list[dict[str, Any]] = [dict(c) for c in spec.get("counters") or []]
        self.by_name = {c["name"]: c for c in self.counters}
        self.events: list[tuple] = []
        self.until: int | None = None
        self.pending: set[str] = set()
        self.inhint = False
        self.in_rupt = False
        self.rupt_pc = 0
        self.ticks = {c["name"]: 0 for c in self.counters}
        self.masks: dict[int, int] = {int(c): int(m) for c, m in (spec.get("channels") or {}).items()}

    def chan_mask(self, c: int) -> int:
        return self.masks.get(c, 0xFFFF)

    # --- 入力の列 ---
    def load(self, events: list[tuple], until: int | None) -> None:
        self.events = sorted(events, key=lambda e: e[0])
        self.until = until

    def _tick_time(self, c: dict[str, Any], k: int) -> int:
        n, d = c["every"]
        pn, pd = c.get("phase") or (0, 1)
        return (k * n * pd + pn * d) // (d * pd) if c.get("every") else 1 << 62

    def _bump(self, m, name: str) -> None:
        c = self.by_name[name]
        v = m.mem.get(c["addr"], 0) + 1
        if v >= 0o40000:                      # あふれ: 0 に戻る
            v = 0
            if c.get("rupt"):
                self.pending.add(c["rupt"])
            if c.get("carry"):
                self._bump(m, c["carry"])
        m.mem[c["addr"]] = v

    def _dinc(self, m, c: dict[str, Any]) -> None:
        """0 へ向けて 1 つ（前提 TIME6-DINC）。enable のビットが下りていれば刻まない。±0 で刻むと割り込みを受け、ビットを下ろす。"""
        ch, bit = (int(x, 0) if isinstance(x, str) else int(x) for x in c["enable"])
        if not m.chan.get(ch, 0) & bit:
            return
        from .ones import add15

        v = m.mem.get(c["addr"], 0) & 0o77777
        if v in (0, 0o77777):
            if c.get("rupt"):
                self.pending.add(c["rupt"])
            m.chan_write(ch, m.chan.get(ch, 0) & ~bit)
            return
        m.mem[c["addr"]] = add15(v, 1) if v & 0o40000 else add15(v, 0o77776)

    def between(self, m, pc: int, hold: bool) -> int:
        while self.events and self.events[0][0] <= m.clock:
            e = self.events.pop(0)
            if e[1] == "chan":
                m.chan[e[2]] = e[3]
                m.effect("input_chan", e[2], e[3])
            elif e[1] == "rupt":
                self.pending.add(e[2])
                m.effect("input_rupt", e[2])
        for c in self.counters:
            if not c.get("every"):
                continue
            while self._tick_time(c, self.ticks[c["name"]] + 1) <= m.clock:
                self.ticks[c["name"]] += 1
                if c.get("count") == "dinc":
                    self._dinc(m, c)
                else:
                    self._bump(m, c["name"])
        if self.until is not None and m.clock >= self.until:
            raise Stop(pc)
        if not self.pending or hold or self.inhint or self.in_rupt:
            return pc
        from .ones import overflow

        if overflow(m.mem.get(0, 0) & 0xFFFF):
            return pc
        name = next(n for n in self.order if n in self.pending)
        self.pending.discard(name)
        self.in_rupt, self.rupt_pc = True, pc
        m.mem[self.zrupt] = cpu_of(pc) + 1
        m.mem.pop(self.brupt, None)
        m.effect("rupt", name)
        return self.vectors[name]

    def resume(self, m) -> int:
        """BRUPT の語を命令として実行する。割り込みで退避した「次の命令」のままなら、そこへ戻る。割り込みの外でも同じ
        （原文 WHIMPER は BRUPT に語を置いて RESUME で ENEMA へ行く）。"""
        was = self.in_rupt
        self.in_rupt = False
        if self.brupt in m.mem:
            return m.exec_data(self.brupt)
        if not was:
            raise Hole("resume_no_brupt", "BRUPT に語が無い RESUME")
        return self.rupt_pc

    def effect(self, kind: str, *x) -> None:
        if kind == "interrupts":
            self.inhint = not x[0]

