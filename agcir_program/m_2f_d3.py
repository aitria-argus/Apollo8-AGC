"""M/D3（IR から書き出した。言語だけを変えた写し）。"""

from agcir_runtime import agcmem, nat, ones
from agcir_runtime.machine import Hole
from . import _generic


class _Out(Exception):
    pass


def SETMUER(m, pc):
    """Colossus237.P34-P35,_P74-P75.SETMUER"""
    while True:
        if pc == 8663:  # 1392: DLOAD* SXA,1
            nxt = 8664
            try:
                m.write16(116, agcmem.cpu_of(8664))
                m.write_raw(2097151, 1057239)
                t_p = 9109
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
        if pc == 8666:  # 1395: STODL*  RTSR1/MU
            nxt = 8667
            try:
                m.write16(116, agcmem.cpu_of(8666))
                m.write_raw(2097151, 1057242)
                t_p = 2025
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
        if pc == 8668:  # 1397: BOFF SR
            nxt = 8669
            try:
                m.write16(116, agcmem.cpu_of(8670))
                m.write_raw(2097151, 1057244)
                t_w = m.read16(68)
                t_on = ones.eq(ones.and16(t_w, 2048), 2048)
                if ones.eq(t_on, 0):
                    t_j = 8672
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1057244
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1057239:  # 1392: (SXA)
            nxt = 1057240
            try:
                m.write16(116, agcmem.cpu_of(8665))
                m.write_raw(2097151, 0)
                t_p = 2021
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))
                nxt = 8666
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1057242:  # 1395: (DLOAD)
            nxt = 1057243
            try:
                m.write16(116, agcmem.cpu_of(8667))
                m.write_raw(2097151, 0)
                t_p = 9109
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
        if pc == 1057244:  # 1397: (SR)
            nxt = 1057245
            try:
                m.write16(116, agcmem.cpu_of(8671))
                m.write_raw(2097151, 0)
                m.write16(78, ones.ext16(1414))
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

def RTRNMU(m, pc):
    """Colossus237.P34-P35,_P74-P75.RTRNMU"""
    while True:
        if pc == 8672:  # 1401: STORE  RTMU
            nxt = 8673
            try:
                m.write16(116, agcmem.cpu_of(8672))
                m.write_raw(2097151, 0)
                t_p = 2023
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
        if pc == 8673:  # 1402: SXA,2 CLEAR
            nxt = 8674
            try:
                m.write16(116, agcmem.cpu_of(8674))
                m.write_raw(2097151, 1057249)
                t_p = 2022
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))
                nxt = 1057249
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8676:  # 1405: GOTO
            nxt = 8677
            try:
                m.write16(116, agcmem.cpu_of(8677))
                m.write_raw(2097151, 0)
                t_j = 34309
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
        if pc == 1057249:  # 1402: (CLEAR)
            nxt = 1057250
            try:
                m.write16(116, agcmem.cpu_of(8675))
                m.write_raw(2097151, 0)
                t_w = m.read16(62)
                t_on = ones.eq(ones.and16(t_w, 32), 32)
                m.write16(62, ones.and16(t_w, 65503))
                nxt = 8676
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DOFSTART_40_difeqcnt(m, pc):
    """Colossus237.FRESH_START_AND_RESTART.DOFSTART@difeqcnt"""
    while True:
        if pc == 9467:  # 156: TS UPSVFLAG
            nxt = 9468
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(833), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 9469
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TRANSANG(m, pc):
    """Colossus237.TPI_SEARCH.TRANSANG"""
    while True:
        if pc == 11552:  # 390: STQ SETPD
            nxt = 11553
            try:
                m.write16(116, agcmem.cpu_of(11553))
                m.write_raw(2097151, 1060128)
                t_p = 1272
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1060128
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11555:  # 393: LXA,1 LXA,2
            nxt = 11556
            try:
                m.write16(116, agcmem.cpu_of(11556))
                m.write_raw(2097151, 1060131)
                t_p = 2021
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.corr15(m.read16(agcmem.cpu_of(t_p)))))
                nxt = 1060131
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11558:  # 396: VLOAD VSR*
            nxt = 11559
            try:
                m.write16(116, agcmem.cpu_of(11559))
                m.write_raw(2097151, 1060134)
                t_p = 1951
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
        if pc == 11561:  # 399: STODL*  VVEC
            nxt = 11562
            try:
                m.write16(116, agcmem.cpu_of(11561))
                m.write_raw(2097151, 1060137)
                t_p = 1509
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
        if pc == 11563:  # 401: PDVL VSR*
            nxt = 11564
            try:
                m.write16(116, agcmem.cpu_of(11564))
                m.write_raw(2097151, 1060139)
                t_p = 1945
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
        if pc == 11566:  # 404: ABVAL PDDL*
            nxt = 11567
            try:
                m.write16(116, agcmem.cpu_of(11566))
                m.write_raw(2097151, 1060142)
                t_j = 4734
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11568:  # 406: PDVL VSQ
            nxt = 11569
            try:
                m.write16(116, agcmem.cpu_of(11569))
                m.write_raw(2097151, 1060144)
                t_p = 1509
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
        if pc == 11570:  # 408: NORM DMPR
            nxt = 11571
            try:
                m.write16(116, agcmem.cpu_of(11571))
                m.write_raw(2097151, 1060146)
                t_p = nat.work(38, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3957
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11572:  # 410: DMP SRR*
            nxt = 11573
            try:
                m.write16(116, agcmem.cpu_of(11573))
                m.write_raw(2097151, 1060148)
                t_p = nat.work(2, m.read16(80), 45)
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
        if pc == 11575:  # 414: BDSU
            nxt = 11576
            try:
                m.write16(116, agcmem.cpu_of(11576))
                m.write_raw(2097151, 0)
                t_p = 9026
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
        if pc == 11577:  # 416: NORM PDDL
            nxt = 11578
            try:
                m.write16(116, agcmem.cpu_of(11578))
                m.write_raw(2097151, 1060153)
                t_p = nat.work(38, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3957
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11579:  # 418: SR1R DDV
            nxt = 11580
            try:
                m.write16(116, agcmem.cpu_of(11579))
                m.write_raw(2097151, 1060155)
                m.write16(0, ones.ext16(28))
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
        if pc == 11580:  # 419: SL* PUSH
            nxt = 11581
            try:
                m.write16(116, agcmem.cpu_of(11581))
                m.write_raw(2097151, 1060156)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8320, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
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
        if pc == 11582:  # 421: SR1 SQRT
            nxt = 11583
            try:
                m.write16(116, agcmem.cpu_of(11582))
                m.write_raw(2097151, 1060158)
                m.write16(0, ones.ext16(12))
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
        if pc == 11583:  # 422: DMP
            nxt = 11584
            try:
                m.write16(116, agcmem.cpu_of(11583))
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
        if pc == 11584:  # 423: NORM PDDL
            nxt = 11585
            try:
                m.write16(116, agcmem.cpu_of(11585))
                m.write_raw(2097151, 1060160)
                t_p = nat.work(38, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3957
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11586:  # 425: SR1 DDV
            nxt = 11587
            try:
                m.write16(116, agcmem.cpu_of(11586))
                m.write_raw(2097151, 1060162)
                m.write16(0, ones.ext16(12))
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
        if pc == 11587:  # 426: DMP SL*
            nxt = 11588
            try:
                m.write16(116, agcmem.cpu_of(11588))
                m.write_raw(2097151, 1060163)
                t_p = 2025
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
        if pc == 11590:  # 429: PDDL NORM
            nxt = 11591
            try:
                m.write16(116, agcmem.cpu_of(11591))
                m.write_raw(2097151, 1060166)
                t_p = 9036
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
        if pc == 11593:  # 432: PDDL DDV
            nxt = 11594
            try:
                m.write16(116, agcmem.cpu_of(11593))
                m.write_raw(2097151, 1060169)
                t_n = 2
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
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
        if pc == 11594:  # 433: SL*
            nxt = 11595
            try:
                m.write16(116, agcmem.cpu_of(11595))
                m.write_raw(2097151, 0)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8320, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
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
        if pc == 11596:  # 435: STCALL  CENTANG
            nxt = 11597
            try:
                m.write16(116, agcmem.cpu_of(11596))
                m.write_raw(2097151, 1060172)
                t_p = 2027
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
        if pc == 1060128:  # 390: (SETPD)
            nxt = 1060129
            try:
                m.write16(116, agcmem.cpu_of(11554))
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
        if pc == 1060131:  # 393: (LXA)
            nxt = 1060132
            try:
                m.write16(116, agcmem.cpu_of(11557))
                m.write_raw(2097151, 0)
                t_p = 2022
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.corr15(m.read16(agcmem.cpu_of(t_p)))))
                nxt = 11558
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1060134:  # 396: (VSR)
            nxt = 1060135
            try:
                m.write16(116, agcmem.cpu_of(11560))
                m.write_raw(2097151, 0)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8576, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))), 1023), 1024))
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
        if pc == 1060137:  # 399: (DLOAD)
            nxt = 1060138
            try:
                m.write16(116, agcmem.cpu_of(11562))
                m.write_raw(2097151, 0)
                t_p = 9109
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
        if pc == 1060139:  # 401: (VSR)
            nxt = 1060140
            try:
                m.write16(116, agcmem.cpu_of(11565))
                m.write_raw(2097151, 0)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8576, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))), 1023), 1024))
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
        if pc == 1060142:  # 404: (PDDL)
            nxt = 1060143
            try:
                m.write16(116, agcmem.cpu_of(11567))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(9109, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 1060144:  # 406: (VSQ)
            nxt = 1060145
            try:
                m.write16(116, agcmem.cpu_of(11569))
                m.write_raw(2097151, 0)
                t_j = 4773
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1060146:  # 408: (DMPR)
            nxt = 1060147
            try:
                m.write16(116, agcmem.cpu_of(11571))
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
        if pc == 1060148:  # 410: (SRR)
            nxt = 1060149
            try:
                m.write16(116, agcmem.cpu_of(11574))
                m.write_raw(2097151, 0)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(9088, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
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
        if pc == 1060153:  # 416: (PDDL)
            nxt = 1060154
            try:
                m.write16(116, agcmem.cpu_of(11578))
                m.write_raw(2097151, 0)
                t_n = 2
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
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
        if pc == 1060155:  # 418: (DDV)
            nxt = 1060156
            try:
                m.write16(116, agcmem.cpu_of(11579))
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
                t_j = 3942
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1060156:  # 419: (PUSH)
            nxt = 1060157
            try:
                m.write16(116, agcmem.cpu_of(11581))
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
        if pc == 1060158:  # 421: (SQRT)
            nxt = 1060159
            try:
                m.write16(116, agcmem.cpu_of(11582))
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
        if pc == 1060160:  # 423: (PDDL)
            nxt = 1060161
            try:
                m.write16(116, agcmem.cpu_of(11585))
                m.write_raw(2097151, 0)
                t_n = 2
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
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
        if pc == 1060162:  # 425: (DDV)
            nxt = 1060163
            try:
                m.write16(116, agcmem.cpu_of(11586))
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
                t_j = 3942
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1060163:  # 426: (SL)
            nxt = 1060164
            try:
                m.write16(116, agcmem.cpu_of(11589))
                m.write_raw(2097151, 0)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8320, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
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
        if pc == 1060166:  # 429: (NORM)
            nxt = 1060167
            try:
                m.write16(116, agcmem.cpu_of(11592))
                m.write_raw(2097151, 0)
                t_p = nat.work(38, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3957
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1060169:  # 432: (DDV)
            nxt = 1060170
            try:
                m.write16(116, agcmem.cpu_of(11593))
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
                t_j = 3942
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1060172:  # 435: (CALL)
            nxt = 1060173
            try:
                m.write16(116, agcmem.cpu_of(11597))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(11598)))
                t_p = 1272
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

def KEPPREP(m, pc):
    """Colossus237.ORBITAL_INTEGRATION.KEPPREP"""
    while True:
        if pc == 13512:  # 26: LXA,2 SETPD
            nxt = 13513
            try:
                m.write16(116, agcmem.cpu_of(13513))
                m.write_raw(2097151, 1062088)
                t_p = 1128
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.corr15(m.read16(agcmem.cpu_of(t_p)))))
                nxt = 1062088
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 13515:  # 29: DLOAD* SQRT
            nxt = 13516
            try:
                m.write16(116, agcmem.cpu_of(13516))
                m.write_raw(2097151, 1062091)
                t_p = nat.work(nat.sub(16346, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 39))))), m.read16(80), 45)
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
        if pc == 13517:  # 31: PDVL UNIT
            nxt = 13518
            try:
                m.write16(116, agcmem.cpu_of(13518))
                m.write_raw(2097151, 1062093)
                t_p = 860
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
        if pc == 13519:  # 33: PDDL NORM
            nxt = 13520
            try:
                m.write16(116, agcmem.cpu_of(13520))
                m.write_raw(2097151, 1062095)
                t_p = nat.work(36, m.read16(80), 45)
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
        if pc == 13522:  # 36: PDVL
            nxt = 13523
            try:
                m.write16(116, agcmem.cpu_of(13522))
                m.write_raw(2097151, 0)
                t_n = 6
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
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
        if pc == 13523:  # 37: DOT PDDL
            nxt = 13524
            try:
                m.write16(116, agcmem.cpu_of(13524))
                m.write_raw(2097151, 1062099)
                t_p = 866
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
        if pc == 13526:  # 40: DSU NORM
            nxt = 13527
            try:
                m.write16(116, agcmem.cpu_of(13527))
                m.write_raw(2097151, 1062102)
                t_p = 872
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
        if pc == 13529:  # 43: SR1
            nxt = 13530
            try:
                m.write16(116, agcmem.cpu_of(13529))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(12))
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
        if pc == 13530:  # 44: DDV PDDL
            nxt = 13531
            try:
                m.write16(116, agcmem.cpu_of(13531))
                m.write_raw(2097151, 1062106)
                t_p = nat.work(2, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3942
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 13532:  # 46: DMP PUSH
            nxt = 13533
            try:
                m.write16(116, agcmem.cpu_of(13533))
                m.write_raw(2097151, 1062108)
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
        if pc == 13534:  # 48: DSQ PDDL
            nxt = 13535
            try:
                m.write16(116, agcmem.cpu_of(13534))
                m.write_raw(2097151, 1062110)
                t_j = 4732
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 13536:  # 50: DSQ PDDL*
            nxt = 13537
            try:
                m.write16(116, agcmem.cpu_of(13536))
                m.write_raw(2097151, 1062112)
                t_j = 4732
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 13538:  # 52: SR3 SR4
            nxt = 13539
            try:
                m.write16(116, agcmem.cpu_of(13538))
                m.write_raw(2097151, 1062114)
                m.write16(0, ones.ext16(76))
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
        if pc == 13539:  # 53: PDVL VSQ
            nxt = 13540
            try:
                m.write16(116, agcmem.cpu_of(13540))
                m.write_raw(2097151, 1062115)
                t_p = 866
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
        if pc == 13541:  # 55: DMP BDSU
            nxt = 13542
            try:
                m.write16(116, agcmem.cpu_of(13542))
                m.write_raw(2097151, 1062117)
                t_p = nat.work(36, m.read16(80), 45)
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
        if pc == 13543:  # 57: DDV DMP
            nxt = 13544
            try:
                m.write16(116, agcmem.cpu_of(13544))
                m.write_raw(2097151, 1062119)
                t_p = nat.work(2, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3942
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 13545:  # 59: DMP SL*
            nxt = 13546
            try:
                m.write16(116, agcmem.cpu_of(13546))
                m.write_raw(2097151, 1062121)
                t_p = 14286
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
        if pc == 13548:  # 62: XSU,1 DAD
            nxt = 13549
            try:
                m.write16(116, agcmem.cpu_of(13549))
                m.write_raw(2097151, 1062124)
                t_p = nat.work(40, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.add15(ones.corr15(m.read16(nat.add(m.read16(80), 38))), ones.neg15(ones.corr15(m.read16(agcmem.cpu_of(t_p)))))))
                nxt = 1062124
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 13550:  # 64: SL* DSU
            nxt = 13551
            try:
                m.write16(116, agcmem.cpu_of(13551))
                m.write_raw(2097151, 1062126)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8328, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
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
        if pc == 13552:  # 66: DMP DMP
            nxt = 13553
            try:
                m.write16(116, agcmem.cpu_of(13553))
                m.write_raw(2097151, 1062128)
                t_p = nat.work(0, m.read16(80), 45)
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
        if pc == 13555:  # 69: SL* SL*
            nxt = 13556
            try:
                m.write16(116, agcmem.cpu_of(13556))
                m.write_raw(2097151, 1062131)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8328, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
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
        if pc == 13558:  # 73: DAD PDDL
            nxt = 13559
            try:
                m.write16(116, agcmem.cpu_of(13559))
                m.write_raw(2097151, 1062134)
                t_p = 874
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
        if pc == 13560:  # 75: DMP SL*
            nxt = 13561
            try:
                m.write16(116, agcmem.cpu_of(13561))
                m.write_raw(2097151, 1062136)
                t_p = nat.work(0, m.read16(80), 45)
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
        if pc == 13563:  # 78: BOVB DAD
            nxt = 13564
            try:
                m.write16(116, agcmem.cpu_of(13564))
                m.write_raw(2097151, 1062139)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 1062139
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(13564))
                    m.write16(2, agcmem.cpu_of(3096))
                    t_j = 28364
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    nxt = t_j
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 13565:  # 80: STADR
            nxt = 13566
            try:
                m.write16(116, agcmem.cpu_of(13565))
                m.write_raw(2097151, 0)
                nxt = 13566
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 13566:  # 81: STORE  XKEPNEW
            nxt = 13567
            try:
                m.write16(116, agcmem.cpu_of(13566))
                m.write_raw(2097151, 0)
                t_p = 1221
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
        if pc == 13567:  # 82: STQ AXC,1
            nxt = 13568
            try:
                m.write16(116, agcmem.cpu_of(13568))
                m.write_raw(2097151, 1062143)
                t_p = 1208
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1062143
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 13570:  # 85: BON AXC,1
            nxt = 13571
            try:
                m.write16(116, agcmem.cpu_of(13572))
                m.write_raw(2097151, 1062146)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 2048), 2048)
                if t_on:
                    t_j = 14336
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1062146
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 13574:  # 89: GOTO
            nxt = 13575
            try:
                m.write16(116, agcmem.cpu_of(13575))
                m.write_raw(2097151, 0)
                t_j = 14336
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
        if pc == 1062088:  # 26: (SETPD)
            nxt = 1062089
            try:
                m.write16(116, agcmem.cpu_of(13514))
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
        if pc == 1062091:  # 29: (SQRT)
            nxt = 1062092
            try:
                m.write16(116, agcmem.cpu_of(13516))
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
        if pc == 1062093:  # 31: (UNIT)
            nxt = 1062094
            try:
                m.write16(116, agcmem.cpu_of(13518))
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
        if pc == 1062095:  # 33: (NORM)
            nxt = 1062096
            try:
                m.write16(116, agcmem.cpu_of(13521))
                m.write_raw(2097151, 0)
                t_p = nat.work(38, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3957
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1062099:  # 37: (PDDL)
            nxt = 1062100
            try:
                m.write16(116, agcmem.cpu_of(13525))
                m.write_raw(2097151, 0)
                t_p = 1225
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
        if pc == 1062102:  # 40: (NORM)
            nxt = 1062103
            try:
                m.write16(116, agcmem.cpu_of(13528))
                m.write_raw(2097151, 0)
                t_p = nat.work(40, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3957
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1062106:  # 44: (PDDL)
            nxt = 1062107
            try:
                m.write16(116, agcmem.cpu_of(13531))
                m.write_raw(2097151, 0)
                t_n = 2
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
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
        if pc == 1062108:  # 46: (PUSH)
            nxt = 1062109
            try:
                m.write16(116, agcmem.cpu_of(13533))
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
        if pc == 1062110:  # 48: (PDDL)
            nxt = 1062111
            try:
                m.write16(116, agcmem.cpu_of(13535))
                m.write_raw(2097151, 0)
                t_p = nat.work(4, m.read16(80), 45)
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
        if pc == 1062112:  # 50: (PDDL)
            nxt = 1062113
            try:
                m.write16(116, agcmem.cpu_of(13537))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(16346, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 39))))), m.read16(80), 45)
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
        if pc == 1062114:  # 52: (SR4)
            nxt = 1062115
            try:
                m.write16(116, agcmem.cpu_of(13538))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(108))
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
        if pc == 1062115:  # 53: (VSQ)
            nxt = 1062116
            try:
                m.write16(116, agcmem.cpu_of(13540))
                m.write_raw(2097151, 0)
                t_j = 4773
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1062117:  # 55: (BDSU)
            nxt = 1062118
            try:
                m.write16(116, agcmem.cpu_of(13542))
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
        if pc == 1062119:  # 57: (DMP)
            nxt = 1062120
            try:
                m.write16(116, agcmem.cpu_of(13544))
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
        if pc == 1062121:  # 59: (SL)
            nxt = 1062122
            try:
                m.write16(116, agcmem.cpu_of(13547))
                m.write_raw(2097151, 0)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8320, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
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
        if pc == 1062124:  # 62: (DAD)
            nxt = 1062125
            try:
                m.write16(116, agcmem.cpu_of(13549))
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
        if pc == 1062126:  # 64: (DSU)
            nxt = 1062127
            try:
                m.write16(116, agcmem.cpu_of(13551))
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
        if pc == 1062128:  # 66: (DMP)
            nxt = 1062129
            try:
                m.write16(116, agcmem.cpu_of(13554))
                m.write_raw(2097151, 0)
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
        if pc == 1062131:  # 69: (SL)
            nxt = 1062132
            try:
                m.write16(116, agcmem.cpu_of(13557))
                m.write_raw(2097151, 0)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8320, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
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
        if pc == 1062134:  # 73: (PDDL)
            nxt = 1062135
            try:
                m.write16(116, agcmem.cpu_of(13559))
                m.write_raw(2097151, 0)
                t_n = 2
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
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
        if pc == 1062136:  # 75: (SL)
            nxt = 1062137
            try:
                m.write16(116, agcmem.cpu_of(13562))
                m.write_raw(2097151, 0)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8321, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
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
        if pc == 1062139:  # 78: (DAD)
            nxt = 1062140
            try:
                m.write16(116, agcmem.cpu_of(13564))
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
        if pc == 1062143:  # 82: (AXC)
            nxt = 1062144
            try:
                m.write16(116, agcmem.cpu_of(13569))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(10)))
                nxt = 13570
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1062146:  # 85: (AXC)
            nxt = 1062147
            try:
                m.write16(116, agcmem.cpu_of(13573))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(2)))
                nxt = 13574
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ACCOMP_40_pbody(m, pc):
    """Colossus237.ORBITAL_INTEGRATION.ACCOMP@pbody"""
    while True:
        if pc == 13638:  # 160: STOVL  RPQV
            nxt = 13639
            try:
                m.write16(116, agcmem.cpu_of(13638))
                m.write_raw(2097151, 1062214)
                t_p = 1202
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
        if pc == 13640:  # 163: STORE  RPSV
            nxt = 13641
            try:
                m.write16(116, agcmem.cpu_of(13640))
                m.write_raw(2097151, 0)
                t_p = 1215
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
        if pc == 13657:  # 180: STORE  RQVV
            nxt = 13658
            try:
                m.write16(116, agcmem.cpu_of(13657))
                m.write_raw(2097151, 0)
                t_p = 1209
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
        return pc

def GETRPSV_40_pbody(m, pc):
    """Colossus237.ORBITAL_INTEGRATION.GETRPSV@pbody"""
    while True:
        if pc == 13670:  # 193: STORE  RPSV
            nxt = 13671
            try:
                m.write16(116, agcmem.cpu_of(13670))
                m.write_raw(2097151, 0)
                t_p = 1215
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
        return pc

def TIMESTEP_40_pbody(m, pc):
    """Colossus237.ORBITAL_INTEGRATION.TIMESTEP@pbody"""
    while True:
        if pc == 13950:  # 483: STORE  RPQV
            nxt = 13951
            try:
                m.write16(116, agcmem.cpu_of(13950))
                m.write_raw(2097151, 0)
                t_p = 1202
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
        return pc

def INTGRATE_40_tdec(m, pc):
    """Colossus237.ORBITAL_INTEGRATION.INTGRATE@tdec"""
    while True:
        if pc == 13984:  # 518: STOVL  ZV
            nxt = 13985
            try:
                m.write16(116, agcmem.cpu_of(13984))
                m.write_raw(2097151, 1062560)
                t_p = 591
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
        if pc == 13986:  # 520: STORE  YV
            nxt = 13987
            try:
                m.write16(116, agcmem.cpu_of(13986))
                m.write_raw(2097151, 0)
                t_p = 585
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
        return pc

def LUNSPH_40_pbody(m, pc):
    """Colossus237.ORBITAL_INTEGRATION.LUNSPH@pbody"""
    while True:
        if pc == 14015:  # 549: STORE  RPQV
            nxt = 14016
            try:
                m.write16(116, agcmem.cpu_of(14015))
                m.write_raw(2097151, 0)
                t_p = 1202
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
        return pc

def ORIGCHNG(m, pc):
    """Colossus237.ORBITAL_INTEGRATION.ORIGCHNG"""
    while True:
        if pc == 14020:  # 554: STQ CALL
            nxt = 14021
            try:
                m.write16(116, agcmem.cpu_of(14021))
                m.write_raw(2097151, 1062596)
                t_p = 1208
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1062596
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 14023:  # 557: VLOAD VSL*
            nxt = 14024
            try:
                m.write16(116, agcmem.cpu_of(14024))
                m.write_raw(2097151, 1062599)
                t_p = 860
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
        if pc == 14026:  # 560: VSU VSL*
            nxt = 14027
            try:
                m.write16(116, agcmem.cpu_of(14027))
                m.write_raw(2097151, 1062602)
                t_p = 1202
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
        if pc == 14029:  # 564: STORE  RRECT
            nxt = 14030
            try:
                m.write16(116, agcmem.cpu_of(14029))
                m.write_raw(2097151, 0)
                t_p = 834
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
        if pc == 14030:  # 565: STODL  RCV
            nxt = 14031
            try:
                m.write16(116, agcmem.cpu_of(14030))
                m.write_raw(2097151, 1062606)
                t_p = 860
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
        if pc == 14032:  # 567: CALL
            nxt = 14033
            try:
                m.write16(116, agcmem.cpu_of(14033))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(14034)))
                t_j = 26704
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
        if pc == 14034:  # 569: BOF VCOMP
            nxt = 14035
            try:
                m.write16(116, agcmem.cpu_of(14036))
                m.write_raw(2097151, 1062610)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 2048), 2048)
                if ones.eq(t_on, 0):
                    t_j = 14037
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1062610
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 14037:  # 572: PDVL VSL*
            nxt = 14038
            try:
                m.write16(116, agcmem.cpu_of(14038))
                m.write_raw(2097151, 1062613)
                t_p = 866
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
        if pc == 14040:  # 575: VSU
            nxt = 14041
            try:
                m.write16(116, agcmem.cpu_of(14040))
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
        if pc == 14041:  # 576: VSL*
            nxt = 14042
            try:
                m.write16(116, agcmem.cpu_of(14042))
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
        if pc == 14043:  # 578: STORE  VRECT
            nxt = 14044
            try:
                m.write16(116, agcmem.cpu_of(14043))
                m.write_raw(2097151, 0)
                t_p = 840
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
        if pc == 14044:  # 579: STORE  VCV
            nxt = 14045
            try:
                m.write16(116, agcmem.cpu_of(14044))
                m.write_raw(2097151, 0)
                t_p = 866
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
        if pc == 14045:  # 580: LXA,2 SXA,2
            nxt = 14046
            try:
                m.write16(116, agcmem.cpu_of(14046))
                m.write_raw(2097151, 1062621)
                t_p = 1208
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.corr15(m.read16(agcmem.cpu_of(t_p)))))
                nxt = 1062621
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 14048:  # 583: BON GOTO
            nxt = 14049
            try:
                m.write16(116, agcmem.cpu_of(14050))
                m.write_raw(2097151, 1062624)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 2048), 2048)
                if t_on:
                    t_j = 15798
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1062624
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1062596:  # 554: (CALL)
            nxt = 1062597
            try:
                m.write16(116, agcmem.cpu_of(14022))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(14023)))
                t_j = 14052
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
        if pc == 1062599:  # 557: (VSL)
            nxt = 1062600
            try:
                m.write16(116, agcmem.cpu_of(14025))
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
        if pc == 1062602:  # 560: (VSL)
            nxt = 1062603
            try:
                m.write16(116, agcmem.cpu_of(14028))
                m.write_raw(2097151, 0)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8322, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))), 1023), 1024))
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
        if pc == 1062606:  # 565: (DLOAD)
            nxt = 1062607
            try:
                m.write16(116, agcmem.cpu_of(14031))
                m.write_raw(2097151, 0)
                t_p = 846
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
        if pc == 1062610:  # 569: (VCOMP)
            nxt = 1062611
            try:
                m.write16(116, agcmem.cpu_of(14036))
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
        if pc == 1062613:  # 572: (VSL)
            nxt = 1062614
            try:
                m.write16(116, agcmem.cpu_of(14039))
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
        if pc == 1062621:  # 580: (SXA)
            nxt = 1062622
            try:
                m.write16(116, agcmem.cpu_of(14047))
                m.write_raw(2097151, 0)
                t_p = nat.work(42, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))
                nxt = 14048
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1062624:  # 583: (GOTO)
            nxt = 1062625
            try:
                m.write16(116, agcmem.cpu_of(14051))
                m.write_raw(2097151, 0)
                t_j = 15803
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

def RECTIFY(m, pc):
    """Colossus237.ORBITAL_INTEGRATION.RECTIFY"""
    while True:
        if pc == 14052:  # 593: LXA,2 VLOAD
            nxt = 14053
            try:
                m.write16(116, agcmem.cpu_of(14053))
                m.write_raw(2097151, 1062628)
                t_p = 1128
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.corr15(m.read16(agcmem.cpu_of(t_p)))))
                nxt = 1062628
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 14055:  # 596: VSL* VAD
            nxt = 14056
            try:
                m.write16(116, agcmem.cpu_of(14056))
                m.write_raw(2097151, 1062631)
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
        if pc == 14058:  # 599: STORE  RRECT
            nxt = 14059
            try:
                m.write16(116, agcmem.cpu_of(14058))
                m.write_raw(2097151, 0)
                t_p = 834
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
        if pc == 14059:  # 600: STOVL  RCV
            nxt = 14060
            try:
                m.write16(116, agcmem.cpu_of(14059))
                m.write_raw(2097151, 1062635)
                t_p = 860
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
        if pc == 14061:  # 602: VSL* VAD
            nxt = 14062
            try:
                m.write16(116, agcmem.cpu_of(14062))
                m.write_raw(2097151, 1062637)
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
        if pc == 1062628:  # 593: (VLOAD)
            nxt = 1062629
            try:
                m.write16(116, agcmem.cpu_of(14054))
                m.write_raw(2097151, 0)
                t_p = 848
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
        if pc == 1062631:  # 596: (VAD)
            nxt = 1062632
            try:
                m.write16(116, agcmem.cpu_of(14057))
                m.write_raw(2097151, 0)
                t_p = 860
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3536
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1062635:  # 600: (VLOAD)
            nxt = 1062636
            try:
                m.write16(116, agcmem.cpu_of(14060))
                m.write_raw(2097151, 0)
                t_p = 854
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
        if pc == 1062637:  # 602: (VAD)
            nxt = 1062638
            try:
                m.write16(116, agcmem.cpu_of(14063))
                m.write_raw(2097151, 0)
                t_p = 866
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3536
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

def DOW_2e__2e_(m, pc):
    """Colossus237.ORBITAL_INTEGRATION.DOW··"""
    while True:
        if pc == 14216:  # 776: LXA,2 DLOAD*
            nxt = 14217
            try:
                m.write16(116, agcmem.cpu_of(14217))
                m.write_raw(2097151, 1062792)
                t_p = 1128
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.corr15(m.read16(agcmem.cpu_of(t_p)))))
                nxt = 1062792
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 14219:  # 779: STCALL  BETAM
            nxt = 14220
            try:
                m.write16(116, agcmem.cpu_of(14219))
                m.write_raw(2097151, 1062795)
                t_p = 1159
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
        if pc == 14221:  # 781: STORE  FV
            nxt = 14222
            try:
                m.write16(116, agcmem.cpu_of(14221))
                m.write_raw(2097151, 0)
                t_p = 1153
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
        if pc == 14222:  # 782: BOF INCR,1
            nxt = 14223
            try:
                m.write16(116, agcmem.cpu_of(14224))
                m.write_raw(2097151, 1062798)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 4096), 4096)
                if ones.eq(t_on, 0):
                    t_j = 13917
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1062798
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 14226:  # 786: LXC,2 DLOAD*
            nxt = 14227
            try:
                m.write16(116, agcmem.cpu_of(14227))
                m.write_raw(2097151, 1062802)
                t_p = 1128
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.neg15(ones.corr15(m.read16(agcmem.cpu_of(t_p))))))
                nxt = 1062802
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 14229:  # 789: STCALL  BETAM
            nxt = 14230
            try:
                m.write16(116, agcmem.cpu_of(14229))
                m.write_raw(2097151, 1062805)
                t_p = 1159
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
        if pc == 14231:  # 791: BON VSR6
            nxt = 14232
            try:
                m.write16(116, agcmem.cpu_of(14233))
                m.write_raw(2097151, 1062807)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 2048), 2048)
                if t_on:
                    t_j = 14234
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1062807
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 14234:  # 794: VAD
            nxt = 14235
            try:
                m.write16(116, agcmem.cpu_of(14235))
                m.write_raw(2097151, 0)
                t_p = 1153
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3536
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 14236:  # 796: STCALL  FV
            nxt = 14237
            try:
                m.write16(116, agcmem.cpu_of(14236))
                m.write_raw(2097151, 1062812)
                t_p = 1153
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
        if pc == 1062792:  # 776: (DLOAD)
            nxt = 1062793
            try:
                m.write16(116, agcmem.cpu_of(14218))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(16346, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 39))))), m.read16(80), 45)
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
        if pc == 1062795:  # 779: (CALL)
            nxt = 1062796
            try:
                m.write16(116, agcmem.cpu_of(14220))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(14221)))
                t_j = 14238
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
        if pc == 1062798:  # 782: (INCR)
            nxt = 1062799
            try:
                m.write16(116, agcmem.cpu_of(14225))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.add15(ones.corr15(m.read16(nat.add(m.read16(80), 38))), 32761)))
                nxt = 14226
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1062802:  # 786: (DLOAD)
            nxt = 1062803
            try:
                m.write16(116, agcmem.cpu_of(14228))
                m.write_raw(2097151, 0)
                t_p = 16346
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
        if pc == 1062805:  # 789: (CALL)
            nxt = 1062806
            try:
                m.write16(116, agcmem.cpu_of(14230))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(14231)))
                t_j = 14238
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
        if pc == 1062807:  # 791: (VSR6)
            nxt = 1062808
            try:
                m.write16(116, agcmem.cpu_of(14233))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(92))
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
        if pc == 1062812:  # 796: (CALL)
            nxt = 1062813
            try:
                m.write16(116, agcmem.cpu_of(14237))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(14238)))
                t_j = 13917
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

def LAT_2d_LONG(m, pc):
    """Colossus237.LATITUDE_LONGITUDE_SUBROUTINES.LAT-LONG"""
    while True:
        if pc == 15570:  # 48: STQ SETPD
            nxt = 15571
            try:
                m.write16(116, agcmem.cpu_of(15571))
                m.write_raw(2097151, 1064146)
                t_p = 1186
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1064146
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15573:  # 51: STOVL  6D
            nxt = 15574
            try:
                m.write16(116, agcmem.cpu_of(15573))
                m.write_raw(2097151, 1064149)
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
        if pc == 15575:  # 53: PUSH ABVAL
            nxt = 15576
            try:
                m.write16(116, agcmem.cpu_of(15575))
                m.write_raw(2097151, 1064151)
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
        if pc == 15576:  # 54: STODL  ALPHAM
            nxt = 15577
            try:
                m.write16(116, agcmem.cpu_of(15576))
                m.write_raw(2097151, 1064152)
                t_p = 1223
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
        if pc == 15578:  # 56: BOFF COS
            nxt = 15579
            try:
                m.write16(116, agcmem.cpu_of(15580))
                m.write_raw(2097151, 1064154)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 2048), 2048)
                if ones.eq(t_on, 0):
                    t_j = 15581
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1064154
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064146:  # 48: (SETPD)
            nxt = 1064147
            try:
                m.write16(116, agcmem.cpu_of(15572))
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
        if pc == 1064149:  # 51: (VLOAD)
            nxt = 1064150
            try:
                m.write16(116, agcmem.cpu_of(15574))
                m.write_raw(2097151, 0)
                t_p = 1129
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
        if pc == 1064151:  # 53: (ABVAL)
            nxt = 1064152
            try:
                m.write16(116, agcmem.cpu_of(15575))
                m.write_raw(2097151, 0)
                t_j = 4734
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064152:  # 54: (DLOAD)
            nxt = 1064153
            try:
                m.write16(116, agcmem.cpu_of(15577))
                m.write_raw(2097151, 0)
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
        if pc == 1064154:  # 56: (COS)
            nxt = 1064155
            try:
                m.write16(116, agcmem.cpu_of(15580))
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
        return pc

def CALLRTRP(m, pc):
    """Colossus237.LATITUDE_LONGITUDE_SUBROUTINES.CALLRTRP"""
    while True:
        if pc == 15581:  # 59: CALL
            nxt = 15582
            try:
                m.write16(116, agcmem.cpu_of(15582))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(15583)))
                t_j = 27382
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
        if pc == 15583:  # 61: UNIT
            nxt = 15584
            try:
                m.write16(116, agcmem.cpu_of(15583))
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
        if pc == 15584:  # 62: STCALL  ALPHAV
            nxt = 15585
            try:
                m.write16(116, agcmem.cpu_of(15584))
                m.write_raw(2097151, 1064160)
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
        if pc == 15586:  # 64: CALL
            nxt = 15587
            try:
                m.write16(116, agcmem.cpu_of(15587))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(15588)))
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
        if pc == 15588:  # 66: DLOAD DSQ
            nxt = 15589
            try:
                m.write16(116, agcmem.cpu_of(15589))
                m.write_raw(2097151, 1064164)
                t_p = 1129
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
        if pc == 15590:  # 68: PDDL DSQ
            nxt = 15591
            try:
                m.write16(116, agcmem.cpu_of(15591))
                m.write_raw(2097151, 1064166)
                t_p = 1131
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
        if pc == 15592:  # 71: DAD SQRT
            nxt = 15593
            try:
                m.write16(116, agcmem.cpu_of(15592))
                m.write_raw(2097151, 1064168)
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
        if pc == 15593:  # 72: DMP SL1R
            nxt = 15594
            try:
                m.write16(116, agcmem.cpu_of(15594))
                m.write_raw(2097151, 1064169)
                t_p = nat.work(8, m.read16(80), 45)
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
        if pc == 15595:  # 74: STODL  COSTH
            nxt = 15596
            try:
                m.write16(116, agcmem.cpu_of(15595))
                m.write_raw(2097151, 1064171)
                t_p = nat.work(16, m.read16(80), 45)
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
        if pc == 15597:  # 76: STCALL  SINTH
            nxt = 15598
            try:
                m.write16(116, agcmem.cpu_of(15597))
                m.write_raw(2097151, 1064173)
                t_p = nat.work(18, m.read16(80), 45)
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
        if pc == 15599:  # 78: STODL  LAT
            nxt = 15600
            try:
                m.write16(116, agcmem.cpu_of(15599))
                m.write_raw(2097151, 1064175)
                t_p = 579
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
        if pc == 15601:  # 80: STODL  COSTH
            nxt = 15602
            try:
                m.write16(116, agcmem.cpu_of(15601))
                m.write_raw(2097151, 1064177)
                t_p = nat.work(16, m.read16(80), 45)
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
        if pc == 15603:  # 82: STCALL  SINTH
            nxt = 15604
            try:
                m.write16(116, agcmem.cpu_of(15603))
                m.write_raw(2097151, 1064179)
                t_p = nat.work(18, m.read16(80), 45)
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
        if pc == 15605:  # 84: STODL  LONG
            nxt = 15606
            try:
                m.write16(116, agcmem.cpu_of(15605))
                m.write_raw(2097151, 1064181)
                t_p = 581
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
        if pc == 15607:  # 86: DSU
            nxt = 15608
            try:
                m.write16(116, agcmem.cpu_of(15608))
                m.write_raw(2097151, 0)
                t_p = 1184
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
        if pc == 15609:  # 88: STCALL  ALT
            nxt = 15610
            try:
                m.write16(116, agcmem.cpu_of(15609))
                m.write_raw(2097151, 1064185)
                t_p = 583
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
        if pc == 1064160:  # 62: (CALL)
            nxt = 1064161
            try:
                m.write16(116, agcmem.cpu_of(15585))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(15586)))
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
        if pc == 1064164:  # 66: (DSQ)
            nxt = 1064165
            try:
                m.write16(116, agcmem.cpu_of(15589))
                m.write_raw(2097151, 0)
                t_j = 4732
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064166:  # 68: (DSQ)
            nxt = 1064167
            try:
                m.write16(116, agcmem.cpu_of(15591))
                m.write_raw(2097151, 0)
                t_j = 4732
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064168:  # 71: (SQRT)
            nxt = 1064169
            try:
                m.write16(116, agcmem.cpu_of(15592))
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
        if pc == 1064169:  # 72: (SL1R)
            nxt = 1064170
            try:
                m.write16(116, agcmem.cpu_of(15594))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(20))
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
        if pc == 1064171:  # 74: (DLOAD)
            nxt = 1064172
            try:
                m.write16(116, agcmem.cpu_of(15596))
                m.write_raw(2097151, 0)
                t_p = 1133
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
        if pc == 1064173:  # 76: (CALL)
            nxt = 1064174
            try:
                m.write16(116, agcmem.cpu_of(15598))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(15599)))
                t_j = 15667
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
        if pc == 1064175:  # 78: (DLOAD)
            nxt = 1064176
            try:
                m.write16(116, agcmem.cpu_of(15600))
                m.write_raw(2097151, 0)
                t_p = 1129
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
        if pc == 1064177:  # 80: (DLOAD)
            nxt = 1064178
            try:
                m.write16(116, agcmem.cpu_of(15602))
                m.write_raw(2097151, 0)
                t_p = 1131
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
        if pc == 1064179:  # 82: (CALL)
            nxt = 1064180
            try:
                m.write16(116, agcmem.cpu_of(15604))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(15605)))
                t_j = 15667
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
        if pc == 1064181:  # 84: (DLOAD)
            nxt = 1064182
            try:
                m.write16(116, agcmem.cpu_of(15606))
                m.write_raw(2097151, 0)
                t_p = 1223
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
        if pc == 1064185:  # 88: (CALL)
            nxt = 1064186
            try:
                m.write16(116, agcmem.cpu_of(15610))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(15611)))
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

