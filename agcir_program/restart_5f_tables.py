"""RESTART_TABLES（IR から書き出した。言語だけを変えた写し）。"""

from agcir_runtime import agcmem, nat, ones
from agcir_runtime.machine import Hole
from . import _generic


class _Out(Exception):
    pass


def NEWPHASE(m, pc):
    """Colossus237.RESTART_TABLES.NEWPHASE"""
    while True:
        if pc == 2124:  # 439: INHINT
            nxt = 2125
            try:
                m.charge(1)
                m.effect('interrupts', 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2125:  # 441: TS L
            nxt = 2126
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 2127
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2126:  # 443: NDX Q
            nxt = 2127
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(2))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 2127:  # 444: CA 0
            nxt = 2128
            try:
                t_r = m.reword(12288, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 2127)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2128:  # 445: INCR Q
            nxt = 2129
            try:
                m.charge(2)
                m.write16(m.addr(2), ones.add16(m.read16(m.addr(2)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2129:  # 446: DOUBLE
            nxt = 2130
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2130:  # 447: TS TEMPG
            nxt = 2131
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(49), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 2132
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2131:  # 449: CCS L
            nxt = 2132
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(1)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 2135
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 2134
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 2133
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2132:  # 450: TCF +7
            nxt = 2133
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2139))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2133:  # 451: TCF +6
            nxt = 2134
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2139))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NUFAZ_2b_10(m, pc):
    """Colossus237.RESTART_TABLES.NUFAZ+10"""
    while True:
        if pc == 2134:  # 453: INCR A
            nxt = 2135
            try:
                m.charge(2)
                m.write16(m.addr(0), ones.add16(m.read16(m.addr(0)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2135:  # 454: TS L
            nxt = 2136
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 2137
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2136:  # 456: CS TIME1
            nxt = 2137
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(21))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2137:  # 457: NDX TEMPG
            nxt = 2138
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(49))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 2138:  # 458: TS TBASE1 -2
            nxt = 2139
            try:
                t_r = m.reword(23081, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 2138)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(553), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 2140
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2139:  # 460: CS L
            nxt = 2140
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(1))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2140:  # 461: NDX TEMPG
            nxt = 2141
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(49))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 2141:  # 462: DXCH -PHASE1 -2
            nxt = 2142
            try:
                t_r = m.reword(21993, 0, 'dxch')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 2141)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(488))
                t_l = m.read16(nat.add(m.addr(488), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(488), t_a)
                m.write16(nat.add(m.addr(488), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2142:  # 464: RELINT
            nxt = 2143
            try:
                m.charge(1)
                m.effect('interrupts', 1)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2143:  # 465: TC Q
            nxt = 2144
            try:
                m.charge(1)
                t_e = m.addr(2)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 2144)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SIZETAB(m, pc):
    """Colossus237.RESTART_TABLES.SIZETAB"""
    while True:
        if pc == 5120:  # 86: TC 1.2SPOT -12006
            nxt = 5121
            try:
                m.charge(1)
                m.write16(2, 1025)
                nxt = m.jump(m.addr(51))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5121:  # 87: TC 1.3SPOT -12004
            nxt = 5122
            try:
                m.charge(1)
                m.write16(2, 1026)
                nxt = m.jump(m.addr(8))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5122:  # 88: TC 2.2SPOT -12006
            nxt = 5123
            try:
                m.charge(1)
                m.write16(2, 1027)
                nxt = m.jump(m.addr(51))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5123:  # 89: TC 2.3SPOT -12004
            nxt = 5124
            try:
                m.charge(1)
                m.write16(2, 1028)
                nxt = m.jump(m.addr(20))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5124:  # 90: TC 3.2SPOT -12006
            nxt = 5125
            try:
                m.charge(1)
                m.write16(2, 1029)
                nxt = m.jump(m.addr(51))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5125:  # 91: TC 3.3SPOT -12004
            nxt = 5126
            try:
                m.charge(1)
                m.write16(2, 1030)
                nxt = m.jump(m.addr(35))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5126:  # 92: TC 4.2SPOT -12006
            nxt = 5127
            try:
                m.charge(1)
                m.write16(2, 1031)
                nxt = m.jump(m.addr(51))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5127:  # 93: TC 4.3SPOT -12004
            nxt = 5128
            try:
                m.charge(1)
                m.write16(2, 1032)
                nxt = m.jump(m.addr(71))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5128:  # 94: TC 5.2SPOT -12006
            nxt = 5129
            try:
                m.charge(1)
                m.write16(2, 1033)
                nxt = m.jump(m.addr(162))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5129:  # 95: TC 5.3SPOT -12004
            nxt = 5130
            try:
                m.charge(1)
                m.write16(2, 1034)
                nxt = m.jump(m.addr(176))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5130:  # 96: TC 6.2SPOT -12006
            nxt = 5131
            try:
                m.charge(1)
                m.write16(2, 1035)
                nxt = m.jump(m.addr(222))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5131:  # 97: TC 6.3SPOT -12004
            nxt = 5132
            try:
                m.charge(1)
                m.write16(2, 1036)
                nxt = m.jump(m.addr(230))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc
