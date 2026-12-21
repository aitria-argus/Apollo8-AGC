"""作用の族（記憶・番地・模擬の時計・索引）の実行時の部品 —— Python（argus_agc_to_python_design.md §5.2・§5.3.1）。

IR の解釈器と、書き出した Python の両方がこれを使う（書き出す Python に同梱する）。読めない所・言語の定義の外へ出る所は
`Hole` で止める（近い形に置き換えない）。
"""

from __future__ import annotations


class Hole(Exception):
    """実行時の穴（型・理由）。呼ぶ側は判定 incomplete に数える。"""

    def __init__(self, kind: str, detail: str = ""):
        super().__init__(f"{kind}: {detail}")
        self.kind = kind
        self.detail = detail


class Machine:
    """記憶（番地 → 語）・幅 16 の番地・読み出し専用の番地・模擬の時計・索引・作用の記録。"""

    def __init__(self, init: dict[int, int], wide: frozenset[int], fixed: frozenset[int], code: frozenset[int],
                 regions: dict[int, tuple[int, int]], opaque: dict[int, str] | None = None,
                 editing: dict[int, str] | None = None, natural: frozenset[int] = frozenset(), mmu=None, hw=None):
        self.mem = dict(init)
        self.wide = wide            # 16 ビットの番地（A・L・Q）
        self.fixed = fixed          # 読み出し専用の番地（固定の定数）
        self.code = code            # 命令の番地（データとして読まない）
        self.regions = regions      # 番地 → その番地の領域（始め・終わり）。索引の足し算が領域を出たら穴
        self.opaque = opaque or {}  # 中身を作らない語（番地の定数など）
        self.editing = editing or {}  # 書くと形を変える番地 → ones の操作の名前（AGC の CYR・SR・CYL・EDOP）
        self.natural = natural      # 番地の整数をそのまま持つ番地（語の幅で切らない）
        self.mmu = mmu              # CPU の番地 → 物理の番地の窓（AGC の束）。None なら同じ
        self.hw = hw                # ハードウェアの口（割り込み・計数器・入力の列）。None なら無い
        self.hold = False           # 直前の命令が次の命令へ索引を渡した（INDEX・EXTEND —— 割り込みを受けない）
        self.idx = 0
        self.clock = 0
        self.writes: dict[int, int] = {}
        self.effects: list[tuple] = []
        self.chan: dict[int, int] = {}   # 入出力のチャンネル（外から与える値）
        self.watch: set[int] = set()     # 書き込みを作用として記録する番地（境界の出力の口の計数器。argus_system_boundary_design.md S4）

    # --- 入出力 ---
    def chan_read(self, c: int) -> int:
        """チャンネルを読む（作用として記録）。値を与えていなければ穴。"""
        if c not in self.chan:
            raise Hole("channel_unset", f"チャンネル {oct(c)} に値が無い")
        v = self.chan[c]
        self.effect("chan_read", c, v)
        return v

    def chan_write(self, c: int, v: int) -> None:
        v &= 0xFFFF if self.hw is None else self.hw.chan_mask(c)
        self.chan[c] = v
        self.effect("chan_write", c, v)

    # --- 記憶 ---
    def addr(self, base: int) -> int:
        """命令のオペランドの番地（直前の INDEX の値を足す）。足した先が元の領域の外なら穴。"""
        if not self.idx:
            return base
        a = base + self.idx
        r = self.regions.get(base)
        if r is not None and not (r[0] <= a <= r[1]):
            raise Hole("index_leaves_region", f"{oct(base)} + {self.idx} は領域 {oct(r[0])}..{oct(r[1])} の外")
        return a

    def phys(self, a: int) -> int:
        return self.mmu.phys(self, a) if self.mmu is not None else a

    def read(self, a: int) -> int:
        a = self.phys(a)
        if a in self.code and a not in self.mem:
            raise Hole("code_word_read", f"命令の語 {oct(a)} をデータとして読んだ（組み立てた語が無い）")
        if a in self.opaque:
            raise Hole("address_constant", f"{self.opaque[a]} の語 {oct(a)} を読んだ（中身を作っていない）")
        if a not in self.mem:
            raise Hole("unassigned_read", f"値の無い番地 {oct(a)} を読んだ")
        return self.mem[a]

    def read16(self, a: int) -> int:
        """16 ビットで読む（16 ビットの番地はそのまま、15 ビットは符号を写す）。"""
        from .ones import ext16

        v = self.read(a)
        p = self.phys(a)
        return v if p in self.wide or p in self.natural else ext16(v)

    def read_raw(self, a: int) -> int:
        return self.read(a)

    def write_raw(self, a: int, v: int) -> None:
        """番地の整数をそのまま書く（語の幅で切らない）。"""
        a = self.phys(a)
        if a in self.fixed or a in self.code or a in self.opaque:
            raise Hole("fixed_write", f"読み出し専用の番地 {oct(a)} へ書いた")
        self.mem[a] = v
        self.writes[a] = v

    def index_value(self, a: int) -> int:
        """INDEX で足す値（番地の整数を持つ番地はそのまま、ほかは 15 ビットの符号つきの数）。"""
        from .ones import corr15, value15

        v = self.read16(a)
        return v if self.phys(a) in self.natural else value15(corr15(v))

    def reword(self, word: int, extend: int, sem: str) -> tuple[str, int] | None:
        """INDEX が次の命令の語を変えたか（§5.7）。変えていなければ None、変えていれば (解いた命令, K)。"""
        if not self.idx or self.mmu is None or not hasattr(self.mmu, "reword"):
            return None
        return self.mmu.reword(self, word, bool(extend), sem)

    def jump(self, cpu: int) -> int:
        """飛び先（CPU の番地）→ 物理の番地（今の束で）。"""
        return self.phys(cpu)

    def exec_data(self, p: int) -> int:
        """命令の無い物理の番地を命令として実行する（AGC: 消去可能の語が TC なら、その飛び先）。"""
        nxt = self.mmu.exec_data(self, p) if self.mmu is not None else None
        if nxt is None:
            raise Hole("no_instruction", f"番地 {oct(p)} に命令が無い")
        return nxt

    def write16(self, a: int, w16: int) -> None:
        """16 ビットの値を書く（15 ビットの番地へは、あふれを直して）。"""
        from .ones import corr15

        a = self.phys(a)
        if a in self.fixed or a in self.code or a in self.opaque:
            raise Hole("fixed_write", f"読み出し専用の番地 {oct(a)} へ書いた")
        if a in self.natural:
            self.mem[a] = w16
            self.writes[a] = w16
            if a in self.watch:
                self.effect("mem_write", a, w16)
            return
        v = w16 & 0xFFFF if a in self.wide else corr15(w16)
        if a in self.editing:
            from . import ones

            v = getattr(ones, self.editing[a])(v)
        self.mem[a] = v
        if self.mmu is not None:
            self.mmu.on_write(self, a, v)
        self.writes[a] = v
        if a in self.watch:
            self.effect("mem_write", a, v)

    def write15(self, a: int, w15: int) -> None:
        from .ones import ext16

        self.write16(a, ext16(w15) if a in self.wide else w15)

    # --- 時計・作用 ---
    def charge(self, mct: int) -> None:
        self.clock += mct

    def effect(self, *x) -> None:
        self.effects.append((self.clock, *x))
        if self.hw is not None:
            self.hw.effect(*x)

    # --- 命令の間・割り込みからの戻り ---
    def between(self, pc: int) -> int:
        """命令の間（入力の列・計数器・割り込み）。ハードウェアの口が無ければそのまま。"""
        return pc if self.hw is None else self.hw.between(self, pc, self.hold)

    def resume(self) -> int:
        if self.hw is None:
            raise Hole("interrupt_return", "割り込みの口が無い")
        return self.hw.resume(self)