def CLRMOON(m, pc):
    """Colossus237.INTEGRATION_INITIALIZATION.CLRMOON"""
    while True:
        if pc == 15798:  # 349: CLEAR SSP
            nxt = 15799
            try:
                m.write16(116, agcmem.cpu_of(15799))
                m.write_raw(2097151, 1064374)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 2048), 2048)
                m.write16(60, ones.and16(t_w, 63487))
                nxt = 1064374
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15802:  # 353: RVQ
            nxt = 15803
            try:
                m.write16(116, agcmem.cpu_of(15802))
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
        if pc == 1064374:  # 349: (SSP)
            nxt = 1064375
            try:
                m.write16(116, agcmem.cpu_of(15801))
                m.write_raw(2097151, 0)
                t_p = 1128
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(0))
                nxt = 15802
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SETMOON(m, pc):
    """Colossus237.INTEGRATION_INITIALIZATION.SETMOON"""
    while True:
        if pc == 15803:  # 354: SET SSP
            nxt = 15804
            try:
                m.write16(116, agcmem.cpu_of(15804))
                m.write_raw(2097151, 1064379)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 2048), 2048)
                m.write16(60, ones.or16(t_w, 2048))
                nxt = 1064379
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15807:  # 358: RVQ
            nxt = 15808
            try:
                m.write16(116, agcmem.cpu_of(15807))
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
        if pc == 1064379:  # 354: (SSP)
            nxt = 1064380
            try:
                m.write16(116, agcmem.cpu_of(15806))
                m.write_raw(2097151, 0)
                t_p = 1128
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(2))
                nxt = 15807
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def INTEGRVS(m, pc):
    """Colossus237.INTEGRATION_INITIALIZATION.INTEGRVS"""
    while True:
        if pc == 15926:  # 529: SET SSP
            nxt = 15927
            try:
                m.write16(116, agcmem.cpu_of(15927))
                m.write_raw(2097151, 1064502)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 128), 128)
                m.write16(63, ones.or16(t_w, 128))
                nxt = 1064502
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15930:  # 533: BOF SSP
            nxt = 15931
            try:
                m.write16(116, agcmem.cpu_of(15932))
                m.write_raw(2097151, 1064506)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 2048), 2048)
                if ones.eq(t_on, 0):
                    t_j = 15935
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1064506
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15935:  # 538: STQ VLOAD
            nxt = 15936
            try:
                m.write16(116, agcmem.cpu_of(15936))
                m.write_raw(2097151, 1064511)
                t_p = 1164
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1064511
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15938:  # 541: STORE  TDELTAV
            nxt = 15939
            try:
                m.write16(116, agcmem.cpu_of(15938))
                m.write_raw(2097151, 0)
                t_p = 848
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
        if pc == 15939:  # 542: STCALL  TNUV
            nxt = 15940
            try:
                m.write16(116, agcmem.cpu_of(15939))
                m.write_raw(2097151, 1064515)
                t_p = 854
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
        if pc == 15941:  # 544: CLEAR SET
            nxt = 15942
            try:
                m.write16(116, agcmem.cpu_of(15942))
                m.write_raw(2097151, 1064517)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 1), 1)
                m.write16(63, ones.and16(t_w, 65534))
                nxt = 1064517
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 15944:  # 547: SETGO
            nxt = 15945
            try:
                m.write16(116, agcmem.cpu_of(15946))
                m.write_raw(2097151, 0)
                t_w = m.read16(68)
                t_on = ones.eq(ones.and16(t_w, 16384), 16384)
                m.write16(68, ones.or16(t_w, 16384))
                t_j = 15959
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
                nxt = 15947
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064502:  # 529: (SSP)
            nxt = 1064503
            try:
                m.write16(116, agcmem.cpu_of(15929))
                m.write_raw(2097151, 0)
                t_p = 1128
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(0))
                nxt = 15930
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064506:  # 533: (SSP)
            nxt = 1064507
            try:
                m.write16(116, agcmem.cpu_of(15934))
                m.write_raw(2097151, 0)
                t_p = 1128
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(2))
                nxt = 15935
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064511:  # 538: (VLOAD)
            nxt = 1064512
            try:
                m.write16(116, agcmem.cpu_of(15937))
                m.write_raw(2097151, 0)
                t_p = 9002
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
        if pc == 1064515:  # 542: (CALL)
            nxt = 1064516
            try:
                m.write16(116, agcmem.cpu_of(15940))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(15941)))
                t_j = 14052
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
        if pc == 1064517:  # 544: (SET)
            nxt = 1064518
            try:
                m.write16(116, agcmem.cpu_of(15943))
                m.write_raw(2097151, 0)
                t_w = m.read16(68)
                t_on = ones.eq(ones.and16(t_w, 4096), 4096)
                m.write16(68, ones.or16(t_w, 4096))
                nxt = 15944
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ALOADED(m, pc):
    """Colossus237.INTEGRATION_INITIALIZATION.ALOADED"""
    while True:
        if pc == 15959:  # 592: DLOAD
            nxt = 15960
            try:
                m.write16(116, agcmem.cpu_of(15960))
                m.write_raw(2097151, 0)
                t_p = nat.work(32, m.read16(80), 45)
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
        if pc == 15961:  # 594: STORE  TDEC
            nxt = 15962
            try:
                m.write16(116, agcmem.cpu_of(15961))
                m.write_raw(2097151, 0)
                t_p = 576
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
        if pc == 15962:  # 595: BOFF GOTO
            nxt = 15963
            try:
                m.write16(116, agcmem.cpu_of(15964))
                m.write_raw(2097151, 1064538)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 8), 8)
                if ones.eq(t_on, 0):
                    t_j = 16028
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1064538
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064538:  # 595: (GOTO)
            nxt = 1064539
            try:
                m.write16(116, agcmem.cpu_of(15965))
                m.write_raw(2097151, 0)
                t_j = 16016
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

def ENTMID2(m, pc):
    """Colossus237.INTEGRATION_INITIALIZATION.ENTMID2"""
    while True:
        if pc == 16263:  # 965: RTB DAD
            nxt = 16264
            try:
                m.write16(116, agcmem.cpu_of(16264))
                m.write_raw(2097151, 1064839)
                m.write16(116, agcmem.cpu_of(16264))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 23365
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16266:  # 968: STORE  TDEC1
            nxt = 16267
            try:
                m.write16(116, agcmem.cpu_of(16266))
                m.write_raw(2097151, 0)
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
        if pc == 1064839:  # 965: (DAD)
            nxt = 1064840
            try:
                m.write16(116, agcmem.cpu_of(16265))
                m.write_raw(2097151, 0)
                t_p = 16328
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
        return pc

def ENTMID1(m, pc):
    """Colossus237.INTEGRATION_INITIALIZATION.ENTMID1"""
    while True:
        if pc == 16267:  # 970: CALL
            nxt = 16268
            try:
                m.write16(116, agcmem.cpu_of(16268))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16269)))
                t_j = 16121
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
        if pc == 16269:  # 972: CLEAR CALL
            nxt = 16270
            try:
                m.write16(116, agcmem.cpu_of(16270))
                m.write_raw(2097151, 1064845)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 1), 1)
                m.write16(63, ones.and16(t_w, 65534))
                nxt = 1064845
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16272:  # 976: CLEAR SET
            nxt = 16273
            try:
                m.write16(116, agcmem.cpu_of(16273))
                m.write_raw(2097151, 1064848)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 8), 8)
                m.write16(63, ones.and16(t_w, 65527))
                nxt = 1064848
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16275:  # 979: CALL
            nxt = 16276
            try:
                m.write16(116, agcmem.cpu_of(16276))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16277)))
                t_j = 15947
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
        if pc == 16277:  # 981: CLEAR VLOAD
            nxt = 16278
            try:
                m.write16(116, agcmem.cpu_of(16278))
                m.write_raw(2097151, 1064853)
                t_w = m.read16(69)
                t_on = ones.eq(ones.and16(t_w, 2), 2)
                m.write16(69, ones.and16(t_w, 65533))
                nxt = 1064853
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16280:  # 984: STOVL  RN1
            nxt = 16281
            try:
                m.write16(116, agcmem.cpu_of(16280))
                m.write_raw(2097151, 1064856)
                t_p = 665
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
        if pc == 16282:  # 986: STODL  VN1
            nxt = 16283
            try:
                m.write16(116, agcmem.cpu_of(16282))
                m.write_raw(2097151, 1064858)
                t_p = 671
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
        if pc == 16284:  # 988: STORE  PIPTIME1
            nxt = 16285
            try:
                m.write16(116, agcmem.cpu_of(16284))
                m.write_raw(2097151, 0)
                t_p = 677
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
        if pc == 16285:  # 989: SXA,2 SXA,1
            nxt = 16286
            try:
                m.write16(116, agcmem.cpu_of(16286))
                m.write_raw(2097151, 1064861)
                t_p = 2022
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))
                nxt = 1064861
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16288:  # 992: EXIT
            nxt = 16289
            try:
                m.write16(116, agcmem.cpu_of(16288))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 16289
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16289:  # 994: INHINT
            nxt = 16290
            try:
                m.charge(1)
                m.effect('interrupts', 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16290:  # 995: EXTEND
            nxt = 16291
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 16291:  # 996: DCS TIME2
            nxt = 16292
            try:
                m.charge(3)
                t_h = ones.neg16(m.read16(m.addr(20)))
                t_l = ones.neg16(m.read16(nat.add(m.addr(20), 1)))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16292:  # 997: DAS MPAC
            nxt = 16293
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(108), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(108)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(108), 1), t_lo)
                m.write16(m.addr(108), t_hi)
                t_o = ones.overflow(t_hi)
                m.write16(0, 0)
                if t_o:
                    m.write16(0, ones.plus_one16(t_o))
                m.write16(1, 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16293:  # 998: TC TPAGREE
            nxt = 16294
            try:
                m.charge(1)
                m.write16(2, 1958)
                nxt = m.jump(m.addr(3734))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16294:  # 1000: CA IRETURN1
            nxt = 16295
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(599)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16295:  # 1001: TC BANKJUMP
            nxt = 16296
            try:
                m.charge(1)
                m.write16(2, 1960)
                nxt = m.jump(m.addr(2431))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064845:  # 972: (CALL)
            nxt = 1064846
            try:
                m.write16(116, agcmem.cpu_of(16271))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16272)))
                t_j = 15388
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
        if pc == 1064848:  # 976: (SET)
            nxt = 1064849
            try:
                m.write16(116, agcmem.cpu_of(16274))
                m.write_raw(2097151, 0)
                t_w = m.read16(69)
                t_on = ones.eq(ones.and16(t_w, 2), 2)
                m.write16(69, ones.or16(t_w, 2))
                nxt = 16275
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1064853:  # 981: (VLOAD)
            nxt = 1064854
            try:
                m.write16(116, agcmem.cpu_of(16279))
                m.write_raw(2097151, 0)
                t_p = nat.work(0, m.read16(80), 45)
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
        if pc == 1064856:  # 984: (VLOAD)
            nxt = 1064857
            try:
                m.write16(116, agcmem.cpu_of(16281))
                m.write_raw(2097151, 0)
                t_p = nat.work(6, m.read16(80), 45)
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
        if pc == 1064858:  # 986: (DLOAD)
            nxt = 1064859
            try:
                m.write16(116, agcmem.cpu_of(16283))
                m.write_raw(2097151, 0)
                t_p = nat.work(12, m.read16(80), 45)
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
        if pc == 1064861:  # 989: (SXA)
            nxt = 1064862
            try:
                m.write16(116, agcmem.cpu_of(16287))
                m.write_raw(2097151, 0)
                t_p = 2021
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))
                nxt = 16288
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def STARTEN1_40_tdec(m, pc):
    """Colossus237.REENTRY_CONTROL.STARTEN1@tdec"""
    while True:
        if pc == 25657:  # 117: STODL  LAT
            nxt = 25658
            try:
                m.write16(116, agcmem.cpu_of(25657))
                m.write_raw(2097151, 1074233)
                t_p = 579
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
        if pc == 25659:  # 120: STODL  LAT +4
            nxt = 25660
            try:
                m.write16(116, agcmem.cpu_of(25659))
                m.write_raw(2097151, 1074235)
                t_p = 583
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
        return pc

