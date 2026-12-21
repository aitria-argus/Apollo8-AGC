"""@query（IR から書き出した。言語だけを変えた写し）。"""

from agcir_runtime import agcmem, nat, ones
from agcir_runtime.machine import Hole
from . import _generic


class _Out(Exception):
    pass


def CHECKMM(m, pc):
    """Colossus237.PHASE_TABLE_MAINTENANCE.CHECKMM"""
    while True:
        if pc == 2731:  # 40: INDEX Q
            nxt = 2732
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(2))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 2732:  # 41: CS 0
            nxt = 2733
            try:
                t_r = m.reword(16384, 0, 'cs')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 2732)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(0))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2733:  # 42: AD MODREG
            nxt = 2734
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(521))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2734:  # 43: EXTEND
            nxt = 2735
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 2735:  # 44: BZF Q+2
            nxt = 2736
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(3528))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2736:  # 45: TCF Q+1
            nxt = 2737
            try:
                m.charge(1)
                nxt = m.jump(m.addr(3526))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def COPYTOGO(m, pc):
    """Colossus237.DISPLAY_INTERFACE_ROUTINES.COPYTOGO"""
    while True:
        if pc == 12646:  # 691: CA MPAC2SAV
            nxt = 12647
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(117)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 12647:  # 692: TS MPAC +2
            nxt = 12648
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(110), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 12649
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def COPYPACS(m, pc):
    """Colossus237.DISPLAY_INTERFACE_ROUTINES.COPYPACS"""
    while True:
        if pc == 12648:  # 694: INDEX COPINDEX
            nxt = 12649
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(116))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 12649:  # 695: CAF PRIOOCT
            nxt = 12650
            try:
                t_r = m.reword(14255, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 12649)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1967)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 12650:  # 696: TS GENMASK
            nxt = 12651
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(114), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 12652
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 12651:  # 698: INDEX COPINDEX
            nxt = 12652
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(116))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 12652:  # 699: CAF EBANKSAV
            nxt = 12653
            try:
                t_r = m.reword(12855, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 12652)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(567)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 12653:  # 700: TS TEMPOR2
            nxt = 12654
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(112), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 12655
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 12654:  # 702: TS EBANK
            nxt = 12655
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(3), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 12656
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 12655:  # 704: TC Q
            nxt = 12656
            try:
                m.charge(1)
                t_e = m.addr(2)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1392)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def LALOTORV(m, pc):
    """Colossus237.LATITUDE_LONGITUDE_SUBROUTINES.LALOTORV"""
    while True:
        if pc == 15611:  # 112: STQ SETPD
            nxt = 15612
            try:
                m.write16(116, agcmem.cpu_of(15612))
                m.write_raw(2097151, 1064187)
                t_p = 1186
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1064187
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15614:  # 115: STCALL  6D
            nxt = 15615
            try:
                m.write16(116, agcmem.cpu_of(15614))
                m.write_raw(2097151, 1064190)
                t_p = nat.work(6, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15616:  # 117: DLOAD SIN
            nxt = 15617
            try:
                m.write16(116, agcmem.cpu_of(15617))
                m.write_raw(2097151, 1064192)
                t_p = 579
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3089
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15618:  # 119: DMPR PDDL
            nxt = 15619
            try:
                m.write16(116, agcmem.cpu_of(15619))
                m.write_raw(2097151, 1064194)
                t_p = nat.work(8, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3939
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15621:  # 122: COS PDDL
            nxt = 15622
            try:
                m.write16(116, agcmem.cpu_of(15621))
                m.write_raw(2097151, 1064197)
                t_j = 4942
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15623:  # 124: SIN DMPR
            nxt = 15624
            try:
                m.write16(116, agcmem.cpu_of(15623))
                m.write_raw(2097151, 1064199)
                t_j = 4951
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15624:  # 125: PDDL COS
            nxt = 15625
            try:
                m.write16(116, agcmem.cpu_of(15625))
                m.write_raw(2097151, 1064200)
                t_p = 579
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3386
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15626:  # 127: PDDL COS
            nxt = 15627
            try:
                m.write16(116, agcmem.cpu_of(15627))
                m.write_raw(2097151, 1064202)
                t_p = 581
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3386
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15628:  # 129: DMPR VDEF
            nxt = 15629
            try:
                m.write16(116, agcmem.cpu_of(15628))
                m.write_raw(2097151, 1064204)
                t_n = 3
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(115))), 1):
                    t_n = 2
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(115))), 2):
                    t_n = 6
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3939
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15629:  # 130: UNIT PUSH
            nxt = 15630
            try:
                m.write16(116, agcmem.cpu_of(15629))
                m.write_raw(2097151, 1064205)
                t_j = 4627
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15630:  # 131: STCALL  ALPHAV
            nxt = 15631
            try:
                m.write16(116, agcmem.cpu_of(15630))
                m.write_raw(2097151, 1064206)
                t_p = 1129
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15632:  # 133: DLOAD BOFF
            nxt = 15633
            try:
                m.write16(116, agcmem.cpu_of(15633))
                m.write_raw(2097151, 1064208)
                t_p = 9002
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3089
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15636:  # 137: COS
            nxt = 15637
            try:
                m.write16(116, agcmem.cpu_of(15636))
                m.write_raw(2097151, 0)
                t_j = 4942
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064187:  # 112: (SETPD)
            nxt = 1064188
            try:
                m.write16(116, agcmem.cpu_of(15613))
                m.write_raw(2097151, 0)
                t_p = nat.work(0, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3954
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064190:  # 115: (CALL)
            nxt = 1064191
            try:
                m.write16(116, agcmem.cpu_of(15615))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(15616)))
                t_j = 15699
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064192:  # 117: (SIN)
            nxt = 1064193
            try:
                m.write16(116, agcmem.cpu_of(15617))
                m.write_raw(2097151, 0)
                t_j = 4951
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064194:  # 119: (PDDL)
            nxt = 1064195
            try:
                m.write16(116, agcmem.cpu_of(15620))
                m.write_raw(2097151, 0)
                t_p = 579
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3386
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064197:  # 122: (PDDL)
            nxt = 1064198
            try:
                m.write16(116, agcmem.cpu_of(15622))
                m.write_raw(2097151, 0)
                t_p = 581
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3386
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064199:  # 124: (DMPR)
            nxt = 1064200
            try:
                m.write16(116, agcmem.cpu_of(15623))
                m.write_raw(2097151, 0)
                t_n = 3
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(115))), 1):
                    t_n = 2
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(115))), 2):
                    t_n = 6
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3939
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064200:  # 125: (COS)
            nxt = 1064201
            try:
                m.write16(116, agcmem.cpu_of(15625))
                m.write_raw(2097151, 0)
                t_j = 4942
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064202:  # 127: (COS)
            nxt = 1064203
            try:
                m.write16(116, agcmem.cpu_of(15627))
                m.write_raw(2097151, 0)
                t_j = 4942
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064204:  # 129: (VDEF)
            nxt = 1064205
            try:
                m.write16(116, agcmem.cpu_of(15628))
                m.write_raw(2097151, 0)
                t_j = 4762
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064205:  # 130: (PUSH)
            nxt = 1064206
            try:
                m.write16(116, agcmem.cpu_of(15629))
                m.write_raw(2097151, 0)
                t_j = 4775
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064206:  # 131: (CALL)
            nxt = 1064207
            try:
                m.write16(116, agcmem.cpu_of(15631))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(15632)))
                t_j = 15707
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064208:  # 133: (BOFF)
            nxt = 1064209
            try:
                m.write16(116, agcmem.cpu_of(15635))
                m.write_raw(2097151, 0)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 2048), 2048)
                if ones.eq(t_on, 0):
                    t_j = 15637
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 15636
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CALLRPRT(m, pc):
    """Colossus237.LATITUDE_LONGITUDE_SUBROUTINES.CALLRPRT"""
    while True:
        if pc == 15637:  # 138: CALL
            nxt = 15638
            try:
                m.write16(116, agcmem.cpu_of(15638))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(15639)))
                t_j = 27361
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15639:  # 140: STODL  ALPHAV
            nxt = 15640
            try:
                m.write16(116, agcmem.cpu_of(15639))
                m.write_raw(2097151, 1064215)
                t_p = 1129
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15641:  # 143: DAD VXSC
            nxt = 15642
            try:
                m.write16(116, agcmem.cpu_of(15642))
                m.write_raw(2097151, 1064217)
                t_p = 583
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3556
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15644:  # 146: VSL1
            nxt = 15645
            try:
                m.write16(116, agcmem.cpu_of(15644))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(4))
                t_j = 3110
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15645:  # 147: STCALL  ALPHAV
            nxt = 15646
            try:
                m.write16(116, agcmem.cpu_of(15645))
                m.write_raw(2097151, 1064221)
                t_p = 1129
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064215:  # 140: (DLOAD)
            nxt = 1064216
            try:
                m.write16(116, agcmem.cpu_of(15640))
                m.write_raw(2097151, 0)
                t_p = 1184
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3089
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064217:  # 143: (VXSC)
            nxt = 1064218
            try:
                m.write16(116, agcmem.cpu_of(15643))
                m.write_raw(2097151, 0)
                t_p = 1129
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3816
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064221:  # 147: (CALL)
            nxt = 1064222
            try:
                m.write16(116, agcmem.cpu_of(15646))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(15647)))
                t_p = 1186
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                t_c = m.read16(agcmem.cpu_of(t_p))
                t_cd = ones.corr15(t_c)
                m.write16(4, agcmem.fbank_of_cadr(t_cd, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = m.jump(agcmem.window_of_cadr(t_cd))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R53Z(m, pc):
    """Colossus237.P51-P53.R53Z"""
    while True:
        if pc == 17150:  # 1592: CS HIGH9
            nxt = 17151
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(4043))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17151:  # 1593: MASK STARCODE
            nxt = 17152
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(477))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17152:  # 1594: EXTEND
            nxt = 17153
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17153:  # 1595: MP SIGHTSIX
            nxt = 17154
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(3209)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17154:  # 1596: XCH L
            nxt = 17155
            try:
                m.charge(2)
                t_k = m.read16(m.addr(1))
                t_r = m.read16(0)
                m.write16(m.addr(1), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17155:  # 1597: INDEX STARIND
            nxt = 17156
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(196))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17156:  # 1598: TS BESTI
            nxt = 17157
            try:
                t_r = m.reword(22722, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 17156)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(194), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17158
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def S40_2e_14(m, pc):
    """Colossus237.P40-P47.S40·14"""
    while True:
        if pc == 20670:  # 2239: CAE IXX
            nxt = 20671
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(824)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20671:  # 2240: EXTEND
            nxt = 20672
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20672:  # 2241: MP CONTONE
            nxt = 20673
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(1235)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20673:  # 2243: TS J/M
            nxt = 20674
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(915), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20675
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20674:  # 2245: CA IAVG
            nxt = 20675
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(825)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20675:  # 2246: EXTEND
            nxt = 20676
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20676:  # 2247: MP CONTONE
            nxt = 20677
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(1235)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20677:  # 2248: TS J/M1
            nxt = 20678
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(916), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20679
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20678:  # 2250: TS J/M2
            nxt = 20679
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(917), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20680
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20679:  # 2252: EXTEND
            nxt = 20680
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20680:  # 2253: DCA CONTTWO
            nxt = 20681
            try:
                m.charge(3)
                t_h = m.read16(m.addr(1236))
                t_l = m.read16(nat.add(m.addr(1236), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20681:  # 2254: EXTEND
            nxt = 20682
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20682:  # 2255: DV IXX
            nxt = 20683
            try:
                m.charge(6)
                t_q = ones.dv(ones.corr15(m.read16(0)), ones.corr15(m.read16(1)), ones.corr15(m.read16(m.addr(824))))
                if ones.eq(t_q, -1):
                    raise Hole('dv_range', '|被除数| ≥ |除数|（言語の定義の外）')
                m.write16(0, ones.ext16(ones.dv_q(t_q)))
                m.write16(1, ones.ext16(ones.dv_r(t_q)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20683:  # 2256: TS KMJ
            nxt = 20684
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(912), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20685
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20684:  # 2258: EXTEND
            nxt = 20685
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20685:  # 2259: DCA CONTTWO
            nxt = 20686
            try:
                m.charge(3)
                t_h = m.read16(m.addr(1236))
                t_l = m.read16(nat.add(m.addr(1236), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20686:  # 2260: EXTEND
            nxt = 20687
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20687:  # 2261: DV IAVG
            nxt = 20688
            try:
                m.charge(6)
                t_q = ones.dv(ones.corr15(m.read16(0)), ones.corr15(m.read16(1)), ones.corr15(m.read16(m.addr(825))))
                if ones.eq(t_q, -1):
                    raise Hole('dv_range', '|被除数| ≥ |除数|（言語の定義の外）')
                m.write16(0, ones.ext16(ones.dv_q(t_q)))
                m.write16(1, ones.ext16(ones.dv_r(t_q)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20688:  # 2262: TS KMJ1
            nxt = 20689
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(913), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20690
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20689:  # 2264: TS KMJ2
            nxt = 20690
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(914), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20691
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20690:  # 2266: TC Q
            nxt = 20691
            try:
                m.charge(1)
                t_e = m.addr(2)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1235)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def LOADCDUD(m, pc):
    """Colossus237.KALCMANU_STEERING.LOADCDUD"""
    while True:
        if pc == 23233:  # 231: CA CPHI
            nxt = 23234
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(621)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23234:  # 232: TS CDUXD
            nxt = 23235
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(934), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 23236
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def LOADYZ(m, pc):
    """Colossus237.KALCMANU_STEERING.LOADYZ"""
    while True:
        if pc == 23235:  # 233: CA CTHETA
            nxt = 23236
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(622)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23236:  # 234: TS CDUYD
            nxt = 23237
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(936), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 23238
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23237:  # 235: CA CPSI
            nxt = 23238
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(623)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23238:  # 236: TS CDUZD
            nxt = 23239
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(938), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 23240
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23239:  # 237: TC Q
            nxt = 23240
            try:
                m.charge(1)
                t_e = m.addr(2)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1736)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SHIFTR1(m, pc):
    """Colossus237.P34-P35,_P74-P75.SHIFTR1"""
    while True:
        if pc == 23314:  # 1553: LXA,2 SL*
            nxt = 23315
            try:
                m.write16(116, agcmem.cpu_of(23315))
                m.write_raw(2097151, 1071890)
                t_p = 2022
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.corr15(m.read16(agcmem.cpu_of(t_p)))))
                nxt = 1071890
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23317:  # 1556: RVQ
            nxt = 23318
            try:
                m.write16(116, agcmem.cpu_of(23317))
                m.write_raw(2097151, 0)
                t_cd = ones.corr15(m.read16(nat.add(m.read16(80), 42)))
                m.write16(4, agcmem.fbank_of_cadr(t_cd, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = m.jump(agcmem.window_of_cadr(t_cd))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071890:  # 1553: (SL)
            nxt = 1071891
            try:
                m.write16(116, agcmem.cpu_of(23316))
                m.write_raw(2097151, 0)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8320, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))), 1023), 1024))
                t_j = 3960
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P41_2f_P40(m, pc):
    """Colossus237.P40-P47.P41/P40"""
    while True:
        if pc == 24746:  # 240: CS MODREG
            nxt = 24747
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(521))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24747:  # 241: MASK ONE
            nxt = 24748
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24748:  # 242: EXTEND
            nxt = 24749
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 24749:  # 243: BZF +2
            nxt = 24750
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1199))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24750:  # 244: INCR Q
            nxt = 24751
            try:
                m.charge(2)
                m.write16(m.addr(2), ones.add16(m.read16(m.addr(2)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24751:  # 245: TC Q
            nxt = 24752
            try:
                m.charge(1)
                t_e = m.addr(2)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1200)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def LUNPOS(m, pc):
    """Colossus237.LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.LUNPOS"""
    while True:
        if pc == 26701:  # 114: AXT,1 GOTO
            nxt = 26702
            try:
                m.write16(116, agcmem.cpu_of(26702))
                m.write_raw(2097151, 1075277)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(26738))
                nxt = 1075277
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1075277:  # 114: (GOTO)
            nxt = 1075278
            try:
                m.write16(116, agcmem.cpu_of(26703))
                m.write_raw(2097151, 0)
                t_j = 26710
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def LSTIME(m, pc):
    """Colossus237.LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.LSTIME"""
    while True:
        if pc == 26710:  # 124: SETPD SR
            nxt = 26711
            try:
                m.write16(116, agcmem.cpu_of(26711))
                m.write_raw(2097151, 1075286)
                t_p = nat.work(0, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3954
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26713:  # 127: TAD DCOMP
            nxt = 26714
            try:
                m.write16(116, agcmem.cpu_of(26714))
                m.write_raw(2097151, 1075289)
                t_p = 966
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3616
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26715:  # 129: TAD DCOMP
            nxt = 26716
            try:
                m.write16(116, agcmem.cpu_of(26716))
                m.write_raw(2097151, 1075291)
                t_p = 1051
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3616
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26717:  # 131: SL SSP
            nxt = 26718
            try:
                m.write16(116, agcmem.cpu_of(26718))
                m.write_raw(2097151, 1075293)
                m.write16(78, ones.ext16(1168))
                t_j = 3960
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26721:  # 135: GOTO
            nxt = 26722
            try:
                m.write16(116, agcmem.cpu_of(26722))
                m.write_raw(2097151, 0)
                t_p = nat.work(38, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                t_c = m.read16(agcmem.cpu_of(t_p))
                t_cd = ones.corr15(t_c)
                m.write16(4, agcmem.fbank_of_cadr(t_cd, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = m.jump(agcmem.window_of_cadr(t_cd))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1075286:  # 124: (SR)
            nxt = 1075287
            try:
                m.write16(116, agcmem.cpu_of(26712))
                m.write_raw(2097151, 0)
                m.write16(78, ones.ext16(1422))
                t_j = 3960
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1075289:  # 127: (DCOMP)
            nxt = 1075290
            try:
                m.write16(116, agcmem.cpu_of(26714))
                m.write_raw(2097151, 0)
                t_j = 3999
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1075291:  # 129: (DCOMP)
            nxt = 1075292
            try:
                m.write16(116, agcmem.cpu_of(26716))
                m.write_raw(2097151, 0)
                t_j = 3999
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1075293:  # 131: (SSP)
            nxt = 1075294
            try:
                m.write16(116, agcmem.cpu_of(26720))
                m.write_raw(2097151, 0)
                t_p = nat.work(40, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(6))
                nxt = 26721
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ENDMANU1(m, pc):
    """Colossus237.R60,R62.ENDMANU1"""
    while True:
        if pc == 27690:  # 84: TC DOWNFLAG
            nxt = 27691
            try:
                m.charge(1)
                m.write16(2, 1067)
                nxt = m.jump(m.addr(2855))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27692:  # 86: CAE TEMPR60
            nxt = 27693
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(614)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27693:  # 87: TC BANKJUMP
            nxt = 27694
            try:
                m.charge(1)
                m.write16(2, 1070)
                nxt = m.jump(m.addr(2431))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def VRCALC(m, pc):
    """Colossus237.P61-P67.VRCALC"""
    while True:
        if pc == 28054:  # 1065: VLOAD DOT
            nxt = 28055
            try:
                m.write16(116, agcmem.cpu_of(28055))
                m.write_raw(2097151, 1076630)
                t_p = 1889
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3372
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 28057:  # 1068: SL2 ACOS
            nxt = 28058
            try:
                m.write16(116, agcmem.cpu_of(28057))
                m.write_raw(2097151, 1076633)
                m.write16(0, ones.ext16(36))
                t_j = 3110
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 28058:  # 1069: RVQ
            nxt = 28059
            try:
                m.write16(116, agcmem.cpu_of(28058))
                m.write_raw(2097151, 0)
                t_cd = ones.corr15(m.read16(nat.add(m.read16(80), 42)))
                m.write16(4, agcmem.fbank_of_cadr(t_cd, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = m.jump(agcmem.window_of_cadr(t_cd))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1076630:  # 1065: (DOT)
            nxt = 1076631
            try:
                m.write16(116, agcmem.cpu_of(28056))
                m.write_raw(2097151, 0)
                t_p = 1851
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3776
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1076633:  # 1068: (ACOS)
            nxt = 1076634
            try:
                m.write16(116, agcmem.cpu_of(28057))
                m.write_raw(2097151, 0)
                t_j = 5001
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def STORLP71(m, pc):
    """Colossus237.UPDATE_PROGRAM.STORLP71"""
    while True:
        if pc == 28547:  # 429: TS MPAC
            nxt = 28548
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(108), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 28549
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 28548:  # 430: INDEX A
            nxt = 28549
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 28549:  # 431: CA UPBUFF +2
            nxt = 28550
            try:
                t_r = m.reword(12486, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 28549)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(198)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 28550:  # 432: TS L
            nxt = 28551
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 28552
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 28551:  # 433: CA MPAC
            nxt = 28552
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(108)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 28552:  # 434: AD UPTEMP
            nxt = 28553
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(216))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 28553:  # 435: INDEX A
            nxt = 28554
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 28554:  # 437: LXCH 1400
            nxt = 28555
            try:
                t_r = m.reword(9984, 0, 'lxch')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 28554)
                    raise _Out
                m.charge(2)
                t_k = m.read16(m.addr(768))
                t_r = m.read16(1)
                m.write16(m.addr(768), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 28555:  # 439: CCS MPAC
            nxt = 28556
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(108)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 28559
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 28558
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 28557
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 28556:  # 440: TCF STORLP71
            nxt = 28557
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1923))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 28557:  # 441: TCF UPOUT
            nxt = 28558
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1957))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 28559:  # 443: TCF UPOUT
            nxt = 28560
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1957))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def HORIZ_2e_1(m, pc):
    """Colossus237.P20-P25.HORIZ·1"""
    while True:
        if pc == 30069:  # 3006: VLOAD MXV
            nxt = 30070
            try:
                m.write16(116, agcmem.cpu_of(30070))
                m.write_raw(2097151, 1078645)
                t_p = 1942
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3372
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30072:  # 3009: VSL1 PDVL
            nxt = 30073
            try:
                m.write16(116, agcmem.cpu_of(30072))
                m.write_raw(2097151, 1078648)
                m.write16(0, ones.ext16(4))
                t_j = 3110
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30074:  # 3011: MXV VSL1
            nxt = 30075
            try:
                m.write16(116, agcmem.cpu_of(30075))
                m.write_raw(2097151, 1078650)
                t_p = 1924
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3779
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30076:  # 3013: PDDL
            nxt = 30077
            try:
                m.write16(116, agcmem.cpu_of(30077))
                m.write_raw(2097151, 0)
                t_p = nat.work(2, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3386
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30078:  # 3015: STODL  34D
            nxt = 30079
            try:
                m.write16(116, agcmem.cpu_of(30078))
                m.write_raw(2097151, 1078654)
                t_p = nat.work(34, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30080:  # 3017: CALL
            nxt = 30081
            try:
                m.write16(116, agcmem.cpu_of(30081))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30082)))
                t_j = 30190
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30082:  # 3019: SR* DMP
            nxt = 30083
            try:
                m.write16(116, agcmem.cpu_of(30083))
                m.write_raw(2097151, 1078658)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8584, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
                t_j = 3960
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30085:  # 3022: STODL  30D
            nxt = 30086
            try:
                m.write16(116, agcmem.cpu_of(30085))
                m.write_raw(2097151, 1078661)
                t_p = nat.work(30, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30087:  # 3024: STODL  34D
            nxt = 30088
            try:
                m.write16(116, agcmem.cpu_of(30087))
                m.write_raw(2097151, 1078663)
                t_p = nat.work(34, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30089:  # 3027: CALL
            nxt = 30090
            try:
                m.write16(116, agcmem.cpu_of(30090))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30091)))
                t_j = 30190
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30091:  # 3029: SR* DMP
            nxt = 30092
            try:
                m.write16(116, agcmem.cpu_of(30092))
                m.write_raw(2097151, 1078667)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8584, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
                t_j = 3960
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30094:  # 3032: DAD PUSH
            nxt = 30095
            try:
                m.write16(116, agcmem.cpu_of(30095))
                m.write_raw(2097151, 1078670)
                t_p = nat.work(30, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3556
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30096:  # 3034: DSU SQRT
            nxt = 30097
            try:
                m.write16(116, agcmem.cpu_of(30097))
                m.write_raw(2097151, 1078672)
                t_p = 30239
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3564
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30098:  # 3036: PDDL
            nxt = 30099
            try:
                m.write16(116, agcmem.cpu_of(30099))
                m.write_raw(2097151, 0)
                t_p = nat.work(16, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3386
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30100:  # 3038: STODL  34D
            nxt = 30101
            try:
                m.write16(116, agcmem.cpu_of(30100))
                m.write_raw(2097151, 1078676)
                t_p = nat.work(34, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30102:  # 3040: CALL
            nxt = 30103
            try:
                m.write16(116, agcmem.cpu_of(30103))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30104)))
                t_j = 30190
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30104:  # 3042: SR* PDDL
            nxt = 30105
            try:
                m.write16(116, agcmem.cpu_of(30105))
                m.write_raw(2097151, 1078680)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8593, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
                t_j = 3960
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30107:  # 3045: CALL
            nxt = 30108
            try:
                m.write16(116, agcmem.cpu_of(30108))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30109)))
                t_j = 30190
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30109:  # 3047: SR* PDDL
            nxt = 30110
            try:
                m.write16(116, agcmem.cpu_of(30110))
                m.write_raw(2097151, 1078685)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8593, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
                t_j = 3960
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30112:  # 3050: STODL  34D
            nxt = 30113
            try:
                m.write16(116, agcmem.cpu_of(30112))
                m.write_raw(2097151, 1078688)
                t_p = nat.work(34, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30114:  # 3052: CALL
            nxt = 30115
            try:
                m.write16(116, agcmem.cpu_of(30115))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30116)))
                t_j = 30190
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30116:  # 3054: SR*
            nxt = 30117
            try:
                m.write16(116, agcmem.cpu_of(30117))
                m.write_raw(2097151, 0)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8584, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
                t_j = 3960
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30118:  # 3056: STODL  28D
            nxt = 30119
            try:
                m.write16(116, agcmem.cpu_of(30118))
                m.write_raw(2097151, 1078694)
                t_p = nat.work(28, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30120:  # 3058: STODL  34D
            nxt = 30121
            try:
                m.write16(116, agcmem.cpu_of(30120))
                m.write_raw(2097151, 1078696)
                t_p = nat.work(34, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30122:  # 3060: CALL
            nxt = 30123
            try:
                m.write16(116, agcmem.cpu_of(30123))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30124)))
                t_j = 30190
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30124:  # 3062: SR* DMP
            nxt = 30125
            try:
                m.write16(116, agcmem.cpu_of(30125))
                m.write_raw(2097151, 1078700)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8576, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
                t_j = 3960
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30127:  # 3065: DMP SL1
            nxt = 30128
            try:
                m.write16(116, agcmem.cpu_of(30128))
                m.write_raw(2097151, 1078703)
                t_p = nat.work(6, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3937
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30129:  # 3067: PDDL
            nxt = 30130
            try:
                m.write16(116, agcmem.cpu_of(30130))
                m.write_raw(2097151, 0)
                t_p = nat.work(2, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3386
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30131:  # 3069: STODL  34D
            nxt = 30132
            try:
                m.write16(116, agcmem.cpu_of(30131))
                m.write_raw(2097151, 1078707)
                t_p = nat.work(34, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30133:  # 3071: CALL
            nxt = 30134
            try:
                m.write16(116, agcmem.cpu_of(30134))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30135)))
                t_j = 30190
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30135:  # 3073: SR* DMP
            nxt = 30136
            try:
                m.write16(116, agcmem.cpu_of(30136))
                m.write_raw(2097151, 1078711)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8576, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
                t_j = 3960
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30138:  # 3076: DMP SL1
            nxt = 30139
            try:
                m.write16(116, agcmem.cpu_of(30139))
                m.write_raw(2097151, 1078714)
                t_p = nat.work(4, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3937
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30140:  # 3079: PDDL DAD
            nxt = 30141
            try:
                m.write16(116, agcmem.cpu_of(30141))
                m.write_raw(2097151, 1078716)
                t_p = nat.work(20, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3386
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30143:  # 3082: PDDL DSU
            nxt = 30144
            try:
                m.write16(116, agcmem.cpu_of(30144))
                m.write_raw(2097151, 1078719)
                t_p = nat.work(22, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3386
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30146:  # 3085: PUSH SETPD
            nxt = 30147
            try:
                m.write16(116, agcmem.cpu_of(30146))
                m.write_raw(2097151, 1078722)
                t_j = 4775
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30148:  # 3087: DLOAD DSU
            nxt = 30149
            try:
                m.write16(116, agcmem.cpu_of(30149))
                m.write_raw(2097151, 1078724)
                t_p = nat.work(20, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3089
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30151:  # 3090: PDDL DAD
            nxt = 30152
            try:
                m.write16(116, agcmem.cpu_of(30152))
                m.write_raw(2097151, 1078727)
                t_p = nat.work(22, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3386
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30154:  # 3093: PDDL PUSH
            nxt = 30155
            try:
                m.write16(116, agcmem.cpu_of(30155))
                m.write_raw(2097151, 1078730)
                t_p = 27353
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3386
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30156:  # 3095: STOVL  32D
            nxt = 30157
            try:
                m.write16(116, agcmem.cpu_of(30156))
                m.write_raw(2097151, 1078732)
                t_p = nat.work(32, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30158:  # 3097: VSU UNIT
            nxt = 30159
            try:
                m.write16(116, agcmem.cpu_of(30159))
                m.write_raw(2097151, 1078734)
                t_p = nat.work(4, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3534
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30160:  # 3099: DOT PDVL
            nxt = 30161
            try:
                m.write16(116, agcmem.cpu_of(30161))
                m.write_raw(2097151, 1078736)
                t_p = nat.work(10, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3776
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30163:  # 3102: VSU UNIT
            nxt = 30164
            try:
                m.write16(116, agcmem.cpu_of(30164))
                m.write_raw(2097151, 1078739)
                t_p = nat.work(4, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3534
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30165:  # 3104: DOT PUSH
            nxt = 30166
            try:
                m.write16(116, agcmem.cpu_of(30166))
                m.write_raw(2097151, 1078741)
                t_p = nat.work(10, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3776
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30167:  # 3106: BDSU BMN
            nxt = 30168
            try:
                m.write16(116, agcmem.cpu_of(30168))
                m.write_raw(2097151, 1078743)
                t_p = nat.work(22, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3609
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30170:  # 3109: BON
            nxt = 30171
            try:
                m.write16(116, agcmem.cpu_of(30172))
                m.write_raw(2097151, 0)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 1024), 1024)
                if t_on:
                    t_j = 30180
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 30173
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078645:  # 3006: (MXV)
            nxt = 1078646
            try:
                m.write16(116, agcmem.cpu_of(30071))
                m.write_raw(2097151, 0)
                t_p = 1924
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3779
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078648:  # 3009: (PDVL)
            nxt = 1078649
            try:
                m.write16(116, agcmem.cpu_of(30073))
                m.write_raw(2097151, 0)
                t_p = 1422
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3414
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078650:  # 3011: (VSL1)
            nxt = 1078651
            try:
                m.write16(116, agcmem.cpu_of(30075))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(4))
                t_j = 3110
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078654:  # 3015: (DLOAD)
            nxt = 1078655
            try:
                m.write16(116, agcmem.cpu_of(30079))
                m.write_raw(2097151, 0)
                t_p = nat.work(4, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3089
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078658:  # 3019: (DMP)
            nxt = 1078659
            try:
                m.write16(116, agcmem.cpu_of(30084))
                m.write_raw(2097151, 0)
                t_p = 108
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3937
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078661:  # 3022: (DLOAD)
            nxt = 1078662
            try:
                m.write16(116, agcmem.cpu_of(30086))
                m.write_raw(2097151, 0)
                t_p = nat.work(0, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3089
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078663:  # 3024: (DLOAD)
            nxt = 1078664
            try:
                m.write16(116, agcmem.cpu_of(30088))
                m.write_raw(2097151, 0)
                t_p = nat.work(6, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3089
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078667:  # 3029: (DMP)
            nxt = 1078668
            try:
                m.write16(116, agcmem.cpu_of(30093))
                m.write_raw(2097151, 0)
                t_p = 108
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3937
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078670:  # 3032: (PUSH)
            nxt = 1078671
            try:
                m.write16(116, agcmem.cpu_of(30095))
                m.write_raw(2097151, 0)
                t_j = 4775
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078672:  # 3034: (SQRT)
            nxt = 1078673
            try:
                m.write16(116, agcmem.cpu_of(30097))
                m.write_raw(2097151, 0)
                t_j = 4743
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078676:  # 3038: (DLOAD)
            nxt = 1078677
            try:
                m.write16(116, agcmem.cpu_of(30101))
                m.write_raw(2097151, 0)
                t_p = nat.work(4, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3089
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078680:  # 3042: (PDDL)
            nxt = 1078681
            try:
                m.write16(116, agcmem.cpu_of(30106))
                m.write_raw(2097151, 0)
                t_p = nat.work(6, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3386
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078685:  # 3047: (PDDL)
            nxt = 1078686
            try:
                m.write16(116, agcmem.cpu_of(30111))
                m.write_raw(2097151, 0)
                t_p = nat.work(16, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3386
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078688:  # 3050: (DLOAD)
            nxt = 1078689
            try:
                m.write16(116, agcmem.cpu_of(30113))
                m.write_raw(2097151, 0)
                t_p = nat.work(18, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3089
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078694:  # 3056: (DLOAD)
            nxt = 1078695
            try:
                m.write16(116, agcmem.cpu_of(30119))
                m.write_raw(2097151, 0)
                t_p = nat.work(0, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3089
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078696:  # 3058: (DLOAD)
            nxt = 1078697
            try:
                m.write16(116, agcmem.cpu_of(30121))
                m.write_raw(2097151, 0)
                t_p = nat.work(2, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3089
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078700:  # 3062: (DMP)
            nxt = 1078701
            try:
                m.write16(116, agcmem.cpu_of(30126))
                m.write_raw(2097151, 0)
                t_p = nat.work(28, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3937
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078703:  # 3065: (SL1)
            nxt = 1078704
            try:
                m.write16(116, agcmem.cpu_of(30128))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(4))
                t_j = 3110
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078707:  # 3069: (DLOAD)
            nxt = 1078708
            try:
                m.write16(116, agcmem.cpu_of(30132))
                m.write_raw(2097151, 0)
                t_p = nat.work(0, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3089
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078711:  # 3073: (DMP)
            nxt = 1078712
            try:
                m.write16(116, agcmem.cpu_of(30137))
                m.write_raw(2097151, 0)
                t_p = nat.work(28, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3937
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078714:  # 3076: (SL1)
            nxt = 1078715
            try:
                m.write16(116, agcmem.cpu_of(30139))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(4))
                t_j = 3110
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078716:  # 3079: (DAD)
            nxt = 1078717
            try:
                m.write16(116, agcmem.cpu_of(30142))
                m.write_raw(2097151, 0)
                t_p = nat.work(24, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3556
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078719:  # 3082: (DSU)
            nxt = 1078720
            try:
                m.write16(116, agcmem.cpu_of(30145))
                m.write_raw(2097151, 0)
                t_p = nat.work(26, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3564
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078722:  # 3085: (SETPD)
            nxt = 1078723
            try:
                m.write16(116, agcmem.cpu_of(30147))
                m.write_raw(2097151, 0)
                t_p = nat.work(16, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3954
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078724:  # 3087: (DSU)
            nxt = 1078725
            try:
                m.write16(116, agcmem.cpu_of(30150))
                m.write_raw(2097151, 0)
                t_p = nat.work(24, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3564
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078727:  # 3090: (DAD)
            nxt = 1078728
            try:
                m.write16(116, agcmem.cpu_of(30153))
                m.write_raw(2097151, 0)
                t_p = nat.work(26, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3556
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078730:  # 3093: (PUSH)
            nxt = 1078731
            try:
                m.write16(116, agcmem.cpu_of(30155))
                m.write_raw(2097151, 0)
                t_j = 4775
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078732:  # 3095: (VLOAD)
            nxt = 1078733
            try:
                m.write16(116, agcmem.cpu_of(30157))
                m.write_raw(2097151, 0)
                t_p = nat.work(28, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3372
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078734:  # 3097: (UNIT)
            nxt = 1078735
            try:
                m.write16(116, agcmem.cpu_of(30159))
                m.write_raw(2097151, 0)
                t_j = 4627
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078736:  # 3099: (PDVL)
            nxt = 1078737
            try:
                m.write16(116, agcmem.cpu_of(30162))
                m.write_raw(2097151, 0)
                t_p = nat.work(16, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3414
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078739:  # 3102: (UNIT)
            nxt = 1078740
            try:
                m.write16(116, agcmem.cpu_of(30164))
                m.write_raw(2097151, 0)
                t_j = 4627
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078741:  # 3104: (PUSH)
            nxt = 1078742
            try:
                m.write16(116, agcmem.cpu_of(30166))
                m.write_raw(2097151, 0)
                t_j = 4775
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078743:  # 3106: (BMN)
            nxt = 1078744
            try:
                m.write16(116, agcmem.cpu_of(30169))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 30176
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 30170
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def HORIZ_2e_2(m, pc):
    """Colossus237.P20-P25.HORIZ·2"""
    while True:
        if pc == 30173:  # 3112: VLOAD GOTO
            nxt = 30174
            try:
                m.write16(116, agcmem.cpu_of(30174))
                m.write_raw(2097151, 1078749)
                t_p = nat.work(28, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3372
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078749:  # 3112: (GOTO)
            nxt = 1078750
            try:
                m.write16(116, agcmem.cpu_of(30175))
                m.write_raw(2097151, 0)
                t_j = 30182
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def HORIZ_2e_3(m, pc):
    """Colossus237.P20-P25.HORIZ·3"""
    while True:
        if pc == 30176:  # 3115: BON GOTO
            nxt = 30177
            try:
                m.write16(116, agcmem.cpu_of(30178))
                m.write_raw(2097151, 1078752)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 1024), 1024)
                if t_on:
                    t_j = 30173
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1078752
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078752:  # 3115: (GOTO)
            nxt = 1078753
            try:
                m.write16(116, agcmem.cpu_of(30179))
                m.write_raw(2097151, 0)
                t_j = 30180
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def HORIZ_2e_4(m, pc):
    """Colossus237.P20-P25.HORIZ·4"""
    while True:
        if pc == 30180:  # 3119: VLOAD
            nxt = 30181
            try:
                m.write16(116, agcmem.cpu_of(30181))
                m.write_raw(2097151, 0)
                t_p = nat.work(16, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3372
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def HORIZ_2e_5(m, pc):
    """Colossus237.P20-P25.HORIZ·5"""
    while True:
        if pc == 30182:  # 3121: VXM VSL1
            nxt = 30183
            try:
                m.write16(116, agcmem.cpu_of(30183))
                m.write_raw(2097151, 1078758)
                t_p = 1924
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3782
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30184:  # 3123: GOTO
            nxt = 30185
            try:
                m.write16(116, agcmem.cpu_of(30185))
                m.write_raw(2097151, 0)
                t_p = 1978
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                t_c = m.read16(agcmem.cpu_of(t_p))
                t_cd = ones.corr15(t_c)
                m.write16(4, agcmem.fbank_of_cadr(t_cd, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = m.jump(agcmem.window_of_cadr(t_cd))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078758:  # 3121: (VSL1)
            nxt = 1078759
            try:
                m.write16(116, agcmem.cpu_of(30183))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(4))
                t_j = 3110
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def HORIZ_2e_6(m, pc):
    """Colossus237.P20-P25.HORIZ·6"""
    while True:
        if pc == 30186:  # 3125: DLOAD PUSH
            nxt = 30187
            try:
                m.write16(116, agcmem.cpu_of(30187))
                m.write_raw(2097151, 1078762)
                t_p = 30235
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3089
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30188:  # 3127: PUSH GOTO
            nxt = 30189
            try:
                m.write16(116, agcmem.cpu_of(30188))
                m.write_raw(2097151, 1078764)
                t_j = 4775
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078762:  # 3125: (PUSH)
            nxt = 1078763
            try:
                m.write16(116, agcmem.cpu_of(30187))
                m.write_raw(2097151, 0)
                t_j = 4775
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078764:  # 3127: (GOTO)
            nxt = 1078765
            try:
                m.write16(116, agcmem.cpu_of(30189))
                m.write_raw(2097151, 0)
                t_j = 30069
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CKLFTBTS(m, pc):
    """Colossus237.EXTENDED_VERBS.CKLFTBTS"""
    while True:
        if pc == 40243:  # 567: CAF BIT5
            nxt = 40244
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2502)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 40244:  # 568: MASK FLAGWRD5
            nxt = 40245
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(65))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 40245:  # 569: CCS A
            nxt = 40246
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 40249
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 40248
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 40247
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 40246:  # 570: TC Q
            nxt = 40247
            try:
                m.charge(1)
                t_e = m.addr(2)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1335)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 40247:  # 571: CAF BIT5
            nxt = 40248
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2502)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 40248:  # 572: EXTEND
            nxt = 40249
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 40249:  # 573: RAND CHAN30
            nxt = 40250
            try:
                m.charge(2)
                t_v = ones.and16(m.read16(0), m.chan_read(m.addr(24)))
                m.write16(0, t_v)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 40250:  # 574: CCS A
            nxt = 40251
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 40254
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 40253
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 40252
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 40251:  # 575: TCF Q+1
            nxt = 40252
            try:
                m.charge(1)
                nxt = m.jump(m.addr(3526))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc
