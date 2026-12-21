"""型の族 `ones`（1 の補数の整数）の実行時の部品 —— Python（argus_agc_to_python_design.md §5.2）。

IR の解釈器と、書き出した Python の両方がこれを使う（書き出す Python に同梱する。Argus の他のモジュールを import しない）。
語は Python の int で持つ: 15 ビットの語は 0..0x7FFF（最上位＝符号）、16 ビットの語は 0..0xFFFF（最上位＝本当の符号 S2、
その次＝あふれの符号 S1）。言語の名前でなく表現（1 の補数・幅・あふれの印）で持つ。
"""

M14 = 0x3FFF
M15 = 0x7FFF
M16 = 0xFFFF


def ext16(w15: int) -> int:
    """15 → 16 ビット（符号を S1 へ写す）。"""
    w15 &= M15
    return w15 | ((w15 & 0x4000) << 1)


def corr15(w16: int) -> int:
    """16 → 15 ビット（あふれを直す: 符号は S2、下の 14 ビットはそのまま）。"""
    w16 &= M16
    return ((w16 >> 1) & 0x4000) | (w16 & M14)


def overflow(w16: int) -> int:
    """あふれ: +1（正のあふれ）・-1（負のあふれ）・0（無し）。"""
    s2, s1 = (w16 >> 15) & 1, (w16 >> 14) & 1
    return 0 if s2 == s1 else (1 if s2 == 0 else -1)


def add16(a: int, b: int) -> int:
    """16 ビットの 1 の補数の足し算（桁の回り込み）。"""
    s = (a & M16) + (b & M16)
    if s > M16:
        s = (s & M16) + 1
    return s & M16


def add15(a: int, b: int) -> int:
    s = (a & M15) + (b & M15)
    if s > M15:
        s = (s & M15) + 1
    return s & M15


def neg16(a: int) -> int:
    return (~a) & M16


def neg15(a: int) -> int:
    return (~a) & M15


def plus_one16(sign: int) -> int:
    """あふれの向きの ±1（16 ビット）。"""
    return 1 if sign > 0 else neg16(1)


def value15(w: int) -> int:
    """15 ビットの語 → 符号つきの数（-0 は 0）。"""
    w &= M15
    return -((~w) & M14) if w & 0x4000 else w


def is_neg15(w: int) -> bool:
    return bool(w & 0x4000)


def from_value15(v: int) -> int:
    """符号つきの数 → 15 ビットの語（0 は +0）。"""
    return (v & M14) if v >= 0 else neg15((-v) & M14)


def mul15(a15: int, b15: int) -> tuple[int, int]:
    """15 × 15 → 倍語（上の語・下の語。どちらも 15 ビット）。符号は 2 つの符号ビットの排他的論理和（前提 MP-SIGN）。"""
    ma = a15 & M14 if not is_neg15(a15) else (~a15) & M14
    mb = b15 & M14 if not is_neg15(b15) else (~b15) & M14
    p = ma * mb
    hi, lo = (p >> 14) & M14, p & M14
    if is_neg15(a15) != is_neg15(b15):
        return neg15(hi), neg15(lo)
    return hi, lo


def dabs15(w: int) -> int:
    """減らした絶対値（|w| - 1、|w| が 0 なら +0）。"""
    m = w & M14 if not is_neg15(w) else (~w) & M14
    return m - 1 if m >= 1 else 0


def ccs_case(w: int) -> int:
    """CCS の飛び: 0 = 正、1 = +0、2 = 負、3 = -0。"""
    w &= M15
    if w == 0:
        return 1
    if w == M15:
        return 3
    return 2 if is_neg15(w) else 0


def mul_hi(a15: int, b15: int) -> int:
    return mul15(a15, b15)[0]


def mul_lo(a15: int, b15: int) -> int:
    return mul15(a15, b15)[1]


def and16(a: int, b: int) -> int:
    return a & b & M16


def eq(a: int, b: int) -> int:
    return int(a == b)


def is_zero16(w16: int) -> int:
    """±0（あふれの無い 16 ビット）。"""
    return int((w16 & M16) in (0, M16))


def is_neg16(w16: int) -> int:
    return (w16 >> 15) & 1


def or16(a: int, b: int) -> int:
    return (a | b) & M16


def xor16(a: int, b: int) -> int:
    return (a ^ b) & M16


def msu15(a15: int, k15: int) -> int:
    """番地の差（2 の補数の 15 ビットで引き、負なら 1 の補数へ直す）。"""
    d = ((a15 & M15) - (k15 & M15)) & M15
    return (d - 1) & M15 if d & 0x4000 else d


def dim15(w: int) -> int:
    """絶対値を 1 減らす（±0 はそのまま）。"""
    w &= M15
    if w in (0, M15):
        return w
    return add15(w, neg15(1)) if not is_neg15(w) else add15(w, 1)