def LSPOS(m, pc):
    """Colossus237.LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.LSPOS"""
    while True:
        if pc == 26696:  # 109: AXT,2
            nxt = 26697
            try:
                m.write16(116, agcmem.cpu_of(26697))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(26737))
                nxt = 26698
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26698:  # 111: AXT,1 GOTO
            nxt = 26699
            try:
                m.write16(116, agcmem.cpu_of(26699))
                m.write_raw(2097151, 1075274)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(26723))
                nxt = 1075274
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1075274:  # 111: (GOTO)
            nxt = 1075275
            try:
                m.write16(116, agcmem.cpu_of(26700))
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

def LUNVEL(m, pc):
    """Colossus237.LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.LUNVEL"""
    while True:
        if pc == 26704:  # 118: AXT,1 GOTO
            nxt = 26705
            try:
                m.write16(116, agcmem.cpu_of(26705))
                m.write_raw(2097151, 1075280)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(26747))
                nxt = 1075280
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1075280:  # 118: (GOTO)
            nxt = 1075281
            try:
                m.write16(116, agcmem.cpu_of(26706))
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

def SOLPOS(m, pc):
    """Colossus237.LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.SOLPOS"""
    while True:
        if pc == 26707:  # 121: STQ AXT,1
            nxt = 26708
            try:
                m.write16(116, agcmem.cpu_of(26708))
                m.write_raw(2097151, 1075283)
                t_p = nat.work(39, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1075283
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1075283:  # 121: (AXT)
            nxt = 1075284
            try:
                m.write16(116, agcmem.cpu_of(26709))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(26723))
                nxt = 26710
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def RES(m, pc):
    """Colossus237.LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.RES"""
    while True:
        if pc == 26723:  # 137: PUSH DMP
            nxt = 26724
            try:
                m.write16(116, agcmem.cpu_of(26723))
                m.write_raw(2097151, 1075299)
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
        if pc == 26725:  # 139: PUSH COS
            nxt = 26726
            try:
                m.write16(116, agcmem.cpu_of(26725))
                m.write_raw(2097151, 1075301)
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
        if pc == 26726:  # 140: VXSC PDDL
            nxt = 26727
            try:
                m.write16(116, agcmem.cpu_of(26727))
                m.write_raw(2097151, 1075302)
                t_p = 1114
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
        if pc == 26728:  # 142: SIN PDVL
            nxt = 26729
            try:
                m.write16(116, agcmem.cpu_of(26728))
                m.write_raw(2097151, 1075304)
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
        if pc == 26730:  # 144: PUSH UNIT
            nxt = 26731
            try:
                m.write16(116, agcmem.cpu_of(26730))
                m.write_raw(2097151, 1075306)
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
        if pc == 26731:  # 145: VXV UNIT
            nxt = 26732
            try:
                m.write16(116, agcmem.cpu_of(26732))
                m.write_raw(2097151, 1075307)
                t_p = 1120
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3863
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26733:  # 147: VXV VSL1
            nxt = 26734
            try:
                m.write16(116, agcmem.cpu_of(26733))
                m.write_raw(2097151, 1075309)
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
                t_j = 3863
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26734:  # 148: VXSC VAD
            nxt = 26735
            try:
                m.write16(116, agcmem.cpu_of(26734))
                m.write_raw(2097151, 1075310)
                t_n = 6
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(115))), 1):
                    t_n = 6
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(115))), 2):
                    t_n = 2
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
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
        if pc == 26735:  # 149: VSL1 GOTO
            nxt = 26736
            try:
                m.write16(116, agcmem.cpu_of(26735))
                m.write_raw(2097151, 1075311)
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
        if pc == 1075299:  # 137: (DMP)
            nxt = 1075300
            try:
                m.write16(116, agcmem.cpu_of(26724))
                m.write_raw(2097151, 0)
                t_p = 1126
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
        if pc == 1075301:  # 139: (COS)
            nxt = 1075302
            try:
                m.write16(116, agcmem.cpu_of(26725))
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
        if pc == 1075302:  # 140: (PDDL)
            nxt = 1075303
            try:
                m.write16(116, agcmem.cpu_of(26727))
                m.write_raw(2097151, 0)
                t_n = 2
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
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
        if pc == 1075304:  # 142: (PDVL)
            nxt = 1075305
            try:
                m.write16(116, agcmem.cpu_of(26729))
                m.write_raw(2097151, 0)
                t_p = 1114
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
        if pc == 1075306:  # 144: (UNIT)
            nxt = 1075307
            try:
                m.write16(116, agcmem.cpu_of(26730))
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
        if pc == 1075307:  # 145: (UNIT)
            nxt = 1075308
            try:
                m.write16(116, agcmem.cpu_of(26732))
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
        if pc == 1075309:  # 147: (VSL1)
            nxt = 1075310
            try:
                m.write16(116, agcmem.cpu_of(26733))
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
        if pc == 1075310:  # 148: (VAD)
            nxt = 1075311
            try:
                m.write16(116, agcmem.cpu_of(26734))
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
                t_j = 3536
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1075311:  # 149: (GOTO)
            nxt = 1075312
            try:
                m.write16(116, agcmem.cpu_of(26736))
                m.write_raw(2097151, 0)
                t_p = nat.work(39, m.read16(80), 45)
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

def RESA(m, pc):
    """Colossus237.LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.RESA"""
    while True:
        if pc == 26737:  # 151: STODL  2D
            nxt = 26738
            try:
                m.write16(116, agcmem.cpu_of(26737))
                m.write_raw(2097151, 1075313)
                t_p = nat.work(2, m.read16(80), 45)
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
        if pc == 1075313:  # 151: (DLOAD)
            nxt = 1075314
            try:
                m.write16(116, agcmem.cpu_of(26737))
                m.write_raw(2097151, 0)
                t_n = 2
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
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
        return pc

def REM(m, pc):
    """Colossus237.LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.REM"""
    while True:
        if pc == 26738:  # 152: AXT,1 PDVL
            nxt = 26739
            try:
                m.write16(116, agcmem.cpu_of(26739))
                m.write_raw(2097151, 1075314)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(54))
                nxt = 1075314
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1075314:  # 152: (PDVL)
            nxt = 1075315
            try:
                m.write16(116, agcmem.cpu_of(26740))
                m.write_raw(2097151, 0)
                t_p = 1054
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
        return pc

def REMA(m, pc):
    """Colossus237.LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.REMA"""
    while True:
        if pc == 26741:  # 155: VXSC VAD*
            nxt = 26742
            try:
                m.write16(116, agcmem.cpu_of(26742))
                m.write_raw(2097151, 1075317)
                t_p = nat.work(0, m.read16(80), 45)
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
        if pc == 26744:  # 158: TIX,1 VSL2
            nxt = 26745
            try:
                m.write16(116, agcmem.cpu_of(26745))
                m.write_raw(2097151, 1075320)
                t_d = nat.sub(nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))), nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 40)))))
                if nat.gt(t_d, 0):
                    m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.add15(ones.corr15(m.read16(nat.add(m.read16(80), 38))), ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 40)))))))
                    t_j = 26741
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1075320
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26746:  # 160: RVQ
            nxt = 26747
            try:
                m.write16(116, agcmem.cpu_of(26746))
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
        if pc == 1075317:  # 155: (VAD)
            nxt = 1075318
            try:
                m.write16(116, agcmem.cpu_of(26743))
                m.write_raw(2097151, 0)
                t_p = 1054
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3536
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1075320:  # 158: (VSL2)
            nxt = 1075321
            try:
                m.write16(116, agcmem.cpu_of(26745))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(20))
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

def VEM(m, pc):
    """Colossus237.LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.VEM"""
    while True:
        if pc == 26747:  # 161: AXT,1 PDDL
            nxt = 26748
            try:
                m.write16(116, agcmem.cpu_of(26748))
                m.write_raw(2097151, 1075323)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(48))
                nxt = 1075323
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26750:  # 164: PUSH VXSC
            nxt = 26751
            try:
                m.write16(116, agcmem.cpu_of(26750))
                m.write_raw(2097151, 1075326)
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
        if pc == 1075323:  # 161: (PDDL)
            nxt = 1075324
            try:
                m.write16(116, agcmem.cpu_of(26749))
                m.write_raw(2097151, 0)
                t_p = 26763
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
        if pc == 1075326:  # 164: (VXSC)
            nxt = 1075327
            try:
                m.write16(116, agcmem.cpu_of(26751))
                m.write_raw(2097151, 0)
                t_p = 1054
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
        return pc

def VEMA(m, pc):
    """Colossus237.LUNAR_AND_SOLAR_EPHEMERIDES_SUBROUTINES.VEMA"""
    while True:
        if pc == 26752:  # 166: VXSC
            nxt = 26753
            try:
                m.write16(116, agcmem.cpu_of(26753))
                m.write_raw(2097151, 0)
                t_p = nat.work(0, m.read16(80), 45)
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
        if pc == 26754:  # 169: STODL  4D
            nxt = 26755
            try:
                m.write16(116, agcmem.cpu_of(26754))
                m.write_raw(2097151, 1075330)
                t_p = nat.work(4, m.read16(80), 45)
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
        if pc == 26755:  # 170: DSU PUSH
            nxt = 26756
            try:
                m.write16(116, agcmem.cpu_of(26756))
                m.write_raw(2097151, 1075331)
                t_p = 26765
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
        if pc == 26757:  # 172: VXSC* VAD
            nxt = 26758
            try:
                m.write16(116, agcmem.cpu_of(26758))
                m.write_raw(2097151, 1075333)
                t_p = 1054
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
        if pc == 26760:  # 175: TIX,1 VSL2
            nxt = 26761
            try:
                m.write16(116, agcmem.cpu_of(26761))
                m.write_raw(2097151, 1075336)
                t_d = nat.sub(nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))), nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 40)))))
                if nat.gt(t_d, 0):
                    m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.add15(ones.corr15(m.read16(nat.add(m.read16(80), 38))), ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 40)))))))
                    t_j = 26752
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1075336
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26762:  # 177: RVQ
            nxt = 26763
            try:
                m.write16(116, agcmem.cpu_of(26762))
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
        if pc == 1075330:  # 169: (DLOAD)
            nxt = 1075331
            try:
                m.write16(116, agcmem.cpu_of(26754))
                m.write_raw(2097151, 0)
                t_n = 2
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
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
        if pc == 1075331:  # 170: (PUSH)
            nxt = 1075332
            try:
                m.write16(116, agcmem.cpu_of(26756))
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
        if pc == 1075333:  # 172: (VAD)
            nxt = 1075334
            try:
                m.write16(116, agcmem.cpu_of(26759))
                m.write_raw(2097151, 0)
                t_p = nat.work(4, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3536
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1075336:  # 175: (VSL2)
            nxt = 1075337
            try:
                m.write16(116, agcmem.cpu_of(26761))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(20))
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

def RANGERD2(m, pc):
    """Colossus237.P20-P25.RANGERD2"""
    while True:
        if pc == 27939:  # 1152: SET
            nxt = 27940
            try:
                m.write16(116, agcmem.cpu_of(27940))
                m.write_raw(2097151, 0)
                t_w = m.read16(69)
                t_on = ones.eq(ones.and16(t_w, 128), 128)
                m.write16(69, ones.or16(t_w, 128))
                nxt = 27941
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27941:  # 1154: STORE  VHFRANGE
            nxt = 27942
            try:
                m.write16(116, agcmem.cpu_of(27941))
                m.write_raw(2097151, 0)
                t_p = 686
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
        if pc == 27942:  # 1155: RVQ
            nxt = 27943
            try:
                m.write16(116, agcmem.cpu_of(27942))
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
        return pc

def INTWAKUP(m, pc):
    """Colossus237.INTEGRATION_INITIALIZATION.INTWAKUP"""
    while True:
        if pc == 28096:  # 1095: SSP CALL
            nxt = 28097
            try:
                m.write16(116, agcmem.cpu_of(28098))
                m.write_raw(2097151, 1076672)
                t_p = 833
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(0))
                nxt = 1076672
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 28100:  # 1099: EXIT
            nxt = 28101
            try:
                m.write16(116, agcmem.cpu_of(28100))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 28101
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 28101:  # 1101: TC PHASCHNG
            nxt = 28102
            try:
                m.charge(1)
                m.write16(2, 1478)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 28103:  # 1103: TC INTWAKUQ
            nxt = 28104
            try:
                m.charge(1)
                m.write16(2, 1480)
                nxt = m.jump(m.addr(216))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1076672:  # 1095: (CALL)
            nxt = 1076673
            try:
                m.write16(116, agcmem.cpu_of(28099))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(28100)))
                t_j = 16132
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

