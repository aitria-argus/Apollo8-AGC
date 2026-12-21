"""python -m agcir_program [入力の列の名前 | --keys 打鍵 | --list]

確かめで流した入力の列（inputs.json）か、電源投入の後に打つ打鍵（--keys V16N36E）を、書き出したコードと同梱の記憶
（image.json）で流し、出力の口の列と表示を出す。--keys の列は確かめで流した列ではない（確かめていない）。
"""

import json
import os
import sys

from agcir_runtime.machine import Hole
from . import program as P

HERE = os.path.dirname(__file__)


def _inputs():
    with open(os.path.join(HERE, "inputs.json"), encoding="utf-8") as f:
        return json.load(f)


def _num(d):
    return {int(k): v for k, v in d.items()}


def run_case(spec, c):
    m = P.load()
    m.watch = set(spec["watch"])
    m.mem.update(_num(c.get("mem") or spec["power_on"]["mem"]))
    m.chan.update(_num(c.get("chan") or spec["power_on"]["chan"]))
    if m.hw is not None:
        m.hw.load([tuple(e) for e in c["events"]], c["until"])
    try:
        P.run(m, c["entry"], c["stop"], c["max_steps"])
        stopped = None
    except Hole as h:
        stopped = f"{h.kind}: {h.detail}"
    return m, stopped


def display(writes):
    """出力の語の列 → 表示（PROG・VERB・NOUN・R1〜R3）。言語の定義の display が無ければ None。"""
    ds = P.HARDWARE.get("display")
    if not ds:
        return None
    code = {v: k for k, v in ds["digits"].items()}
    rows = {int(k): v for k, v in ds["rows"].items()}
    signs = {int(k): v for k, v in ds.get("signs", {}).items()}
    cell, sign = {}, {}
    for w in writes:
        row, flag, left, right = (w >> 11) & 0o17, (w >> 10) & 1, (w >> 5) & 0o37, w & 0o37
        if row not in rows:
            continue
        for name, v in zip(rows[row], (left, right)):
            if name:
                cell[name] = code.get(v, " ")
        if row in signs:
            reg, s = signs[row]
            if flag:
                sign[reg] = s
            elif sign.get(reg) == s:
                sign.pop(reg)
    def f(name, n):
        return "".join(cell.get(f"{name}.{i}", " ") for i in range(n))
    return [f"PROG {f('PROG', 2)}   VERB {f('VERB', 2)}   NOUN {f('NOUN', 2)}",
            *(f"{r}  {sign.get(r, ' ')}{f(r, 5)}" for r in ("R1", "R2", "R3"))]


def keys_case(spec, keys):
    """打鍵の文字列 → 入力の列（電源投入から GO で起こし、言語の定義の起こし方の時刻で打つ）。"""
    kb, t = P.HARDWARE.get("keyboard"), spec.get("keys")
    if not kb or not t:
        print("この書き出しには打鍵の口が無い", file=sys.stderr)
        return None
    bad = [k for k in keys if k not in kb["codes"]]
    if bad:
        print(f"打てないキー {bad}（使えるのは {''.join(kb['codes'])}）", file=sys.stderr)
        return None
    ev = []
    for i, k in enumerate(keys):
        at = t["start"] + i * t["gap"]
        ev += [[at, "chan", kb["chan"], kb["codes"][k]], [at, "rupt", kb["rupt"]]]
    return {"name": "--keys " + keys, "entry": P.HARDWARE["vectors"]["GO"], "stop": -1, "max_steps": 10 ** 8,
            "until": t["start"] + len(keys) * t["gap"] + t["run"], "events": ev}


def main(argv):
    spec = _inputs()
    names = [c["name"] for c in spec["cases"]]
    if argv and argv[0] == "--keys" and len(argv) > 1:
        c = keys_case(spec, argv[1])
        if c is None:
            return 2
        argv = [c["name"]]
        spec["cases"].append(c)
    if not argv or argv[0] in ("--list", "-l"):
        print(f"入力の列 {len(names)} 本（python -m agcir_program <名前> で流す）:")
        for n in names:
            print("  " + n)
        return 0
    c = next((c for c in spec["cases"] if c["name"] == argv[0]), None)
    if c is None:
        print(f"入力の列 {argv[0]!r} が無い（--list で一覧）", file=sys.stderr)
        return 2
    m, stopped = run_case(spec, c)
    print(f"入力の列: {c['name']}   模擬の時計: {m.clock} MCT" + (f"   止まった: {stopped}" if stopped else ""))
    ports = spec["ports"]
    for name, p in ports.items():
        n = sum(1 for e in m.effects if (e[1] == "chan_write" and e[2] in p["chan"]) or (e[1] == "mem_write" and e[2] in p["mem"]))
        if n:
            print(f"  出力の口 {name}: {n} 回")
    ds = P.HARDWARE.get("display")
    if ds:
        shown = display([e[3] for e in m.effects if e[1] == "chan_write" and e[2] == ds["chan"]])
        print()
        print("\n".join(shown))
    return 1 if stopped else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
