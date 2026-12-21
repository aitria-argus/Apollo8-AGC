"""作用の族 `agcmem`（AGC の記憶の窓）の実行時の部品 —— Python（argus_agc_to_python_design.md §5.3.1 AGC-LAYOUT 改）。

命令が指す番地は CPU の番地（12 ビット）で、窓（`1400`〜`1777` は消去可能の束 EBANK、`2000`〜`3777` は固定の束 FBANK
＋超束）を通して記憶の本当の置き場（物理の番地）を引く。物理の番地は組み立ての規則の置き場のまま
（消去可能は 0〜3777、固定の固定は 4000〜7777、ほかの固定の束は 10000 ＋ 束 × 2000）。

束のレジスタ EBANK（3）・FBANK（4）・BBANK（6）は互いに写り合う（どれかを書くと残りも変わる）。
消去可能の語を命令として実行すると（`TC` で消去可能へ飛ぶ —— 戻り番地を入れた変数）、語は命令の語として読まれる。
命令の番号が 0（`TC`）のときだけ IR で写す。ほかは穴。
"""

from __future__ import annotations

EBANK, FBANK, BBANK = 3, 4, 6
FF = {2: 0o4000, 3: 0o6000}


def bank_base(bank: int) -> int:
    return FF.get(bank, 0o10000 + bank * 0o2000)


def phys_bank(p: int) -> int | None:
    """物理の番地 → 固定の束（消去可能なら None）。"""
    if p < 0o4000:
        return None
    if p < 0o10000:
        return 2 if p < 0o6000 else 3
    return (p - 0o10000) // 0o2000


def decode(table: dict[str, list], w: int, extend: bool) -> tuple[str, str, int] | None:
    """語 → (命令, 意味, オペランド K)。表は言語の定義の decode（上から最初に合う行）。合わなければ None。"""
    for v, mask, op, sem, plus, kmask in table.get("extend" if extend else "basic") or []:
        if w & mask == v:
            return op, sem, (w & kmask) - plus
    return None


class MMU:
    def __init__(self, super_chan: int = 7, super_bit: int = 0o100, decode: dict[str, list] | None = None):
        self.super_chan = super_chan
        self.super_bit = super_bit
        self.decode = decode or {}

    def reword(self, m, word: int, extend: bool, sem: str) -> tuple[str, int] | None:
        """INDEX の後の命令（§5.7 決定 G）: 組み立てた語 ＋ 索引（15 ビットの 1 の補数の足し算）を解く。静的な命令と同じ意味なら
        None（番地 ＋ 索引のまま）。違えば (解いた命令, K)。索引はここで使い切る"""
        if not m.idx:
            return None
        iw = m.idx if m.idx >= 0 else (~(-m.idx)) & 0x7FFF
        w = word + iw
        if w > 0x7FFF:
            w = (w & 0x7FFF) + 1                            # 回り込みのけた上がり
        d = decode(self.decode, w, extend)
        if d is None:
            from .machine import Hole

            raise Hole("reword_unknown", f"INDEX で変えた語 {oct(w)} を解けない")
        if d[1] == sem:
            return None
        m.idx = 0
        return d[0], d[2]

    def fbank(self, m) -> int:
        b = (m.mem.get(FBANK, 0) >> 10) & 0o37
        if b >= 0o30 and m.chan.get(self.super_chan, 0) & self.super_bit:
            b += 0o10
        return b

    def phys(self, m, cpu: int) -> int:
        """CPU の番地 → 物理の番地（今の束のレジスタで）。窓の外はそのまま。"""
        if 0o1400 <= cpu <= 0o1777:
            return ((m.mem.get(EBANK, 0) >> 8) & 7) * 0o400 + (cpu - 0o1400)
        if 0o2000 <= cpu <= 0o3777:
            return bank_base(self.fbank(m)) + (cpu - 0o2000)
        return cpu

    def on_write(self, m, a: int, v: int) -> None:
        """束のレジスタは写り合う。"""
        if a == BBANK:
            m.mem[FBANK] = v & 0o76000
            m.mem[EBANK] = (v & 7) << 8
        elif a == FBANK:
            m.mem[BBANK] = (v & 0o76000) | (m.mem.get(BBANK, 0) & 7)
        elif a == EBANK:
            m.mem[BBANK] = (m.mem.get(BBANK, 0) & 0o76000) | ((v >> 8) & 7)

    def exec_data(self, m, p: int) -> int | None:
        """消去可能の物理の番地 p を命令として実行する: 語が TC（命令の番号 0）なら飛び先の物理の番地。ほかは None。
        TC は命令の番地に置いたときと同じく Q ← この語の CPU の番地 ＋ 1（原文 RESTARTS の `TC GOLOC -1` —— 語 `TC FINDVAC`
        の戻り先が GOLOC で、FINDVAC は `INDEX Q`・`DCA 0` で GOLOC の 2CADR を読む）。レジスタへの TC（番地 < 8）は作っていない"""
        v = m.mem.get(p)
        if v is None:
            return None
        if v >> 12 == 1 and (v & 0o7777) >= 0o2000:     # TCF（命令の番号 1 で番地が消去可能の外 —— 内なら CCS）。Q は変えない
            return self.phys(m, v & 0o7777)             # 原文 ARCCOS の `TS ESCAPE`（語 LDANZIG = TCF DANZIG）→ `TC ESCAPE`
        if v >> 12 or v < 8:
            return None
        m.write16(2, cpu_of(p) + 1)
        return self.phys(m, v)