def LLASRDA(m, pc):
    """Colossus237.P20-P25.LLASRDA"""
    while True:
        if pc == 29413:  # 2272: DLOAD
            nxt = 29414
            try:
                m.write16(116, agcmem.cpu_of(29414))
                m.write_raw(2097151, 0)
                t_p = 1265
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
        if pc == 29415:  # 2274: STODL  ALT
            nxt = 29416
            try:
                m.write16(116, agcmem.cpu_of(29415))
                m.write_raw(2097151, 1077991)
                t_p = 583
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
        if pc == 29417:  # 2276: SL1
            nxt = 29418
            try:
                m.write16(116, agcmem.cpu_of(29417))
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
        if pc == 29418:  # 2277: STORE  LONG
            nxt = 29419
            try:
                m.write16(116, agcmem.cpu_of(29418))
                m.write_raw(2097151, 0)
                t_p = 581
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
        if pc == 29419:  # 2278: RVQ
            nxt = 29420
            try:
                m.write16(116, agcmem.cpu_of(29419))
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
        if pc == 1077991:  # 2274: (DLOAD)
            nxt = 1077992
            try:
                m.write16(116, agcmem.cpu_of(29416))
                m.write_raw(2097151, 0)
                t_p = 1263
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
        return pc

def AGAIN(m, pc):
    """Colossus237.P40-P47.AGAIN"""
    while True:
        if pc == 29619:  # 1254: STQ CALL
            nxt = 29620
            try:
                m.write16(116, agcmem.cpu_of(29620))
                m.write_raw(2097151, 1078195)
                t_p = 2008
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1078195
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 29622:  # 1257: SXA,2 SXA,1
            nxt = 29623
            try:
                m.write16(116, agcmem.cpu_of(29623))
                m.write_raw(2097151, 1078198)
                t_p = 2022
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))
                nxt = 1078198
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 29625:  # 1260: VLOAD
            nxt = 29626
            try:
                m.write16(116, agcmem.cpu_of(29626))
                m.write_raw(2097151, 0)
                t_p = nat.work(0, m.read16(80), 45)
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
        if pc == 29627:  # 1262: STORE  RTIG
            nxt = 29628
            try:
                m.write16(116, agcmem.cpu_of(29627))
                m.write_raw(2097151, 0)
                t_p = 1945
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
        if pc == 29628:  # 1263: STOVL  RINIT
            nxt = 29629
            try:
                m.write16(116, agcmem.cpu_of(29628))
                m.write_raw(2097151, 1078204)
                t_p = 1911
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
        if pc == 29630:  # 1265: STORE  VTIG
            nxt = 29631
            try:
                m.write16(116, agcmem.cpu_of(29630))
                m.write_raw(2097151, 0)
                t_p = 1951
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
        if pc == 29631:  # 1266: STORE  VINIT
            nxt = 29632
            try:
                m.write16(116, agcmem.cpu_of(29631))
                m.write_raw(2097151, 0)
                t_p = 1917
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
        if pc == 29632:  # 1267: SETPD SLOAD
            nxt = 29633
            try:
                m.write16(116, agcmem.cpu_of(29633))
                m.write_raw(2097151, 1078208)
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
        if pc == 29635:  # 1270: PDDL BON
            nxt = 29636
            try:
                m.write16(116, agcmem.cpu_of(29636))
                m.write_raw(2097151, 1078211)
                t_p = 29615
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
        if pc == 29639:  # 1274: DLOAD
            nxt = 29640
            try:
                m.write16(116, agcmem.cpu_of(29640))
                m.write_raw(2097151, 0)
                t_p = 29617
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
        if pc == 29641:  # 1276: PUSH CALL
            nxt = 29642
            try:
                m.write16(116, agcmem.cpu_of(29641))
                m.write_raw(2097151, 1078217)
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
        if pc == 29643:  # 1279: SETPD GOTO
            nxt = 29644
            try:
                m.write16(116, agcmem.cpu_of(29644))
                m.write_raw(2097151, 1078219)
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
        if pc == 1078195:  # 1254: (CALL)
            nxt = 1078196
            try:
                m.write16(116, agcmem.cpu_of(29621))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(29622)))
                t_j = 15890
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
        if pc == 1078198:  # 1257: (SXA)
            nxt = 1078199
            try:
                m.write16(116, agcmem.cpu_of(29624))
                m.write_raw(2097151, 0)
                t_p = 2021
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))
                nxt = 29625
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078204:  # 1263: (VLOAD)
            nxt = 1078205
            try:
                m.write16(116, agcmem.cpu_of(29629))
                m.write_raw(2097151, 0)
                t_p = nat.work(6, m.read16(80), 45)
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
        if pc == 1078208:  # 1267: (SLOAD)
            nxt = 1078209
            try:
                m.write16(116, agcmem.cpu_of(29634))
                m.write_raw(2097151, 0)
                t_p = 27353
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3368
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078211:  # 1270: (BON)
            nxt = 1078212
            try:
                m.write16(116, agcmem.cpu_of(29638))
                m.write_raw(2097151, 0)
                t_w = m.read16(67)
                t_on = ones.eq(ones.and16(t_w, 512), 512)
                if t_on:
                    t_j = 29641
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 29639
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078217:  # 1276: (CALL)
            nxt = 1078218
            try:
                m.write16(116, agcmem.cpu_of(29642))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(29643)))
                t_j = 13312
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
        if pc == 1078219:  # 1279: (GOTO)
            nxt = 1078220
            try:
                m.write16(116, agcmem.cpu_of(29645))
                m.write_raw(2097151, 0)
                t_p = 2008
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

def POINTAXS(m, pc):
    """Colossus237.P20-P25.POINTAXS"""
    while True:
        if pc == 29882:  # 2813: STQ SLOAD
            nxt = 29883
            try:
                m.write16(116, agcmem.cpu_of(29883))
                m.write_raw(2097151, 1078458)
                t_p = 616
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1078458
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 29885:  # 2817: BHIZ SLOAD
            nxt = 29886
            try:
                m.write16(116, agcmem.cpu_of(29886))
                m.write_raw(2097151, 1078461)
                if ones.is_zero16(m.read16(108)):
                    t_j = 29895
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1078461
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 29888:  # 2820: BHIZ CALL
            nxt = 29889
            try:
                m.write16(116, agcmem.cpu_of(29889))
                m.write_raw(2097151, 1078464)
                if ones.is_zero16(m.read16(108)):
                    t_j = 29893
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1078464
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 29891:  # 2823: GOTO
            nxt = 29892
            try:
                m.write16(116, agcmem.cpu_of(29892))
                m.write_raw(2097151, 0)
                t_j = 29895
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
        if pc == 1078458:  # 2813: (SLOAD)
            nxt = 1078459
            try:
                m.write16(116, agcmem.cpu_of(29884))
                m.write_raw(2097151, 0)
                t_p = 1513
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3368
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078461:  # 2817: (SLOAD)
            nxt = 1078462
            try:
                m.write16(116, agcmem.cpu_of(29887))
                m.write_raw(2097151, 0)
                t_p = 1515
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3368
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078464:  # 2820: (CALL)
            nxt = 1078465
            try:
                m.write16(116, agcmem.cpu_of(29890))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(29891)))
                t_j = 30260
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

def R23_2e_2(m, pc):
    """Colossus237.P20-P25.R23·2"""
    while True:
        if pc == 29907:  # 2839: SET CALL
            nxt = 29908
            try:
                m.write16(116, agcmem.cpu_of(29908))
                m.write_raw(2097151, 1078483)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 32), 32)
                m.write16(63, ones.or16(t_w, 32))
                nxt = 1078483
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 29910:  # 2842: EXIT
            nxt = 29911
            try:
                m.write16(116, agcmem.cpu_of(29910))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 29911
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 29911:  # 2843: TC PHASCHNG
            nxt = 29912
            try:
                m.charge(1)
                m.write16(2, 1240)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 29913:  # 2845: TC INTPRET
            nxt = 29914
            try:
                m.charge(1)
                m.write16(2, 1242)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 29914:  # 2846: CALL
            nxt = 29915
            try:
                m.write16(116, agcmem.cpu_of(29915))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(29916)))
                t_j = 30199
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
        if pc == 29916:  # 2848: BOFF VLOAD
            nxt = 29917
            try:
                m.write16(116, agcmem.cpu_of(29918))
                m.write_raw(2097151, 1078492)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 512), 512)
                if ones.eq(t_on, 0):
                    t_j = 29921
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1078492
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 29920:  # 2852: STORE  RZC
            nxt = 29921
            try:
                m.write16(116, agcmem.cpu_of(29920))
                m.write_raw(2097151, 0)
                t_p = 1942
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
        if pc == 1078483:  # 2839: (CALL)
            nxt = 1078484
            try:
                m.write16(116, agcmem.cpu_of(29909))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(29910)))
                t_j = 15947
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
        if pc == 1078492:  # 2848: (VLOAD)
            nxt = 1078493
            try:
                m.write16(116, agcmem.cpu_of(29919))
                m.write_raw(2097151, 0)
                t_p = 1209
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

def R23_2e_5(m, pc):
    """Colossus237.P20-P25.R23·5"""
    while True:
        if pc == 29933:  # 2866: STORE  RL
            nxt = 29934
            try:
                m.write16(116, agcmem.cpu_of(29933))
                m.write_raw(2097151, 0)
                t_p = 1972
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
        if pc == 29934:  # 2867: VSU SETPD
            nxt = 29935
            try:
                m.write16(116, agcmem.cpu_of(29935))
                m.write_raw(2097151, 1078510)
                t_p = 1942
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
        if pc == 29937:  # 2870: STORE  RCLL
            nxt = 29938
            try:
                m.write16(116, agcmem.cpu_of(29937))
                m.write_raw(2097151, 0)
                t_p = 1966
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
        if pc == 29938:  # 2871: GOTO
            nxt = 29939
            try:
                m.write16(116, agcmem.cpu_of(29939))
                m.write_raw(2097151, 0)
                t_p = 616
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
        if pc == 1078510:  # 2867: (SETPD)
            nxt = 1078511
            try:
                m.write16(116, agcmem.cpu_of(29936))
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
        return pc

def HORIZ(m, pc):
    """Colossus237.P20-P25.HORIZ"""
    while True:
        if pc == 30039:  # 2976: STQ SETPD
            nxt = 30040
            try:
                m.write16(116, agcmem.cpu_of(30040))
                m.write_raw(2097151, 1078615)
                t_p = 1978
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1078615
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30042:  # 2979: DLOAD PDDL
            nxt = 30043
            try:
                m.write16(116, agcmem.cpu_of(30043))
                m.write_raw(2097151, 1078618)
                t_p = 971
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
        if pc == 30045:  # 2982: PDDL PDVL
            nxt = 30046
            try:
                m.write16(116, agcmem.cpu_of(30046))
                m.write_raw(2097151, 1078621)
                t_p = 27359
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
        if pc == 30048:  # 2985: VXV UNIT
            nxt = 30049
            try:
                m.write16(116, agcmem.cpu_of(30049))
                m.write_raw(2097151, 1078624)
                t_p = 1942
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3863
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30050:  # 2987: STOVL  UBAR2
            nxt = 30051
            try:
                m.write16(116, agcmem.cpu_of(30050))
                m.write_raw(2097151, 1078626)
                t_p = 1936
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
        if pc == 30051:  # 2988: VXV UNIT
            nxt = 30052
            try:
                m.write16(116, agcmem.cpu_of(30052))
                m.write_raw(2097151, 1078627)
                t_p = 1936
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3863
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30053:  # 2990: STOVL  UBAR0
            nxt = 30054
            try:
                m.write16(116, agcmem.cpu_of(30053))
                m.write_raw(2097151, 1078629)
                t_p = 1924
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
        if pc == 30055:  # 2992: VXV UNIT
            nxt = 30056
            try:
                m.write16(116, agcmem.cpu_of(30056))
                m.write_raw(2097151, 1078631)
                t_p = 1924
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3863
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30057:  # 2994: STORE  UBAR1
            nxt = 30058
            try:
                m.write16(116, agcmem.cpu_of(30057))
                m.write_raw(2097151, 0)
                t_p = 1930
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
        if pc == 30058:  # 2995: BON DOT
            nxt = 30059
            try:
                m.write16(116, agcmem.cpu_of(30060))
                m.write_raw(2097151, 1078634)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 2048), 2048)
                if t_on:
                    t_j = 30186
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1078634
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30062:  # 2999: STCALL  ALPHAV +4
            nxt = 30063
            try:
                m.write16(116, agcmem.cpu_of(30062))
                m.write_raw(2097151, 1078638)
                t_p = 1133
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
        if pc == 30064:  # 3001: DAD PDDL
            nxt = 30065
            try:
                m.write16(116, agcmem.cpu_of(30065))
                m.write_raw(2097151, 1078640)
                t_p = 779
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
        if pc == 30067:  # 3004: DAD PUSH
            nxt = 30068
            try:
                m.write16(116, agcmem.cpu_of(30068))
                m.write_raw(2097151, 1078643)
                t_p = 779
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
        if pc == 1078615:  # 2976: (SETPD)
            nxt = 1078616
            try:
                m.write16(116, agcmem.cpu_of(30041))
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
        if pc == 1078618:  # 2979: (PDDL)
            nxt = 1078619
            try:
                m.write16(116, agcmem.cpu_of(30044))
                m.write_raw(2097151, 0)
                t_p = 973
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
        if pc == 1078621:  # 2982: (PDVL)
            nxt = 1078622
            try:
                m.write16(116, agcmem.cpu_of(30047))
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
        if pc == 1078624:  # 2985: (UNIT)
            nxt = 1078625
            try:
                m.write16(116, agcmem.cpu_of(30049))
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
        if pc == 1078626:  # 2987: (VLOAD)
            nxt = 1078627
            try:
                m.write16(116, agcmem.cpu_of(30050))
                m.write_raw(2097151, 0)
                t_n = 6
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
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
        if pc == 1078627:  # 2988: (UNIT)
            nxt = 1078628
            try:
                m.write16(116, agcmem.cpu_of(30052))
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
        if pc == 1078629:  # 2990: (VLOAD)
            nxt = 1078630
            try:
                m.write16(116, agcmem.cpu_of(30054))
                m.write_raw(2097151, 0)
                t_p = 1936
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
        if pc == 1078631:  # 2992: (UNIT)
            nxt = 1078632
            try:
                m.write16(116, agcmem.cpu_of(30056))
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
        if pc == 1078634:  # 2995: (DOT)
            nxt = 1078635
            try:
                m.write16(116, agcmem.cpu_of(30061))
                m.write_raw(2097151, 0)
                t_p = nat.work(0, m.read16(80), 45)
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
        if pc == 1078638:  # 2999: (CALL)
            nxt = 1078639
            try:
                m.write16(116, agcmem.cpu_of(30063))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30064)))
                t_j = 15647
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
        if pc == 1078640:  # 3001: (PDDL)
            nxt = 1078641
            try:
                m.write16(116, agcmem.cpu_of(30066))
                m.write_raw(2097151, 0)
                t_p = 30233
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
        if pc == 1078643:  # 3004: (PUSH)
            nxt = 1078644
            try:
                m.write16(116, agcmem.cpu_of(30068))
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
        return pc

