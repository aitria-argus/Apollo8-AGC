"""型の族 `nat`（番地の整数）の実行時の部品 —— Python。番地の足し算と、真偽の和。"""


def add(a: int, b: int) -> int:
    return a + b


def or_(a: int, b: int) -> int:
    return int(bool(a) or bool(b))


def sub(a: int, b: int) -> int:
    return a - b


def eq(a: int, b: int) -> int:
    """a ＝ b なら 1。"""
    return int(a == b)


def lt(a: int, b: int) -> int:
    return int(a < b)


def gt(a: int, b: int) -> int:
    return int(a > b)


def val15(w: int) -> int:
    """15 ビットの語 → 符号つきの数（-0 は 0）。"""
    w &= 0x7FFF
    return -((~w) & 0x3FFF) if w & 0x4000 else w


def work(a: int, fixloc: int, top: int) -> int:
    """top 未満の番地は作業域（fixloc から）の相対。"""
    return a + fixloc if 0 <= a < top else a