def aug15(w: int) -> int:
    """絶対値を 1 増やす（+0 は +1、-0 は -1）。"""
    w &= M15
    return add15(w, 1) if not is_neg15(w) else add15(w, neg15(1))


def dv(a15: int, l15: int, k15: int) -> int:
    """倍語 (A,L) ÷ K。商と余りを 1 つの数に詰める（商 << 15 | 余り）。定義の外（|被除数| ≥ |除数|・除数 ±0）は -1。
    商の符号は被除数と除数の符号の排他的論理和、余りの符号は被除数の符号（前提 DV-RANGE）。"""
    va, vl, vk = value15(a15), value15(l15), value15(k15)
    neg_d = is_neg15(a15) if va != 0 else is_neg15(l15)
    n = abs(va) * 16384 + abs(vl) * (1 if (vl < 0) == (va < 0) or va == 0 else -1)
    if vk != 0 and n == abs(vk) * 16384:                 # |被除数| = |除数|: 商は ±37777、余りは除数の大きさ（前提 DV-EQUAL）
        qw = M14 if neg_d == is_neg15(k15) else neg15(M14)
        rw = neg15(abs(vk) & M14) if neg_d else abs(vk) & M14
        return (qw << 15) | rw
    if vk == 0 or n > abs(vk) * 16384:
        return -1
    q, r = divmod(n, abs(vk))
    qw = from_value15(-q) if neg_d != is_neg15(k15) else from_value15(q)
    rw = neg15(r & M14) if neg_d else r & M14
    if neg_d != is_neg15(k15) and q == 0:
        qw = M15
    return (qw << 15) | rw


def dv_q(packed: int) -> int:
    return (packed >> 15) & M15


def dv_r(packed: int) -> int:
    return packed & M15


def zero15(w: int) -> int:
    """書いても +0 のまま（AGC の番地 7 —— 前提 ZERO-REG）。"""
    return 0


def cyr15(w: int) -> int:
    """右へ 1 つ回す（いちばん下のビットが符号の位置へ）。"""
    w &= M15
    return (w >> 1) | ((w & 1) << 14)


def sr15(w: int) -> int:
    """右へ 1 つずらす（符号はそのまま）。"""
    w &= M15
    return (w >> 1) | (w & 0x4000)


def cyl15(w: int) -> int:
    """左へ 1 つ回す（符号のビットがいちばん下へ）。"""
    w &= M15
    return ((w << 1) & M15) | (w >> 14)


def edop15(w: int) -> int:
    """右へ 7 つずらし、下の 7 ビットだけを残す（2 つ目の解釈命令の取り出し）。"""
    return ((w & M15) >> 7) & 0x7F


def tp_sign(a: int, b: int, c: int) -> int:
    """三倍精度の符号（最初の 0 でない語の符号）: 1 正・0 ゼロ・-1 負。"""
    for w in (a, b, c):
        k = ccs_case(w)
        if k == 0:
            return 1
        if k == 2:
            return -1
    return 0


def flag_mask(n: int) -> int:
    """フラグの番号 → 語の中のビット（左から n%15 番目）。"""
    return 1 << (14 - n % 15)


def or15(a: int, b: int) -> int:
    return (a | b) & M15


def andnot15(a: int, b: int) -> int:
    return a & ~b & M15


def xor15(a: int, b: int) -> int:
    return (a ^ b) & M15


def mul16(a16: int, b15: int) -> tuple[int, int]:
    """16 ビットの A（あふれのまま）× 15 ビット → 倍語（上の語・下の語、15 ビット）。A の大きさは S1 を含む 15 ビット（前提 MP-A16）。"""
    a16 &= M16
    neg_a = bool(a16 & 0x8000)
    ma = ((~a16) & 0x7FFF) if neg_a else a16 & 0x7FFF
    mb = b15 & M14 if not is_neg15(b15) else (~b15) & M14
    p = ma * mb
    hi, lo = (p >> 14) & M15, p & M14
    if neg_a != is_neg15(b15):
        return neg15(hi), neg15(lo)
    return hi, lo


def mul16_hi(a16: int, b15: int) -> int:
    return mul16(a16, b15)[0]


def mul16_lo(a16: int, b15: int) -> int:
    return mul16(a16, b15)[1]


def aug16(w: int) -> int:
    """絶対値を 1 増やす、16 ビットのまま（A・Q ではあふれになる。INCR と同じ幅。前提 AUG-WIDTH）。符号は 16 ビット目。"""
    w &= M16
    return add16(w, 1) if not w & 0x8000 else add16(w, neg16(1))


def dim16(w: int) -> int:
    """絶対値を 1 減らす、16 ビットのまま（±0 はそのまま）。"""
    w &= M16
    if w in (0, M16):
        return w
    return add16(w, neg16(1)) if not w & 0x8000 else add16(w, 1)