def RECT_2e_5(m, pc):
    """Colossus237.P20-P25.RECT·5"""
    while True:
        if pc == 30215:  # 3155: VLOAD VSR7
            nxt = 30216
            try:
                m.write16(116, agcmem.cpu_of(30216))
                m.write_raw(2097151, 1078791)
                t_p = 890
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
        if pc == 30217:  # 3157: VSR* VAD
            nxt = 30218
            try:
                m.write16(116, agcmem.cpu_of(30218))
                m.write_raw(2097151, 1078793)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8576, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))), 1023), 1024))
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
        if pc == 30220:  # 3160: VSR*
            nxt = 30221
            try:
                m.write16(116, agcmem.cpu_of(30221))
                m.write_raw(2097151, 0)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8576, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))), 1023), 1024))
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
        if pc == 30222:  # 3162: STOVL  RZC
            nxt = 30223
            try:
                m.write16(116, agcmem.cpu_of(30222))
                m.write_raw(2097151, 1078798)
                t_p = 1942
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
        if pc == 30224:  # 3164: VSR4 VSR*
            nxt = 30225
            try:
                m.write16(116, agcmem.cpu_of(30224))
                m.write_raw(2097151, 1078800)
                m.write16(0, ones.ext16(60))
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
        if pc == 30226:  # 3166: VAD VSR*
            nxt = 30227
            try:
                m.write16(116, agcmem.cpu_of(30227))
                m.write_raw(2097151, 1078802)
                t_p = 908
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3536
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30229:  # 3169: STORE  VZC
            nxt = 30230
            try:
                m.write16(116, agcmem.cpu_of(30229))
                m.write_raw(2097151, 0)
                t_p = 1948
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
        if pc == 30230:  # 3170: RVQ
            nxt = 30231
            try:
                m.write16(116, agcmem.cpu_of(30230))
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
        if pc == 1078791:  # 3155: (VSR7)
            nxt = 1078792
            try:
                m.write16(116, agcmem.cpu_of(30216))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(108))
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
        if pc == 1078793:  # 3157: (VAD)
            nxt = 1078794
            try:
                m.write16(116, agcmem.cpu_of(30219))
                m.write_raw(2097151, 0)
                t_p = 902
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3536
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078798:  # 3162: (VLOAD)
            nxt = 1078799
            try:
                m.write16(116, agcmem.cpu_of(30223))
                m.write_raw(2097151, 0)
                t_p = 896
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
        if pc == 1078800:  # 3164: (VSR)
            nxt = 1078801
            try:
                m.write16(116, agcmem.cpu_of(30225))
                m.write_raw(2097151, 0)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8576, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))), 1023), 1024))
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
        if pc == 1078802:  # 3166: (VSR)
            nxt = 1078803
            try:
                m.write16(116, agcmem.cpu_of(30228))
                m.write_raw(2097151, 0)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8576, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))), 1023), 1024))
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

def LUNLMKLD(m, pc):
    """Colossus237.P20-P25.LUNLMKLD"""
    while True:
        if pc == 30260:  # 3192: SLOAD
            nxt = 30261
            try:
                m.write16(116, agcmem.cpu_of(30261))
                m.write_raw(2097151, 0)
                t_p = 1515
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3368
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30262:  # 3194: BHIZ DSU
            nxt = 30263
            try:
                m.write16(116, agcmem.cpu_of(30263))
                m.write_raw(2097151, 1078838)
                if ones.is_zero16(m.read16(108)):
                    t_j = 30273
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1078838
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30265:  # 3197: SL1 LXC,1
            nxt = 30266
            try:
                m.write16(116, agcmem.cpu_of(30265))
                m.write_raw(2097151, 1078841)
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
        if pc == 30267:  # 3199: DLOAD* PDDL*
            nxt = 30268
            try:
                m.write16(116, agcmem.cpu_of(30268))
                m.write_raw(2097151, 1078843)
                t_p = nat.work(nat.sub(30660, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 30270:  # 3202: PDDL* VDEF
            nxt = 30271
            try:
                m.write16(116, agcmem.cpu_of(30271))
                m.write_raw(2097151, 1078846)
                t_p = nat.work(nat.sub(30560, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 30272:  # 3204: STORE  LAT
            nxt = 30273
            try:
                m.write16(116, agcmem.cpu_of(30272))
                m.write_raw(2097151, 0)
                t_p = 579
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
        if pc == 1078838:  # 3194: (DSU)
            nxt = 1078839
            try:
                m.write16(116, agcmem.cpu_of(30264))
                m.write_raw(2097151, 0)
                t_p = 29605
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
        if pc == 1078841:  # 3197: (LXC)
            nxt = 1078842
            try:
                m.write16(116, agcmem.cpu_of(30266))
                m.write_raw(2097151, 0)
                t_p = 108
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(ones.corr15(m.read16(agcmem.cpu_of(t_p))))))
                nxt = 30267
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078843:  # 3199: (PDDL)
            nxt = 1078844
            try:
                m.write16(116, agcmem.cpu_of(30269))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(30610, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 1078846:  # 3202: (VDEF)
            nxt = 1078847
            try:
                m.write16(116, agcmem.cpu_of(30271))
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
        return pc

def CALCTLS_40_xr1hold(m, pc):
    """Colossus237.LUNAR_LANDMARK_SELECTION_FOR_CM.CALCTLS@xr1hold"""
    while True:
        if pc == 30380:  # 56: STORE  POSVECT
            nxt = 30381
            try:
                m.write16(116, agcmem.cpu_of(30380))
                m.write_raw(2097151, 0)
                t_p = 1246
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
        if pc == 30383:  # 59: STODL  VELVECT
            nxt = 30384
            try:
                m.write16(116, agcmem.cpu_of(30383))
                m.write_raw(2097151, 1078959)
                t_p = 1252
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
        if pc == 30385:  # 61: STCALL  VECTIME
            nxt = 30386
            try:
                m.write16(116, agcmem.cpu_of(30385))
                m.write_raw(2097151, 1078961)
                t_p = 1234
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
        if pc == 30390:  # 66: STCALL  LONGSAVE
            nxt = 30391
            try:
                m.write16(116, agcmem.cpu_of(30390))
                m.write_raw(2097151, 1078966)
                t_p = 1244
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
        return pc

def PROCLMKS(m, pc):
    """Colossus237.LUNAR_LANDMARK_SELECTION_FOR_CM.PROCLMKS"""
    while True:
        if pc == 30400:  # 77: TC INTPRET
            nxt = 30401
            try:
                m.charge(1)
                m.write16(2, 1729)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30401:  # 78: AXT,1 AXC,2
            nxt = 30402
            try:
                m.write16(116, agcmem.cpu_of(30402))
                m.write_raw(2097151, 1078977)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(5))
                nxt = 1078977
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30404:  # 81: SXA,2 SET
            nxt = 30405
            try:
                m.write16(116, agcmem.cpu_of(30405))
                m.write_raw(2097151, 1078980)
                t_p = 1236
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))
                nxt = 1078980
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078977:  # 78: (AXC)
            nxt = 1078978
            try:
                m.write16(116, agcmem.cpu_of(30403))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.neg15(2)))
                nxt = 30404
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078980:  # 81: (SET)
            nxt = 1078981
            try:
                m.write16(116, agcmem.cpu_of(30406))
                m.write_raw(2097151, 0)
                t_w = m.read16(61)
                t_on = ones.eq(ones.and16(t_w, 4096), 4096)
                m.write16(61, ones.or16(t_w, 4096))
                nxt = 30407
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def MATRXJOB_40_elev(m, pc):
    """Colossus237.P11.MATRXJOB@elev"""
    while True:
        if pc == 32856:  # 252: SSP
            nxt = 32857
            try:
                m.write16(116, agcmem.cpu_of(32858))
                m.write_raw(2097151, 0)
                t_p = 2022
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(0))
                nxt = 32859
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def MATRXJOB_40_tdec(m, pc):
    """Colossus237.P11.MATRXJOB@tdec"""
    while True:
        if pc == 32864:  # 260: STODL  LAT
            nxt = 32865
            try:
                m.write16(116, agcmem.cpu_of(32864))
                m.write_raw(2097151, 1081440)
                t_p = 579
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
        return pc

def R22(m, pc):
    """Colossus237.P20-P25.R22"""
    while True:
        if pc == 33098:  # 744: CAF PRIO26
            nxt = 33099
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(4019)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33099:  # 745: TS PHSPRDT2
            nxt = 33100
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(558), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 33101
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33100:  # 746: TC PRIOCHNG
            nxt = 33101
            try:
                m.charge(1)
                m.write16(2, 1357)
                nxt = m.jump(m.addr(2627))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33101:  # 747: CA NEG3
            nxt = 33102
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(4044)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33102:  # 748: TS MRKBUF2
            nxt = 33103
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(988), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 33104
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33103:  # 749: TC INTPRET
            nxt = 33104
            try:
                m.charge(1)
                m.write16(2, 1360)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33104:  # 750: RTB
            nxt = 33105
            try:
                m.write16(116, agcmem.cpu_of(33105))
                m.write_raw(2097151, 0)
                m.write16(116, agcmem.cpu_of(33105))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 23365
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33106:  # 752: STORE  VHFTIME
            nxt = 33107
            try:
                m.write16(116, agcmem.cpu_of(33106))
                m.write_raw(2097151, 0)
                t_p = 617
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
        return pc

def INCOR1A(m, pc):
    """Colossus237.MEASUREMENT_INCORPORATION.INCOR1A"""
    while True:
        if pc == 35531:  # 88: SETPD VLOAD
            nxt = 35532
            try:
                m.write16(116, agcmem.cpu_of(35532))
                m.write_raw(2097151, 1084107)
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
        if pc == 35534:  # 91: VSQ RTB
            nxt = 35535
            try:
                m.write16(116, agcmem.cpu_of(35534))
                m.write_raw(2097151, 1084110)
                t_j = 4773
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 35536:  # 93: PDVL VSQ
            nxt = 35537
            try:
                m.write16(116, agcmem.cpu_of(35537))
                m.write_raw(2097151, 1084112)
                t_p = 1496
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
        if pc == 35538:  # 95: RTB TAD
            nxt = 35539
            try:
                m.write16(116, agcmem.cpu_of(35539))
                m.write_raw(2097151, 1084114)
                m.write16(116, agcmem.cpu_of(35539))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 23410
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 35540:  # 97: PDVL VSQ
            nxt = 35541
            try:
                m.write16(116, agcmem.cpu_of(35541))
                m.write_raw(2097151, 1084116)
                t_p = 1502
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
        if pc == 35542:  # 99: RTB TAD
            nxt = 35543
            try:
                m.write16(116, agcmem.cpu_of(35543))
                m.write_raw(2097151, 1084118)
                m.write16(116, agcmem.cpu_of(35543))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 23410
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 35544:  # 101: TAD AXT,2
            nxt = 35545
            try:
                m.write16(116, agcmem.cpu_of(35545))
                m.write_raw(2097151, 1084120)
                t_p = 1877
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
        if pc == 35547:  # 104: STORE  TRIPA
            nxt = 35548
            try:
                m.write16(116, agcmem.cpu_of(35547))
                m.write_raw(2097151, 0)
                t_p = 686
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
        if pc == 35548:  # 105: TLOAD BOV
            nxt = 35549
            try:
                m.write16(116, agcmem.cpu_of(35549))
                m.write_raw(2097151, 1084124)
                t_p = 1877
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3359
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 35551:  # 108: STORE  TEMPVAR
            nxt = 35552
            try:
                m.write16(116, agcmem.cpu_of(35551))
                m.write_raw(2097151, 0)
                t_p = 689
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
        if pc == 35552:  # 109: BZE
            nxt = 35553
            try:
                m.write16(116, agcmem.cpu_of(35553))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), 0):
                    t_j = 35560
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 35554
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084107:  # 88: (VLOAD)
            nxt = 1084108
            try:
                m.write16(116, agcmem.cpu_of(35533))
                m.write_raw(2097151, 0)
                t_p = 1490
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
        if pc == 1084110:  # 91: (RTB)
            nxt = 1084111
            try:
                m.write16(116, agcmem.cpu_of(35535))
                m.write_raw(2097151, 0)
                m.write16(116, agcmem.cpu_of(35535))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 23410
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084112:  # 93: (VSQ)
            nxt = 1084113
            try:
                m.write16(116, agcmem.cpu_of(35537))
                m.write_raw(2097151, 0)
                t_j = 4773
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084114:  # 95: (TAD)
            nxt = 1084115
            try:
                m.write16(116, agcmem.cpu_of(35539))
                m.write_raw(2097151, 0)
                t_n = 3
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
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
        if pc == 1084116:  # 97: (VSQ)
            nxt = 1084117
            try:
                m.write16(116, agcmem.cpu_of(35541))
                m.write_raw(2097151, 0)
                t_j = 4773
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084118:  # 99: (TAD)
            nxt = 1084119
            try:
                m.write16(116, agcmem.cpu_of(35543))
                m.write_raw(2097151, 0)
                t_n = 3
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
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
        if pc == 1084120:  # 101: (AXT)
            nxt = 1084121
            try:
                m.write16(116, agcmem.cpu_of(35546))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(0))
                nxt = 35547
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084124:  # 105: (BOV)
            nxt = 1084125
            try:
                m.write16(116, agcmem.cpu_of(35550))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 35551
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    t_j = 35551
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