def cpu_of(p: int) -> int:
    """物理の番地 → CPU の番地（窓の中なら窓の番地）。"""
    if p <= 0o1377:
        return p
    if p <= 0o3777:
        return 0o1400 + (p & 0o377)
    if p < 0o10000:
        return p
    return 0o2000 + (p - 0o10000) % 0o2000


def cadr(p: int) -> int:
    """物理の番地 → 完全な番地（固定の固定はそのまま、ほかは 束 × 2000 ＋ ずれ）。"""
    b = phys_bank(p)
    if b is None or b in FF:
        return p
    off = (p - 0o10000) % 0o2000
    return ((b if b < 0o40 else b - 0o10) << 10) | off     # 0o40 から上は超束（BBCON の超束のビットと組で）


def fbank_of_cadr(c: int, cur: int) -> int:
    """完全な番地 c へ入るための FBANK の値（16 ビットの形）。固定の固定なら今のまま。超束（束 40〜）は CADR では 30〜37 と同じ
    —— どちらかは今の超束のビット（チャンネル 7）が決める。だから CADR を物理の番地に直さず、FBANK と窓の番地で入る（前提 INTERP-SUPERBANK）"""
    if 0o4000 <= c < 0o10000:
        return cur
    v = c & 0o76000
    return v | ((v & 0o40000) << 1)


def window_of_cadr(c: int) -> int:
    """完全な番地 c の CPU の番地（固定の固定はそのまま、ほかは窓 2000〜3777）。"""
    if 0o4000 <= c < 0o10000:
        return c
    return 0o2000 + (c & 0o1777)


def phys_of_cadr(c: int) -> int:
    """完全な番地 → 物理の番地。"""
    if 0o4000 <= c < 0o10000:
        return c
    return bank_base(c >> 10) + (c & 0o1777)


def ebank_reg(p: int, cur: int) -> int:
    """物理の番地 p を指すための EBANK の値（窓の外なら今のまま）。"""
    return (p >> 8) << 8 if 0o1400 <= p <= 0o3777 else cur


def fbank_reg(p: int, cur: int) -> int:
    """物理の番地 p を指すための FBANK の値（固定の固定・消去可能なら今のまま）。レジスタの 16 ビットの形で返す
    （cur も読んだ 16 ビットの形）—— 束 20 から上は 15 ビットの最上位が立つので、15 ビットのまま 16 ビットの書き込みに渡すと
    あふれと読まれて落ちる（束 22 の SGNAGREE へ RTB で入ると束 2 になっていた）"""
    b = phys_bank(p)
    if b is None or b in FF:
        return cur
    v = (b if b < 0o40 else b - 0o10) << 10
    return v | ((v & 0o40000) << 1)