def INCOR1B(m, pc):
    """Colossus237.MEASUREMENT_INCORPORATION.INCOR1B"""
    while True:
        if pc == 35554:  # 111: SL2 BOV
            nxt = 35555
            try:
                m.write16(116, agcmem.cpu_of(35554))
                m.write_raw(2097151, 1084130)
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
        if pc == 35556:  # 113: STORE  TEMPVAR
            nxt = 35557
            try:
                m.write16(116, agcmem.cpu_of(35556))
                m.write_raw(2097151, 0)
                t_p = 689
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
        if pc == 35557:  # 114: INCR,2 GOTO
            nxt = 35558
            try:
                m.write16(116, agcmem.cpu_of(35558))
                m.write_raw(2097151, 1084133)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.add15(ones.corr15(m.read16(nat.add(m.read16(80), 39))), 1)))
                nxt = 1084133
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084130:  # 111: (BOV)
            nxt = 1084131
            try:
                m.write16(116, agcmem.cpu_of(35555))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 35556
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    t_j = 35560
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
        if pc == 1084133:  # 114: (GOTO)
            nxt = 1084134
            try:
                m.write16(116, agcmem.cpu_of(35559))
                m.write_raw(2097151, 0)
                t_j = 35554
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

def INCOR1C(m, pc):
    """Colossus237.MEASUREMENT_INCORPORATION.INCOR1C"""
    while True:
        if pc == 35560:  # 117: TLOAD ROUND
            nxt = 35561
            try:
                m.write16(116, agcmem.cpu_of(35561))
                m.write_raw(2097151, 1084136)
                t_p = 686
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3359
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 35562:  # 120: DMP SQRT
            nxt = 35563
            try:
                m.write16(116, agcmem.cpu_of(35563))
                m.write_raw(2097151, 1084138)
                t_p = 689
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
        if pc == 35564:  # 122: SL* TAD
            nxt = 35565
            try:
                m.write16(116, agcmem.cpu_of(35565))
                m.write_raw(2097151, 1084140)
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
        if pc == 35567:  # 125: NORM INCR,2
            nxt = 35568
            try:
                m.write16(116, agcmem.cpu_of(35568))
                m.write_raw(2097151, 1084143)
                t_p = nat.work(39, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3957
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 35570:  # 128: SXA,2 AXT,2
            nxt = 35571
            try:
                m.write16(116, agcmem.cpu_of(35571))
                m.write_raw(2097151, 1084146)
                t_p = 1165
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))
                nxt = 1084146
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 35573:  # 131: BDDV SETPD
            nxt = 35574
            try:
                m.write16(116, agcmem.cpu_of(35574))
                m.write_raw(2097151, 1084149)
                t_p = 27345
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3946
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 35576:  # 134: STORE  GAMMA
            nxt = 35577
            try:
                m.write16(116, agcmem.cpu_of(35576))
                m.write_raw(2097151, 0)
                t_p = 1837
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
        if pc == 35577:  # 135: TLOAD NORM
            nxt = 35578
            try:
                m.write16(116, agcmem.cpu_of(35578))
                m.write_raw(2097151, 1084153)
                t_p = 686
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3359
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 35580:  # 138: DLOAD PDDL
            nxt = 35581
            try:
                m.write16(116, agcmem.cpu_of(35581))
                m.write_raw(2097151, 1084156)
                t_p = 108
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
        if pc == 35583:  # 141: NORM
            nxt = 35584
            try:
                m.write16(116, agcmem.cpu_of(35584))
                m.write_raw(2097151, 0)
                t_p = nat.work(40, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3957
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 35585:  # 143: XSU,1 SR1
            nxt = 35586
            try:
                m.write16(116, agcmem.cpu_of(35586))
                m.write_raw(2097151, 1084161)
                t_p = nat.work(40, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.add15(ones.corr15(m.read16(nat.add(m.read16(80), 38))), ones.neg15(ones.corr15(m.read16(agcmem.cpu_of(t_p)))))))
                nxt = 1084161
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 35587:  # 145: DDV PUSH
            nxt = 35588
            try:
                m.write16(116, agcmem.cpu_of(35587))
                m.write_raw(2097151, 1084163)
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
                t_j = 3942
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 35588:  # 146: SSP
            nxt = 35589
            try:
                m.write16(116, agcmem.cpu_of(35590))
                m.write_raw(2097151, 0)
                t_p = nat.work(41, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(54))
                nxt = 35591
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084136:  # 117: (ROUND)
            nxt = 1084137
            try:
                m.write16(116, agcmem.cpu_of(35561))
                m.write_raw(2097151, 0)
                t_j = 4174
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084138:  # 120: (SQRT)
            nxt = 1084139
            try:
                m.write16(116, agcmem.cpu_of(35563))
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
        if pc == 1084140:  # 122: (TAD)
            nxt = 1084141
            try:
                m.write16(116, agcmem.cpu_of(35566))
                m.write_raw(2097151, 0)
                t_p = 686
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
        if pc == 1084143:  # 125: (INCR)
            nxt = 1084144
            try:
                m.write16(116, agcmem.cpu_of(35569))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.add15(ones.corr15(m.read16(nat.add(m.read16(80), 39))), 32765)))
                nxt = 35570
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084146:  # 128: (AXT)
            nxt = 1084147
            try:
                m.write16(116, agcmem.cpu_of(35572))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(162))
                nxt = 35573
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084149:  # 131: (SETPD)
            nxt = 1084150
            try:
                m.write16(116, agcmem.cpu_of(35575))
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
        if pc == 1084153:  # 135: (NORM)
            nxt = 1084154
            try:
                m.write16(116, agcmem.cpu_of(35579))
                m.write_raw(2097151, 0)
                t_p = nat.work(38, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3957
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084156:  # 138: (PDDL)
            nxt = 1084157
            try:
                m.write16(116, agcmem.cpu_of(35582))
                m.write_raw(2097151, 0)
                t_p = 1875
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
        if pc == 1084161:  # 143: (SR1)
            nxt = 1084162
            try:
                m.write16(116, agcmem.cpu_of(35586))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(12))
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
        if pc == 1084163:  # 145: (PUSH)
            nxt = 1084164
            try:
                m.write16(116, agcmem.cpu_of(35587))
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
        return pc

def FAZAB2(m, pc):
    """Colossus237.MEASUREMENT_INCORPORATION.FAZAB2"""
    while True:
        if pc == 35789:  # 380: VLOAD VAD
            nxt = 35790
            try:
                m.write16(116, agcmem.cpu_of(35790))
                m.write_raw(2097151, 1084365)
                t_p = 866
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
        if pc == 35792:  # 383: STORE  VCV
            nxt = 35793
            try:
                m.write16(116, agcmem.cpu_of(35792))
                m.write_raw(2097151, 0)
                t_p = 866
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
        if pc == 35793:  # 384: SXA,2 CALL
            nxt = 35794
            try:
                m.write16(116, agcmem.cpu_of(35794))
                m.write_raw(2097151, 1084369)
                t_p = 1128
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))
                nxt = 1084369
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084365:  # 380: (VAD)
            nxt = 1084366
            try:
                m.write16(116, agcmem.cpu_of(35791))
                m.write_raw(2097151, 0)
                t_p = 692
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3536
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084369:  # 384: (CALL)
            nxt = 1084370
            try:
                m.write16(116, agcmem.cpu_of(35795))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(35796)))
                t_j = 14052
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

def P22SUBRA(m, pc):
    """Colossus237.P20-P25.P22SUBRA"""
    while True:
        if pc == 36059:  # 289: STQ BOFF
            nxt = 36060
            try:
                m.write16(116, agcmem.cpu_of(36060))
                m.write_raw(2097151, 1084635)
                t_p = 1975
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1084635
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 36063:  # 293: SLOAD BHIZ
            nxt = 36064
            try:
                m.write16(116, agcmem.cpu_of(36064))
                m.write_raw(2097151, 1084639)
                t_p = 1508
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3368
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 36066:  # 296: DSU BMN
            nxt = 36067
            try:
                m.write16(116, agcmem.cpu_of(36067))
                m.write_raw(2097151, 1084642)
                t_p = 29605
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
        if pc == 36069:  # 299: SL1 LXC,1
            nxt = 36070
            try:
                m.write16(116, agcmem.cpu_of(36069))
                m.write_raw(2097151, 1084645)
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
        if pc == 36071:  # 301: SETPD DLOAD*
            nxt = 36072
            try:
                m.write16(116, agcmem.cpu_of(36072))
                m.write_raw(2097151, 1084647)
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
        if pc == 36074:  # 304: PDDL* PDDL*
            nxt = 36075
            try:
                m.write16(116, agcmem.cpu_of(36075))
                m.write_raw(2097151, 1084650)
                t_p = nat.work(nat.sub(30610, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 36077:  # 308: VDEF
            nxt = 36078
            try:
                m.write16(116, agcmem.cpu_of(36077))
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
        if pc == 36078:  # 309: STCALL  LAT
            nxt = 36079
            try:
                m.write16(116, agcmem.cpu_of(36078))
                m.write_raw(2097151, 1084654)
                t_p = 579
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
        if pc == 1084635:  # 289: (BOFF)
            nxt = 1084636
            try:
                m.write16(116, agcmem.cpu_of(36062))
                m.write_raw(2097151, 0)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 128), 128)
                if ones.eq(t_on, 0):
                    t_p = 1975
                    m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                    m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                    t_c = m.read16(agcmem.cpu_of(t_p))
                    t_cd = ones.corr15(t_c)
                    m.write16(4, agcmem.fbank_of_cadr(t_cd, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = m.jump(agcmem.window_of_cadr(t_cd))
                    raise _Out
                nxt = 36063
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084639:  # 293: (BHIZ)
            nxt = 1084640
            try:
                m.write16(116, agcmem.cpu_of(36065))
                m.write_raw(2097151, 0)
                if ones.is_zero16(m.read16(108)):
                    t_j = 28811
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 36066
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084642:  # 296: (BMN)
            nxt = 1084643
            try:
                m.write16(116, agcmem.cpu_of(36068))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 28795
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 36069
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084645:  # 299: (LXC)
            nxt = 1084646
            try:
                m.write16(116, agcmem.cpu_of(36070))
                m.write_raw(2097151, 0)
                t_p = 108
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(ones.corr15(m.read16(agcmem.cpu_of(t_p))))))
                nxt = 36071
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084647:  # 301: (DLOAD)
            nxt = 1084648
            try:
                m.write16(116, agcmem.cpu_of(36073))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(30660, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 1084650:  # 304: (PDDL)
            nxt = 1084651
            try:
                m.write16(116, agcmem.cpu_of(36076))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(30560, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 1084654:  # 309: (CALL)
            nxt = 1084655
            try:
                m.write16(116, agcmem.cpu_of(36079))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(36080)))
                t_p = 1975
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

def USEPIOS_40_pbody(m, pc):
    """Colossus237.INTEGRATION_INITIALIZATION.USEPIOS@pbody"""
    while True:
        if pc == 1064454:  # 440: (SXA)
            nxt = 1064455
            try:
                m.write16(116, agcmem.cpu_of(15880))
                m.write_raw(2097151, 0)
                t_p = 1128
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))
                nxt = 15881
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def S30_2e_1_40_elev(m, pc):
    """Colossus237.P30,P37.S30·1@elev"""
    while True:
        if pc == 1078855:  # 246: (SXA)
            nxt = 1078856
            try:
                m.write16(116, agcmem.cpu_of(30281))
                m.write_raw(2097151, 0)
                t_p = 2022
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))
                nxt = 30282
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1078869:  # 261: (SXA)
            nxt = 1078870
            try:
                m.write16(116, agcmem.cpu_of(30294))
                m.write_raw(2097151, 0)
                t_p = 2021
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))
                nxt = 30295
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ELAPTIME_40_xr1hold(m, pc):
    """Colossus237.LUNAR_LANDMARK_SELECTION_FOR_CM.ELAPTIME@xr1hold"""
    while True:
        if pc == 1079052:  # 156: (SXA)
            nxt = 1079053
            try:
                m.write16(116, agcmem.cpu_of(30478))
                m.write_raw(2097151, 0)
                t_p = 1232
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))
                nxt = 30479
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc
