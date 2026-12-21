"""M/D2（IR から書き出した。言語だけを変えた写し）。"""

from agcir_runtime import agcmem, nat, ones
from agcir_runtime.machine import Hole
from . import _generic


class _Out(Exception):
    pass


def E_2f_BKCALL(m, pc):
    """Colossus237.SYSTEM_TEST_STANDARD_LEAD_INS.E/BKCALL"""
    while True:
        if pc == 8559:  # 47: DXCH BUF2
            nxt = 8560
            try:
                m.charge(3)
                t_h = m.read16(m.addr(91))
                t_l = m.read16(nat.add(m.addr(91), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(91), t_a)
                m.write16(nat.add(m.addr(91), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8560:  # 48: DXCH EBUF2
            nxt = 8561
            try:
                m.charge(3)
                t_h = m.read16(m.addr(244))
                t_l = m.read16(nat.add(m.addr(244), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(244), t_a)
                m.write16(nat.add(m.addr(244), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8561:  # 49: INCR EBUF2
            nxt = 8562
            try:
                m.charge(2)
                m.write16(m.addr(244), ones.add16(m.read16(m.addr(244)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8562:  # 50: CA BBANK
            nxt = 8563
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(6)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8563:  # 51: MASK LOW10
            nxt = 8564
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2535))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8564:  # 52: ADS EBUF2 +1
            nxt = 8565
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(245)))
                m.write16(0, t_s)
                m.write16(m.addr(245), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8565:  # 53: NDX EBUF2
            nxt = 8566
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(244))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 8566:  # 54: CA 0 -1
            nxt = 8567
            try:
                t_r = m.reword(12287, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 8566)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(-1)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8567:  # 55: TC SWCALL
            nxt = 8568
            try:
                m.charge(1)
                m.write16(2, 1400)
                nxt = m.jump(m.addr(2417))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8568:  # 57: TC +4
            nxt = 8569
            try:
                m.charge(1)
                m.write16(2, 1401)
                nxt = m.jump(m.addr(1404))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8569:  # 58: TC +2
            nxt = 8570
            try:
                m.charge(1)
                m.write16(2, 1402)
                nxt = m.jump(m.addr(1403))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8570:  # 59: INCR EBUF2
            nxt = 8571
            try:
                m.charge(2)
                m.write16(m.addr(244), ones.add16(m.read16(m.addr(244)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8571:  # 60: INCR EBUF2
            nxt = 8572
            try:
                m.charge(2)
                m.write16(m.addr(244), ones.add16(m.read16(m.addr(244)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def E_2f_SWITCH(m, pc):
    """Colossus237.SYSTEM_TEST_STANDARD_LEAD_INS.E/SWITCH"""
    while True:
        if pc == 8572:  # 61: DXCH EBUF2
            nxt = 8573
            try:
                m.charge(3)
                t_h = m.read16(m.addr(244))
                t_l = m.read16(nat.add(m.addr(244), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(244), t_a)
                m.write16(nat.add(m.addr(244), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8573:  # 62: DTCB
            nxt = 8574
            try:
                m.charge(3)
                t_a = m.read16(0)
                t_l = m.read16(1)
                t_b = m.read16(6)
                m.write16(6, t_l)
                m.write16(0, 1406)
                m.write16(1, t_b)
                nxt = m.jump(ones.and16(t_a, 4095))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def E_2f_CALL(m, pc):
    """Colossus237.SYSTEM_TEST_STANDARD_LEAD_INS.E/CALL"""
    while True:
        if pc == 8574:  # 73: LXCH LOC
            nxt = 8575
            try:
                m.charge(2)
                t_k = m.read16(m.addr(116))
                t_r = m.read16(1)
                m.write16(m.addr(116), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8575:  # 74: INDEX L
            nxt = 8576
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(1))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 8576:  # 75: CA L
            nxt = 8577
            try:
                t_r = m.reword(12289, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 8576)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8577:  # 76: INCR L
            nxt = 8578
            try:
                m.charge(2)
                m.write16(m.addr(1), ones.add16(m.read16(m.addr(1)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8578:  # 77: INCR L
            nxt = 8579
            try:
                m.charge(2)
                m.write16(m.addr(1), ones.add16(m.read16(m.addr(1)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8579:  # 78: DXCH EBUF2
            nxt = 8580
            try:
                m.charge(3)
                t_h = m.read16(m.addr(244))
                t_l = m.read16(nat.add(m.addr(244), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(244), t_a)
                m.write16(nat.add(m.addr(244), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8580:  # 79: TC INTPRET
            nxt = 8581
            try:
                m.charge(1)
                m.write16(2, 1413)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8581:  # 80: CALL
            nxt = 8582
            try:
                m.write16(116, agcmem.cpu_of(8582))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(8583)))
                t_p = 244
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
        if pc == 8583:  # 82: EXIT
            nxt = 8584
            try:
                m.write16(116, agcmem.cpu_of(8583))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 8584
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8584:  # 83: LXCH EBUF2 +1
            nxt = 8585
            try:
                m.charge(2)
                t_k = m.read16(m.addr(245))
                t_r = m.read16(1)
                m.write16(m.addr(245), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8585:  # 84: TCF INTPRET +2
            nxt = 8586
            try:
                m.charge(1)
                nxt = m.jump(m.addr(3080))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def E_2f_JOBWAK(m, pc):
    """Colossus237.SYSTEM_TEST_STANDARD_LEAD_INS.E/JOBWAK"""
    while True:
        if pc == 8586:  # 110: TC JOBWAKE
            nxt = 8587
            try:
                m.charge(1)
                m.write16(2, 1419)
                nxt = m.jump(m.addr(2620))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8587:  # 111: CS BIT11
            nxt = 8588
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2496))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8588:  # 112: NDX LOCCTR
            nxt = 8589
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(52))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 8589:  # 113: ADS LOC
            nxt = 8590
            try:
                t_r = m.reword(11380, 0, 'ads')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 8589)
                    raise _Out
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(116)))
                m.write16(0, t_s)
                m.write16(m.addr(116), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8590:  # 114: TC RUPTREG3
            nxt = 8591
            try:
                m.charge(1)
                m.write16(2, 1423)
                nxt = m.jump(m.addr(58))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def IRIGCOMP(m, pc):
    """Colossus237.IMU_COMPENSATION_PACKAGE.IRIGCOMP"""
    while True:
        if pc == 10969:  # 78: TS GCOMPSW
            nxt = 10970
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(831), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10971
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10970:  # 79: TS BUF
            nxt = 10971
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(88), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10972
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def IRIGX(m, pc):
    """Colossus237.IMU_COMPENSATION_PACKAGE.IRIGX"""
    while True:
        if pc == 10971:  # 81: EXTEND
            nxt = 10972
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10972:  # 82: DCS DELVX
            nxt = 10973
            try:
                m.charge(3)
                t_h = ones.neg16(m.read16(m.addr(626)))
                t_l = ones.neg16(m.read16(nat.add(m.addr(626), 1)))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10973:  # 83: DXCH MPAC
            nxt = 10974
            try:
                m.charge(3)
                t_h = m.read16(m.addr(108))
                t_l = m.read16(nat.add(m.addr(108), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(108), t_a)
                m.write16(nat.add(m.addr(108), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10974:  # 84: CA ADIAX
            nxt = 10975
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(819)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10975:  # 85: TC GCOMPSUB
            nxt = 10976
            try:
                m.charge(1)
                m.write16(2, 1760)
                nxt = m.jump(m.addr(1802))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10976:  # 87: EXTEND
            nxt = 10977
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10977:  # 88: DCS DELVY
            nxt = 10978
            try:
                m.charge(3)
                t_h = ones.neg16(m.read16(m.addr(628)))
                t_l = ones.neg16(m.read16(nat.add(m.addr(628), 1)))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10978:  # 89: DXCH MPAC
            nxt = 10979
            try:
                m.charge(3)
                t_h = m.read16(m.addr(108))
                t_l = m.read16(nat.add(m.addr(108), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(108), t_a)
                m.write16(nat.add(m.addr(108), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10979:  # 90: CS ADSRAX
            nxt = 10980
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(822))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10980:  # 91: TC GCOMPSUB
            nxt = 10981
            try:
                m.charge(1)
                m.write16(2, 1765)
                nxt = m.jump(m.addr(1802))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10981:  # 99: CS NBDX
            nxt = 10982
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(816))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10982:  # 100: TC DRIFTSUB
            nxt = 10983
            try:
                m.charge(1)
                m.write16(2, 1767)
                nxt = m.jump(m.addr(1825))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def IRIGY(m, pc):
    """Colossus237.IMU_COMPENSATION_PACKAGE.IRIGY"""
    while True:
        if pc == 10983:  # 102: EXTEND
            nxt = 10984
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10984:  # 103: DCS DELVY
            nxt = 10985
            try:
                m.charge(3)
                t_h = ones.neg16(m.read16(m.addr(628)))
                t_l = ones.neg16(m.read16(nat.add(m.addr(628), 1)))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10985:  # 104: DXCH MPAC
            nxt = 10986
            try:
                m.charge(3)
                t_h = m.read16(m.addr(108))
                t_l = m.read16(nat.add(m.addr(108), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(108), t_a)
                m.write16(nat.add(m.addr(108), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10986:  # 105: CA ADIAY
            nxt = 10987
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(820)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10987:  # 106: TC GCOMPSUB
            nxt = 10988
            try:
                m.charge(1)
                m.write16(2, 1772)
                nxt = m.jump(m.addr(1802))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10988:  # 108: EXTEND
            nxt = 10989
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10989:  # 109: DCS DELVZ
            nxt = 10990
            try:
                m.charge(3)
                t_h = ones.neg16(m.read16(m.addr(630)))
                t_l = ones.neg16(m.read16(nat.add(m.addr(630), 1)))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10990:  # 110: DXCH MPAC
            nxt = 10991
            try:
                m.charge(3)
                t_h = m.read16(m.addr(108))
                t_l = m.read16(nat.add(m.addr(108), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(108), t_a)
                m.write16(nat.add(m.addr(108), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10991:  # 111: CS ADSRAY
            nxt = 10992
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(823))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10992:  # 112: TC GCOMPSUB
            nxt = 10993
            try:
                m.charge(1)
                m.write16(2, 1777)
                nxt = m.jump(m.addr(1802))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10993:  # 120: CS NBDY
            nxt = 10994
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(817))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10994:  # 121: TC DRIFTSUB
            nxt = 10995
            try:
                m.charge(1)
                m.write16(2, 1779)
                nxt = m.jump(m.addr(1825))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def IRIGZ(m, pc):
    """Colossus237.IMU_COMPENSATION_PACKAGE.IRIGZ"""
    while True:
        if pc == 10995:  # 123: EXTEND
            nxt = 10996
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10996:  # 124: DCS DELVY
            nxt = 10997
            try:
                m.charge(3)
                t_h = ones.neg16(m.read16(m.addr(628)))
                t_l = ones.neg16(m.read16(nat.add(m.addr(628), 1)))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10997:  # 125: DXCH MPAC
            nxt = 10998
            try:
                m.charge(3)
                t_h = m.read16(m.addr(108))
                t_l = m.read16(nat.add(m.addr(108), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(108), t_a)
                m.write16(nat.add(m.addr(108), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10998:  # 126: CA ADSRAZ
            nxt = 10999
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(824)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10999:  # 128: TC GCOMPSUB
            nxt = 11000
            try:
                m.charge(1)
                m.write16(2, 1784)
                nxt = m.jump(m.addr(1802))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11000:  # 130: EXTEND
            nxt = 11001
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11001:  # 131: DCS DELVZ
            nxt = 11002
            try:
                m.charge(3)
                t_h = ones.neg16(m.read16(m.addr(630)))
                t_l = ones.neg16(m.read16(nat.add(m.addr(630), 1)))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11002:  # 132: DXCH MPAC
            nxt = 11003
            try:
                m.charge(3)
                t_h = m.read16(m.addr(108))
                t_l = m.read16(nat.add(m.addr(108), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(108), t_a)
                m.write16(nat.add(m.addr(108), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11003:  # 133: CA ADIAZ
            nxt = 11004
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(821)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11004:  # 134: TC GCOMPSUB
            nxt = 11005
            try:
                m.charge(1)
                m.write16(2, 1789)
                nxt = m.jump(m.addr(1802))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11005:  # 142: CA NBDZ
            nxt = 11006
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(818)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11006:  # 143: TC DRIFTSUB
            nxt = 11007
            try:
                m.charge(1)
                m.write16(2, 1791)
                nxt = m.jump(m.addr(1825))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11007:  # 146: CCS GCOMPSW
            nxt = 11008
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(831)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 11011
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 11010
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 11009
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11008:  # 147: TCF +2
            nxt = 11009
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1794))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11009:  # 148: TCF IRIG1
            nxt = 11010
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1799))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11010:  # 150: CA PRIO17
            nxt = 11011
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2548)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11011:  # 151: TC NOVAC
            nxt = 11012
            try:
                m.charge(1)
                m.write16(2, 1796)
                nxt = m.jump(m.addr(2583))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11014:  # 155: RELINT
            nxt = 11015
            try:
                m.charge(1)
                m.effect('interrupts', 1)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def GCOMPSUB(m, pc):
    """Colossus237.IMU_COMPENSATION_PACKAGE.GCOMPSUB"""
    while True:
        if pc == 11018:  # 160: XCH MPAC
            nxt = 11019
            try:
                m.charge(2)
                t_k = m.read16(m.addr(108))
                t_r = m.read16(0)
                m.write16(m.addr(108), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11019:  # 161: EXTEND
            nxt = 11020
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11020:  # 162: MP MPAC
            nxt = 11021
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(108)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11021:  # 163: DXCH VBUF
            nxt = 11022
            try:
                m.charge(3)
                t_h = m.read16(m.addr(82))
                t_l = m.read16(nat.add(m.addr(82), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(82), t_a)
                m.write16(nat.add(m.addr(82), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11022:  # 165: CA MPAC +1
            nxt = 11023
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(109)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11023:  # 166: EXTEND
            nxt = 11024
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11024:  # 167: MP MPAC
            nxt = 11025
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(108)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11025:  # 168: TS L
            nxt = 11026
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 11027
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11026:  # 169: CAF ZERO
            nxt = 11027
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11027:  # 170: DAS VBUF
            nxt = 11028
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(82), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(82)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(82), 1), t_lo)
                m.write16(m.addr(82), t_hi)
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
        if pc == 11028:  # 172: CA VBUF
            nxt = 11029
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(82)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11029:  # 173: EXTEND
            nxt = 11030
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11030:  # 174: MP BIT12
            nxt = 11031
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2495)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11031:  # 175: INDEX BUF
            nxt = 11032
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(88))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11032:  # 176: DAS GCOMP
            nxt = 11033
            try:
                t_r = m.reword(9018, 0, 'das')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11032)
                    raise _Out
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(825), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(825)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(825), 1), t_lo)
                m.write16(m.addr(825), t_hi)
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
        if pc == 11033:  # 178: CA VBUF +1
            nxt = 11034
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(83)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11034:  # 179: EXTEND
            nxt = 11035
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11035:  # 180: MP BIT12
            nxt = 11036
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2495)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11036:  # 181: TS L
            nxt = 11037
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 11038
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11037:  # 182: CAF ZERO
            nxt = 11038
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11038:  # 183: INDEX BUF
            nxt = 11039
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(88))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11039:  # 184: DAS GCOMP
            nxt = 11040
            try:
                t_r = m.reword(9018, 0, 'das')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11039)
                    raise _Out
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(825), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(825)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(825), 1), t_lo)
                m.write16(m.addr(825), t_hi)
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
        if pc == 11040:  # 186: TC Q
            nxt = 11041
            try:
                m.charge(1)
                t_e = m.addr(2)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1825)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DRIFTSUB(m, pc):
    """Colossus237.IMU_COMPENSATION_PACKAGE.DRIFTSUB"""
    while True:
        if pc == 11041:  # 189: EXTEND
            nxt = 11042
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11042:  # 190: QXCH BUF +1
            nxt = 11043
            try:
                m.charge(2)
                t_k = m.read16(m.addr(89))
                t_r = m.read16(2)
                m.write16(m.addr(89), t_r)
                m.write16(2, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11043:  # 192: EXTEND
            nxt = 11044
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11044:  # 193: MP 1/PIPADT
            nxt = 11045
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(572)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11045:  # 194: LXCH MPAC +1
            nxt = 11046
            try:
                m.charge(2)
                t_k = m.read16(m.addr(109))
                t_r = m.read16(1)
                m.write16(m.addr(109), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11046:  # 195: EXTEND
            nxt = 11047
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11047:  # 196: MP BIT4
            nxt = 11048
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2503)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11048:  # 197: INDEX BUF
            nxt = 11049
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(88))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11049:  # 198: DAS GCOMP
            nxt = 11050
            try:
                t_r = m.reword(9018, 0, 'das')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11049)
                    raise _Out
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(825), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(825)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(825), 1), t_lo)
                m.write16(m.addr(825), t_hi)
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
        if pc == 11050:  # 200: CA MPAC +1
            nxt = 11051
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(109)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11051:  # 201: EXTEND
            nxt = 11052
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11052:  # 202: MP BIT4
            nxt = 11053
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2503)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11053:  # 203: TS L
            nxt = 11054
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 11055
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11054:  # 204: CAF ZERO
            nxt = 11055
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11055:  # 205: INDEX BUF
            nxt = 11056
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(88))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11056:  # 206: DAS GCOMP
            nxt = 11057
            try:
                t_r = m.reword(9018, 0, 'das')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11056)
                    raise _Out
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(825), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(825)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(825), 1), t_lo)
                m.write16(m.addr(825), t_hi)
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
        return pc

def DRFTSUB2(m, pc):
    """Colossus237.IMU_COMPENSATION_PACKAGE.DRFTSUB2"""
    while True:
        if pc == 11057:  # 208: CAF TWO
            nxt = 11058
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2505)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11058:  # 209: AD BUF
            nxt = 11059
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(88))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11059:  # 210: XCH BUF
            nxt = 11060
            try:
                m.charge(2)
                t_k = m.read16(m.addr(88))
                t_r = m.read16(0)
                m.write16(m.addr(88), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11060:  # 211: INDEX A
            nxt = 11061
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11061:  # 212: CCS GCOMP
            nxt = 11062
            try:
                t_r = m.reword(4921, 0, 'ccs')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11061)
                    raise _Out
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(825)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 11065
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 11064
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 11063
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11062:  # 213: TCF +2
            nxt = 11063
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1848))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11063:  # 214: TC BUF +1
            nxt = 11064
            try:
                m.charge(1)
                m.write16(2, 1848)
                nxt = m.jump(m.addr(89))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11064:  # 216: MASK NEGONE
            nxt = 11065
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(4046))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11065:  # 217: CCS A
            nxt = 11066
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 11069
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 11068
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 11067
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11066:  # 218: TS GCOMPSW
            nxt = 11067
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(831), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 11068
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11067:  # 219: TC BUF +1
            nxt = 11068
            try:
                m.charge(1)
                m.write16(2, 1852)
                nxt = m.jump(m.addr(89))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def f_1_2f_GYRO(m, pc):
    """Colossus237.IMU_COMPENSATION_PACKAGE.1/GYRO"""
    while True:
        if pc == 11068:  # 222: CAF FOUR
            nxt = 11069
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2504)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11069:  # 223: TS BUF
            nxt = 11070
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(88), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 11071
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11070:  # 225: INDEX BUF
            nxt = 11071
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(88))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11071:  # 226: CA GCOMP +1
            nxt = 11072
            try:
                t_r = m.reword(13114, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11071)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(826)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11072:  # 227: EXTEND
            nxt = 11073
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11073:  # 228: MP BIT8
            nxt = 11074
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2499)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11074:  # 229: INDEX BUF
            nxt = 11075
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(88))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11075:  # 230: TS GCOMP +1
            nxt = 11076
            try:
                t_r = m.reword(23354, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11075)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(826), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 11077
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11076:  # 232: CAF ZERO
            nxt = 11077
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11077:  # 233: INDEX BUF
            nxt = 11078
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(88))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11078:  # 234: XCH GCOMP
            nxt = 11079
            try:
                t_r = m.reword(24377, 0, 'xch')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11078)
                    raise _Out
                m.charge(2)
                t_k = m.read16(m.addr(825))
                t_r = m.read16(0)
                m.write16(m.addr(825), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11079:  # 235: EXTEND
            nxt = 11080
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11080:  # 236: MP BIT8
            nxt = 11081
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2499)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11081:  # 237: INDEX BUF
            nxt = 11082
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(88))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11082:  # 238: DAS GCOMP
            nxt = 11083
            try:
                t_r = m.reword(9018, 0, 'das')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11082)
                    raise _Out
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(825), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(825)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(825), 1), t_lo)
                m.write16(m.addr(825), t_hi)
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
        if pc == 11083:  # 240: CCS BUF
            nxt = 11084
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(88)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 11087
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 11086
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 11085
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11084:  # 241: AD NEG1
            nxt = 11085
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(4046))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11085:  # 242: TCF 1/GYRO +1
            nxt = 11086
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1853))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11087:  # 245: CAF LGCOMP
            nxt = 11088
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1870)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11088:  # 246: TC BANKCALL
            nxt = 11089
            try:
                m.charge(1)
                m.write16(2, 1873)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11090:  # 248: TC BANKCALL
            nxt = 11091
            try:
                m.charge(1)
                m.write16(2, 1875)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11092:  # 250: TCF ENDOFJOB
            nxt = 11093
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2634))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def GCOMP1(m, pc):
    """Colossus237.IMU_COMPENSATION_PACKAGE.GCOMP1"""
    while True:
        if pc == 11093:  # 252: CAF FOUR
            nxt = 11094
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2504)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11094:  # 253: TS BUF
            nxt = 11095
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(88), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 11096
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11095:  # 255: INDEX BUF
            nxt = 11096
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(88))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11096:  # 256: CA GCOMP +1
            nxt = 11097
            try:
                t_r = m.reword(13114, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11096)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(826)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11097:  # 257: EXTEND
            nxt = 11098
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11098:  # 258: MP BIT8
            nxt = 11099
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2499)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11099:  # 259: INDEX BUF
            nxt = 11100
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(88))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11100:  # 260: LXCH GCOMP +1
            nxt = 11101
            try:
                t_r = m.reword(10042, 0, 'lxch')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11100)
                    raise _Out
                m.charge(2)
                t_k = m.read16(m.addr(826))
                t_r = m.read16(1)
                m.write16(m.addr(826), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11101:  # 262: CCS BUF
            nxt = 11102
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(88)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 11105
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 11104
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 11103
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11102:  # 263: AD NEG1
            nxt = 11103
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(4046))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11103:  # 264: TCF GCOMP1 +1
            nxt = 11104
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1878))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11105:  # 266: TCF ENDOFJOB
            nxt = 11106
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2634))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NBDONLY(m, pc):
    """Colossus237.IMU_COMPENSATION_PACKAGE.NBDONLY"""
    while True:
        if pc == 11106:  # 269: CCS GCOMPSW
            nxt = 11107
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(831)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 11110
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 11109
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 11108
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11107:  # 270: TCF +3
            nxt = 11108
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1894))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11108:  # 271: TCF +2
            nxt = 11109
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1894))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11109:  # 272: TCF ENDOFJOB
            nxt = 11110
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2634))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11110:  # 274: INHINT
            nxt = 11111
            try:
                m.charge(1)
                m.effect('interrupts', 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11111:  # 275: CCS FLAGWRD2
            nxt = 11112
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(62)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 11115
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 11114
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 11113
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11112:  # 276: TCF ENDOFJOB
            nxt = 11113
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2634))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11113:  # 277: TCF ENDOFJOB
            nxt = 11114
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2634))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11114:  # 278: TCF +1
            nxt = 11115
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1899))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11115:  # 280: CA TIME1
            nxt = 11116
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(21)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11116:  # 281: XCH 1/PIPADT
            nxt = 11117
            try:
                m.charge(2)
                t_k = m.read16(m.addr(572))
                t_r = m.read16(0)
                m.write16(m.addr(572), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11117:  # 282: RELINT
            nxt = 11118
            try:
                m.charge(1)
                m.effect('interrupts', 1)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11118:  # 283: COM
            nxt = 11119
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11119:  # 284: AD 1/PIPADT
            nxt = 11120
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(572))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NBD2(m, pc):
    """Colossus237.IMU_COMPENSATION_PACKAGE.NBD2"""
    while True:
        if pc == 11120:  # 285: CCS A
            nxt = 11121
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 11124
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 11123
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 11122
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11121:  # 286: AD ONE
            nxt = 11122
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11122:  # 287: TCF NBD3
            nxt = 11123
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1911))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11123:  # 288: TCF +2
            nxt = 11124
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1909))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11124:  # 289: TCF ENDOFJOB
            nxt = 11125
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2634))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11125:  # 291: COM
            nxt = 11126
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11126:  # 292: AD POSMAX
            nxt = 11127
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2490))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NBD3(m, pc):
    """Colossus237.IMU_COMPENSATION_PACKAGE.NBD3"""
    while True:
        if pc == 11127:  # 294: EXTEND
            nxt = 11128
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11128:  # 295: MP BIT10
            nxt = 11129
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2497)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11129:  # 296: DXCH VBUF
            nxt = 11130
            try:
                m.charge(3)
                t_h = m.read16(m.addr(82))
                t_l = m.read16(nat.add(m.addr(82), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(82), t_a)
                m.write16(nat.add(m.addr(82), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11130:  # 297: EXTEND
            nxt = 11131
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11131:  # 298: DCA VBUF
            nxt = 11132
            try:
                m.charge(3)
                t_h = m.read16(m.addr(82))
                t_l = m.read16(nat.add(m.addr(82), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11132:  # 299: DXCH MPAC
            nxt = 11133
            try:
                m.charge(3)
                t_h = m.read16(m.addr(108))
                t_l = m.read16(nat.add(m.addr(108), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(108), t_a)
                m.write16(nat.add(m.addr(108), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11133:  # 301: CAF ZERO
            nxt = 11134
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11134:  # 302: TS GCOMPSW
            nxt = 11135
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(831), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 11136
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11135:  # 303: TS BUF
            nxt = 11136
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(88), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 11137
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11136:  # 305: CS NBDX
            nxt = 11137
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(816))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11137:  # 306: TC FBIASSUB
            nxt = 11138
            try:
                m.charge(1)
                m.write16(2, 1922)
                nxt = m.jump(m.addr(1935))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11138:  # 308: EXTEND
            nxt = 11139
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11139:  # 309: DCS VBUF
            nxt = 11140
            try:
                m.charge(3)
                t_h = ones.neg16(m.read16(m.addr(82)))
                t_l = ones.neg16(m.read16(nat.add(m.addr(82), 1)))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11140:  # 310: DXCH MPAC
            nxt = 11141
            try:
                m.charge(3)
                t_h = m.read16(m.addr(108))
                t_l = m.read16(nat.add(m.addr(108), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(108), t_a)
                m.write16(nat.add(m.addr(108), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11141:  # 311: CA NBDY
            nxt = 11142
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(817)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11142:  # 312: TC FBIASSUB
            nxt = 11143
            try:
                m.charge(1)
                m.write16(2, 1927)
                nxt = m.jump(m.addr(1935))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11143:  # 314: EXTEND
            nxt = 11144
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11144:  # 315: DCS VBUF
            nxt = 11145
            try:
                m.charge(3)
                t_h = ones.neg16(m.read16(m.addr(82)))
                t_l = ones.neg16(m.read16(nat.add(m.addr(82), 1)))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11145:  # 316: DXCH MPAC
            nxt = 11146
            try:
                m.charge(3)
                t_h = m.read16(m.addr(108))
                t_l = m.read16(nat.add(m.addr(108), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(108), t_a)
                m.write16(nat.add(m.addr(108), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11146:  # 317: CS NBDZ
            nxt = 11147
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(818))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11147:  # 318: TC FBIASSUB
            nxt = 11148
            try:
                m.charge(1)
                m.write16(2, 1932)
                nxt = m.jump(m.addr(1935))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11148:  # 320: CCS GCOMPSW
            nxt = 11149
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(831)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 11152
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 11151
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 11150
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11149:  # 321: TCF 1/GYRO
            nxt = 11150
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1852))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11150:  # 322: TCF ENDOFJOB
            nxt = 11151
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2634))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def FBIASSUB(m, pc):
    """Colossus237.IMU_COMPENSATION_PACKAGE.FBIASSUB"""
    while True:
        if pc == 11151:  # 325: XCH Q
            nxt = 11152
            try:
                m.charge(2)
                t_k = m.read16(m.addr(2))
                t_r = m.read16(0)
                m.write16(m.addr(2), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11152:  # 326: TS BUF +1
            nxt = 11153
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(89), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 11154
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11153:  # 328: CA Q
            nxt = 11154
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11154:  # 329: EXTEND
            nxt = 11155
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11155:  # 330: MP MPAC
            nxt = 11156
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(108)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11156:  # 331: INDEX BUF
            nxt = 11157
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(88))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11157:  # 332: DAS GCOMP
            nxt = 11158
            try:
                t_r = m.reword(9018, 0, 'das')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11157)
                    raise _Out
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(825), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(825)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(825), 1), t_lo)
                m.write16(m.addr(825), t_hi)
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
        if pc == 11158:  # 334: CA Q
            nxt = 11159
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11159:  # 335: EXTEND
            nxt = 11160
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11160:  # 336: MP MPAC +1
            nxt = 11161
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(109)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11161:  # 337: TS L
            nxt = 11162
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 11163
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11162:  # 338: CAF ZERO
            nxt = 11163
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11163:  # 339: INDEX BUF
            nxt = 11164
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(88))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11164:  # 340: DAS GCOMP
            nxt = 11165
            try:
                t_r = m.reword(9018, 0, 'das')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11164)
                    raise _Out
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(825), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(825)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(825), 1), t_lo)
                m.write16(m.addr(825), t_hi)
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
        if pc == 11165:  # 342: TCF DRFTSUB2
            nxt = 11166
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1841))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def LASTBIAS(m, pc):
    """Colossus237.IMU_COMPENSATION_PACKAGE.LASTBIAS"""
    while True:
        if pc == 11166:  # 344: TC BANKCALL
            nxt = 11167
            try:
                m.charge(1)
                m.write16(2, 1951)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11168:  # 347: CCS GCOMPSW
            nxt = 11169
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(831)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 11172
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 11171
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 11170
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11169:  # 348: TCF +3
            nxt = 11170
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1956))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11170:  # 349: TCF +2
            nxt = 11171
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1956))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11171:  # 350: TCF ENDOFJOB
            nxt = 11172
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2634))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11172:  # 352: CAF PRIO31
            nxt = 11173
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(4021)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11173:  # 353: XCH 1/PIPADT
            nxt = 11174
            try:
                m.charge(2)
                t_k = m.read16(m.addr(572))
                t_r = m.read16(0)
                m.write16(m.addr(572), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11174:  # 354: COM
            nxt = 11175
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11175:  # 355: AD PIPTIME1 +1
            nxt = 11176
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(678))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11176:  # 356: TCF NBD2
            nxt = 11177
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1904))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def COARS1(m, pc):
    """Colossus237.IMU_MODE_SWITCHING_ROUTINES.COARS1"""
    while True:
        if pc == 11663:  # 142: TS CDUIND
            nxt = 11664
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(828), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 11665
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11664:  # 144: INDEX CDUIND
            nxt = 11665
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(828))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11665:  # 145: CA THETAD
            nxt = 11666
            try:
                t_r = m.reword(12909, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11665)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(621)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11666:  # 146: EXTEND
            nxt = 11667
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11667:  # 147: INDEX CDUIND
            nxt = 11668
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(828))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11668:  # 148: MSU CDUX
            nxt = 11669
            try:
                t_r = m.reword(8218, 1, 'msu')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11668)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.ext16(ones.msu15(ones.corr15(m.read16(0)), ones.corr15(m.read16(m.addr(26))))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11669:  # 149: EXTEND
            nxt = 11670
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11670:  # 150: MP BIT13
            nxt = 11671
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2494)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11671:  # 151: XCH L
            nxt = 11672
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
        if pc == 11672:  # 152: DOUBLE
            nxt = 11673
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11673:  # 153: TS ITEMP1
            nxt = 11674
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(49), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 11675
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11674:  # 154: TCF +2
            nxt = 11675
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1436))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11675:  # 155: ADS L
            nxt = 11676
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(1)))
                m.write16(0, t_s)
                m.write16(m.addr(1), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11676:  # 157: INDEX CDUIND
            nxt = 11677
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(828))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 11677:  # 158: LXCH COMMAND
            nxt = 11678
            try:
                t_r = m.reword(10041, 0, 'lxch')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 11677)
                    raise _Out
                m.charge(2)
                t_k = m.read16(m.addr(825))
                t_r = m.read16(1)
                m.write16(m.addr(825), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11678:  # 159: CCS CDUIND
            nxt = 11679
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(828)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 11682
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 11681
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 11680
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11679:  # 160: TC COARS1
            nxt = 11680
            try:
                m.charge(1)
                m.write16(2, 1440)
                nxt = m.jump(m.addr(1423))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11680:  # 162: CAF TWO
            nxt = 11681
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2505)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 11681:  # 163: TC VARDELAY
            nxt = 11682
            try:
                m.charge(1)
                m.write16(2, 1442)
                nxt = m.jump(m.addr(2673))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def GOPERF4R(m, pc):
    """Colossus237.DISPLAY_INTERFACE_ROUTINES.GOPERF4R"""
    while True:
        if pc == 12833:  # 989: TC PURRS4
            nxt = 12834
            try:
                m.charge(1)
                m.write16(2, 1570)
                nxt = m.jump(m.addr(1571))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 12834:  # 991: TCF GODSPRS
            nxt = 12835
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1525))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def S52_2e_2(m, pc):
    """Colossus237.P51-P53.S52·2"""
    while True:
        if pc == 13486:  # 1617: STQ
            nxt = 13487
            try:
                m.write16(116, agcmem.cpu_of(13487))
                m.write_raw(2097151, 0)
                t_p = 192
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 13488
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 13488:  # 1619: CALL
            nxt = 13489
            try:
                m.write16(116, agcmem.cpu_of(13489))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(13490)))
                t_j = 24346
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
        if pc == 13490:  # 1621: CALL
            nxt = 13491
            try:
                m.write16(116, agcmem.cpu_of(13491))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(13492)))
                t_j = 18807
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
        if pc == 13492:  # 1623: AXT,1 SSP
            nxt = 13493
            try:
                m.write16(116, agcmem.cpu_of(13493))
                m.write_raw(2097151, 1062068)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(18))
                nxt = 1062068
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1062068:  # 1623: (SSP)
            nxt = 1062069
            try:
                m.write16(116, agcmem.cpu_of(13495))
                m.write_raw(2097151, 0)
                t_p = nat.work(40, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(6))
                nxt = 13496
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def S52_2e_2A(m, pc):
    """Colossus237.P51-P53.S52·2A"""
    while True:
        if pc == 13496:  # 1627: VLOAD* VXM
            nxt = 13497
            try:
                m.write16(116, agcmem.cpu_of(13497))
                m.write_raw(2097151, 1062072)
                t_p = 1483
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
        if pc == 13499:  # 1630: UNIT
            nxt = 13500
            try:
                m.write16(116, agcmem.cpu_of(13499))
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
        if pc == 13500:  # 1631: STORE  XNB +18D,1
            nxt = 13501
            try:
                m.write16(116, agcmem.cpu_of(13500))
                m.write_raw(2097151, 0)
                t_p = 1483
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
        if pc == 13501:  # 1632: TIX,1
            nxt = 13502
            try:
                m.write16(116, agcmem.cpu_of(13502))
                m.write_raw(2097151, 0)
                t_d = nat.sub(nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))), nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 40)))))
                if nat.gt(t_d, 0):
                    m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.add15(ones.corr15(m.read16(nat.add(m.read16(80), 38))), ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 40)))))))
                    t_j = 13496
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 13503
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1062072:  # 1627: (VXM)
            nxt = 1062073
            try:
                m.write16(116, agcmem.cpu_of(13498))
                m.write_raw(2097151, 0)
                t_p = 989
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
        return pc

def S52_2e_2_2e_1(m, pc):
    """Colossus237.P51-P53.S52·2·1"""
    while True:
        if pc == 13503:  # 1634: AXC,1 AXC,2
            nxt = 13504
            try:
                m.write16(116, agcmem.cpu_of(13504))
                m.write_raw(2097151, 1062079)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(198)))
                nxt = 1062079
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 13506:  # 1637: CALL
            nxt = 13507
            try:
                m.write16(116, agcmem.cpu_of(13507))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(13508)))
                t_j = 16933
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
        if pc == 13508:  # 1639: CALL
            nxt = 13509
            try:
                m.write16(116, agcmem.cpu_of(13509))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(13510)))
                t_j = 24228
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
        if pc == 13510:  # 1641: GOTO
            nxt = 13511
            try:
                m.write16(116, agcmem.cpu_of(13511))
                m.write_raw(2097151, 0)
                t_p = 192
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
        if pc == 1062079:  # 1634: (AXC)
            nxt = 1062080
            try:
                m.write16(116, agcmem.cpu_of(13505))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.neg15(1465)))
                nxt = 13506
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R52C(m, pc):
    """Colossus237.P51-P53.R52C"""
    while True:
        if pc == 16406:  # 354: CA SWSAMPLE
            nxt = 16407
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(716)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16407:  # 355: EXTEND
            nxt = 16408
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 16408:  # 356: BZMF R52M
            nxt = 16409
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1113))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R52D(m, pc):
    """Colossus237.P51-P53.R52D"""
    while True:
        if pc == 16409:  # 357: TC BANKCALL
            nxt = 16410
            try:
                m.charge(1)
                m.write16(2, 1050)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16411:  # 359: TCF R52L
            nxt = 16412
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1137))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16412:  # 360: TCF R52J
            nxt = 16413
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1108))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16413:  # 361: TC UPFLAG
            nxt = 16414
            try:
                m.charge(1)
                m.write16(2, 1054)
                nxt = m.jump(m.addr(2845))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R52JA(m, pc):
    """Colossus237.P51-P53.R52JA"""
    while True:
        if pc == 16415:  # 363: CAF BIT10
            nxt = 16416
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2497)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16416:  # 364: MASK STATE +1
            nxt = 16417
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(61))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16417:  # 365: CCS A
            nxt = 16418
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 16421
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 16420
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 16419
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16418:  # 366: TC R52E
            nxt = 16419
            try:
                m.charge(1)
                m.write16(2, 1059)
                nxt = m.jump(m.addr(1066))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16419:  # 367: CAF BIT6
            nxt = 16420
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2501)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16420:  # 368: MASK STATE
            nxt = 16421
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(60))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16421:  # 369: CCS A
            nxt = 16422
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 16425
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 16424
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 16423
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16422:  # 370: TCF R52E
            nxt = 16423
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1066))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16423:  # 371: CAF V06N92
            nxt = 16424
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1129)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16424:  # 372: TC BANKCALL
            nxt = 16425
            try:
                m.charge(1)
                m.write16(2, 1065)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R52E(m, pc):
    """Colossus237.P51-P53.R52E"""
    while True:
        if pc == 16426:  # 374: CA SWSAMPLE
            nxt = 16427
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(716)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16427:  # 376: EXTEND
            nxt = 16428
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 16428:  # 377: BZMF R52F
            nxt = 16429
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1077))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16429:  # 378: CS STATE
            nxt = 16430
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(60))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16430:  # 379: MASK BIT4
            nxt = 16431
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2503))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16431:  # 380: CCS A
            nxt = 16432
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 16435
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 16434
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 16433
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16432:  # 381: TC +3
            nxt = 16433
            try:
                m.charge(1)
                m.write16(2, 1073)
                nxt = m.jump(m.addr(1075))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16433:  # 382: CA PAC
            nxt = 16434
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1021)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16435:  # 384: CA SAC
            nxt = 16436
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1019)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R52F(m, pc):
    """Colossus237.P51-P53.R52F"""
    while True:
        if pc == 16437:  # 386: CAF .5SEC
            nxt = 16438
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2521)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16438:  # 387: TC BANKCALL
            nxt = 16439
            try:
                m.charge(1)
                m.write16(2, 1079)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16440:  # 389: CAF BIT10
            nxt = 16441
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2497)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16441:  # 390: MASK STATE +1
            nxt = 16442
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(61))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16442:  # 391: CCS A
            nxt = 16443
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 16446
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 16445
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 16444
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16443:  # 392: TCF R52HA
            nxt = 16444
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1092))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16444:  # 393: CAF BIT15
            nxt = 16445
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2492)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16445:  # 394: MASK STATE +7
            nxt = 16446
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(67))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16446:  # 395: EXTEND
            nxt = 16447
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 16447:  # 396: BZF R52C
            nxt = 16448
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1046))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R52HA(m, pc):
    """Colossus237.P51-P53.R52HA"""
    while True:
        if pc == 16452:  # 401: TC BANKCALL
            nxt = 16453
            try:
                m.charge(1)
                m.write16(2, 1093)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16454:  # 403: CA STATE +1
            nxt = 16455
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(61)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16455:  # 404: MASK BIT5
            nxt = 16456
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2502))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16456:  # 405: EXTEND
            nxt = 16457
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 16457:  # 406: BZF R52Q
            nxt = 16458
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1088))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16458:  # 408: CS STATE +1
            nxt = 16459
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(61))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16459:  # 409: MASK BIT7
            nxt = 16460
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2500))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16460:  # 410: CCS A
            nxt = 16461
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 16464
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 16463
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 16462
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16461:  # 411: TCF R52SYNC
            nxt = 16462
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1106))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R52I(m, pc):
    """Colossus237.P51-P53.R52I"""
    while True:
        if pc == 16462:  # 413: CA STATE +5
            nxt = 16463
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(65)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16463:  # 414: MASK BIT10
            nxt = 16464
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2497))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16464:  # 415: CCS A
            nxt = 16465
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 16468
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 16467
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 16466
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16465:  # 416: TC R52D
            nxt = 16466
            try:
                m.charge(1)
                m.write16(2, 1106)
                nxt = m.jump(m.addr(1049))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R52SYNC(m, pc):
    """Colossus237.P51-P53.R52SYNC"""
    while True:
        if pc == 16466:  # 417: CAF 1.8SEC
            nxt = 16467
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1149)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16467:  # 418: TCF R52F +1
            nxt = 16468
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R52J(m, pc):
    """Colossus237.P51-P53.R52J"""
    while True:
        if pc == 16468:  # 420: TC DOWNFLAG
            nxt = 16469
            try:
                m.charge(1)
                m.write16(2, 1109)
                nxt = m.jump(m.addr(2855))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16470:  # 422: TC ALARM
            nxt = 16471
            try:
                m.charge(1)
                m.write16(2, 1111)
                nxt = m.jump(m.addr(2911))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16472:  # 424: TC R52JA
            nxt = 16473
            try:
                m.charge(1)
                m.write16(2, 1113)
                nxt = m.jump(m.addr(1055))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R52M(m, pc):
    """Colossus237.P51-P53.R52M"""
    while True:
        if pc == 16473:  # 425: CAF BIT6
            nxt = 16474
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2501)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16474:  # 427: MASK STATE
            nxt = 16475
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(60))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16475:  # 428: CCS A
            nxt = 16476
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 16479
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 16478
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 16477
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16476:  # 429: TC R52F
            nxt = 16477
            try:
                m.charge(1)
                m.write16(2, 1117)
                nxt = m.jump(m.addr(1077))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16477:  # 430: INHINT
            nxt = 16478
            try:
                m.charge(1)
                m.effect('interrupts', 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16478:  # 431: CAF PRIO24
            nxt = 16479
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(4017)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16479:  # 432: TC FINDVAC
            nxt = 16480
            try:
                m.charge(1)
                m.write16(2, 1120)
                nxt = m.jump(m.addr(2594))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16482:  # 435: RELINT
            nxt = 16483
            try:
                m.charge(1)
                m.effect('interrupts', 1)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16483:  # 436: TCF R52F
            nxt = 16484
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1077))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R52L(m, pc):
    """Colossus237.P51-P53.R52L"""
    while True:
        if pc == 16497:  # 448: CAF BIT10
            nxt = 16498
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2497)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16498:  # 449: MASK STATE +1
            nxt = 16499
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(61))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16499:  # 450: CCS A
            nxt = 16500
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 16503
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 16502
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 16501
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16500:  # 451: TC R52J
            nxt = 16501
            try:
                m.charge(1)
                m.write16(2, 1141)
                nxt = m.jump(m.addr(1108))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16501:  # 452: CAF OCT404
            nxt = 16502
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1148)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16502:  # 453: TC BANKCALL
            nxt = 16503
            try:
                m.charge(1)
                m.write16(2, 1143)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16504:  # 455: TCF TERM52
            nxt = 16505
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1150))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16505:  # 456: TCF R52F
            nxt = 16506
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1077))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16506:  # 457: TCF R52F
            nxt = 16507
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1077))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16507:  # 458: TCF ENDOFJOB
            nxt = 16508
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2634))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def S50(m, pc):
    """Colossus237.P51-P53.S50"""
    while True:
        if pc == 16526:  # 546: STQ
            nxt = 16527
            try:
                m.write16(116, agcmem.cpu_of(16527))
                m.write_raw(2097151, 0)
                t_p = 192
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 16528
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16528:  # 548: STCALL  TSIGHT
            nxt = 16529
            try:
                m.write16(116, agcmem.cpu_of(16528))
                m.write_raw(2097151, 1065104)
                t_p = 1414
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
        if pc == 16530:  # 550: STOVL  VMOON
            nxt = 16531
            try:
                m.write16(116, agcmem.cpu_of(16530))
                m.write_raw(2097151, 1065106)
                t_p = 1513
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
        if pc == 16532:  # 552: STODL  VSUN
            nxt = 16533
            try:
                m.write16(116, agcmem.cpu_of(16532))
                m.write_raw(2097151, 1065108)
                t_p = 1507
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
        if pc == 16534:  # 554: STCALL  TDEC1
            nxt = 16535
            try:
                m.write16(116, agcmem.cpu_of(16534))
                m.write_raw(2097151, 1065110)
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
        if pc == 16536:  # 556: SSP TIX,2
            nxt = 16537
            try:
                m.write16(116, agcmem.cpu_of(16538))
                m.write_raw(2097151, 1065112)
                t_p = nat.work(41, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(0))
                nxt = 1065112
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065104:  # 548: (CALL)
            nxt = 1065105
            try:
                m.write16(116, agcmem.cpu_of(16529))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16530)))
                t_j = 26696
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
        if pc == 1065106:  # 550: (VLOAD)
            nxt = 1065107
            try:
                m.write16(116, agcmem.cpu_of(16531))
                m.write_raw(2097151, 0)
                t_p = nat.work(2, m.read16(80), 45)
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
        if pc == 1065108:  # 552: (DLOAD)
            nxt = 1065109
            try:
                m.write16(116, agcmem.cpu_of(16533))
                m.write_raw(2097151, 0)
                t_p = 1414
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
        if pc == 1065110:  # 554: (CALL)
            nxt = 1065111
            try:
                m.write16(116, agcmem.cpu_of(16535))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16536)))
                t_j = 15909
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
        if pc == 1065112:  # 556: (TIX)
            nxt = 1065113
            try:
                m.write16(116, agcmem.cpu_of(16539))
                m.write_raw(2097151, 0)
                t_d = nat.sub(nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 39)))), nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 41)))))
                if nat.gt(t_d, 0):
                    m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.add15(ones.corr15(m.read16(nat.add(m.read16(80), 39))), ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 41)))))))
                    t_j = 16558
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 16540
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PICAPAR(m, pc):
    """Colossus237.P51-P53.PICAPAR"""
    while True:
        if pc == 16596:  # 678: TC MAKECADR
            nxt = 16597
            try:
                m.charge(1)
                m.write16(2, 1237)
                nxt = m.jump(m.addr(2436))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16597:  # 679: TS QMIN
            nxt = 16598
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1023), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 16599
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16598:  # 680: TC INTPRET
            nxt = 16599
            try:
                m.charge(1)
                m.write16(2, 1239)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16599:  # 681: CALL
            nxt = 16600
            try:
                m.write16(116, agcmem.cpu_of(16600))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16601)))
                t_j = 24346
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
        if pc == 16601:  # 683: CALL
            nxt = 16602
            try:
                m.write16(116, agcmem.cpu_of(16602))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16603)))
                t_j = 18807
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
        if pc == 16603:  # 686: SETPD
            nxt = 16604
            try:
                m.write16(116, agcmem.cpu_of(16604))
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
        if pc == 16605:  # 688: SET DLOAD
            nxt = 16606
            try:
                m.write16(116, agcmem.cpu_of(16606))
                m.write_raw(2097151, 1065181)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 512), 512)
                m.write16(63, ones.or16(t_w, 512))
                nxt = 1065181
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16608:  # 691: STOVL  BESTI
            nxt = 16609
            try:
                m.write16(116, agcmem.cpu_of(16608))
                m.write_raw(2097151, 1065184)
                t_p = 194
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
        if pc == 16610:  # 693: VXSC PDVL
            nxt = 16611
            try:
                m.write16(116, agcmem.cpu_of(16611))
                m.write_raw(2097151, 1065186)
                t_p = 16705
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
        if pc == 16613:  # 696: AXT,1 VXSC
            nxt = 16614
            try:
                m.write16(116, agcmem.cpu_of(16614))
                m.write_raw(2097151, 1065189)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(228))
                nxt = 1065189
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16616:  # 699: VAD
            nxt = 16617
            try:
                m.write16(116, agcmem.cpu_of(16616))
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
        if pc == 16617:  # 700: VXM UNIT
            nxt = 16618
            try:
                m.write16(116, agcmem.cpu_of(16618))
                m.write_raw(2097151, 1065193)
                t_p = 989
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
        if pc == 16619:  # 702: STORE  SAX
            nxt = 16620
            try:
                m.write16(116, agcmem.cpu_of(16619))
                m.write_raw(2097151, 0)
                t_p = 1519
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
        if pc == 16620:  # 703: SSP SSP
            nxt = 16621
            try:
                m.write16(116, agcmem.cpu_of(16622))
                m.write_raw(2097151, 1065196)
                t_p = nat.work(40, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(6))
                nxt = 1065196
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065181:  # 688: (DLOAD)
            nxt = 1065182
            try:
                m.write16(116, agcmem.cpu_of(16607))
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
        if pc == 1065184:  # 691: (VLOAD)
            nxt = 1065185
            try:
                m.write16(116, agcmem.cpu_of(16609))
                m.write_raw(2097151, 0)
                t_p = 1483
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
        if pc == 1065186:  # 693: (PDVL)
            nxt = 1065187
            try:
                m.write16(116, agcmem.cpu_of(16612))
                m.write_raw(2097151, 0)
                t_p = 1495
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
        if pc == 1065189:  # 696: (VXSC)
            nxt = 1065190
            try:
                m.write16(116, agcmem.cpu_of(16615))
                m.write_raw(2097151, 0)
                t_p = 16707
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
        if pc == 1065193:  # 700: (UNIT)
            nxt = 1065194
            try:
                m.write16(116, agcmem.cpu_of(16618))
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
        if pc == 1065196:  # 703: (SSP)
            nxt = 1065197
            try:
                m.write16(116, agcmem.cpu_of(16624))
                m.write_raw(2097151, 0)
                t_p = nat.work(41, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(6))
                nxt = 16625
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PIC1(m, pc):
    """Colossus237.P51-P53.PIC1"""
    while True:
        if pc == 16625:  # 708: TIX,1 GOTO
            nxt = 16626
            try:
                m.write16(116, agcmem.cpu_of(16626))
                m.write_raw(2097151, 1065201)
                t_d = nat.sub(nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))), nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 40)))))
                if nat.gt(t_d, 0):
                    m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.add15(ones.corr15(m.read16(nat.add(m.read16(80), 38))), ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 40)))))))
                    t_j = 16628
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1065201
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065201:  # 708: (GOTO)
            nxt = 1065202
            try:
                m.write16(116, agcmem.cpu_of(16627))
                m.write_raw(2097151, 0)
                t_j = 16715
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

def PIC2(m, pc):
    """Colossus237.P51-P53.PIC2"""
    while True:
        if pc == 16628:  # 711: VLOAD* CALL
            nxt = 16629
            try:
                m.write16(116, agcmem.cpu_of(16629))
                m.write_raw(2097151, 1065204)
                t_p = nat.work(nat.sub(17384, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 16631:  # 714: BON LXA,2
            nxt = 16632
            try:
                m.write16(116, agcmem.cpu_of(16633))
                m.write_raw(2097151, 1065207)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 64), 64)
                if t_on:
                    t_j = 16625
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1065207
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065204:  # 711: (CALL)
            nxt = 1065205
            try:
                m.write16(116, agcmem.cpu_of(16630))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16631)))
                t_j = 16687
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
        if pc == 1065207:  # 714: (LXA)
            nxt = 1065208
            try:
                m.write16(116, agcmem.cpu_of(16634))
                m.write_raw(2097151, 0)
                t_p = nat.work(38, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.corr15(m.read16(agcmem.cpu_of(t_p)))))
                nxt = 16635
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PIC3(m, pc):
    """Colossus237.P51-P53.PIC3"""
    while True:
        if pc == 16635:  # 718: TIX,2 GOTO
            nxt = 16636
            try:
                m.write16(116, agcmem.cpu_of(16636))
                m.write_raw(2097151, 1065211)
                t_d = nat.sub(nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 39)))), nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 41)))))
                if nat.gt(t_d, 0):
                    m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.add15(ones.corr15(m.read16(nat.add(m.read16(80), 39))), ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 41)))))))
                    t_j = 16638
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1065211
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065211:  # 718: (GOTO)
            nxt = 1065212
            try:
                m.write16(116, agcmem.cpu_of(16637))
                m.write_raw(2097151, 0)
                t_j = 16625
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

def PIC4(m, pc):
    """Colossus237.P51-P53.PIC4"""
    while True:
        if pc == 16638:  # 721: VLOAD* CALL
            nxt = 16639
            try:
                m.write16(116, agcmem.cpu_of(16639))
                m.write_raw(2097151, 1065214)
                t_p = nat.work(nat.sub(17384, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 39))))), m.read16(80), 45)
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
        if pc == 16641:  # 724: BON VLOAD*
            nxt = 16642
            try:
                m.write16(116, agcmem.cpu_of(16643))
                m.write_raw(2097151, 1065217)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 64), 64)
                if t_on:
                    t_j = 16635
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1065217
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16645:  # 728: DOT* DSU
            nxt = 16646
            try:
                m.write16(116, agcmem.cpu_of(16646))
                m.write_raw(2097151, 1065221)
                t_p = nat.work(nat.sub(17384, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 39))))), m.read16(80), 45)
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
        if pc == 16648:  # 731: BMN DAD
            nxt = 16649
            try:
                m.write16(116, agcmem.cpu_of(16649))
                m.write_raw(2097151, 1065224)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 16635
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1065224
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16651:  # 734: BPL
            nxt = 16652
            try:
                m.write16(116, agcmem.cpu_of(16652))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 16635
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 16653
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16653:  # 737: VLOAD* DOT
            nxt = 16654
            try:
                m.write16(116, agcmem.cpu_of(16654))
                m.write_raw(2097151, 1065229)
                t_p = nat.work(nat.sub(17384, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 16656:  # 740: DSU BMN
            nxt = 16657
            try:
                m.write16(116, agcmem.cpu_of(16657))
                m.write_raw(2097151, 1065232)
                t_p = 16713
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
        if pc == 16659:  # 743: VLOAD* DOT
            nxt = 16660
            try:
                m.write16(116, agcmem.cpu_of(16660))
                m.write_raw(2097151, 1065235)
                t_p = nat.work(nat.sub(17384, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 39))))), m.read16(80), 45)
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
        if pc == 16662:  # 746: DSU BPL
            nxt = 16663
            try:
                m.write16(116, agcmem.cpu_of(16663))
                m.write_raw(2097151, 1065238)
                t_p = 16713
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
        if pc == 16665:  # 749: GOTO
            nxt = 16666
            try:
                m.write16(116, agcmem.cpu_of(16666))
                m.write_raw(2097151, 0)
                t_j = 16635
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
        if pc == 1065214:  # 721: (CALL)
            nxt = 1065215
            try:
                m.write16(116, agcmem.cpu_of(16640))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16641)))
                t_j = 16687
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
        if pc == 1065217:  # 724: (VLOAD)
            nxt = 1065218
            try:
                m.write16(116, agcmem.cpu_of(16644))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(17384, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 1065221:  # 728: (DSU)
            nxt = 1065222
            try:
                m.write16(116, agcmem.cpu_of(16647))
                m.write_raw(2097151, 0)
                t_p = 16709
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
        if pc == 1065224:  # 731: (DAD)
            nxt = 1065225
            try:
                m.write16(116, agcmem.cpu_of(16650))
                m.write_raw(2097151, 0)
                t_p = 16711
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
        if pc == 1065229:  # 737: (DOT)
            nxt = 1065230
            try:
                m.write16(116, agcmem.cpu_of(16655))
                m.write_raw(2097151, 0)
                t_p = 1519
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
        if pc == 1065232:  # 740: (BMN)
            nxt = 1065233
            try:
                m.write16(116, agcmem.cpu_of(16658))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 16625
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 16659
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065235:  # 743: (DOT)
            nxt = 1065236
            try:
                m.write16(116, agcmem.cpu_of(16661))
                m.write_raw(2097151, 0)
                t_p = 1519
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
        if pc == 1065238:  # 746: (BPL)
            nxt = 1065239
            try:
                m.write16(116, agcmem.cpu_of(16664))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 16667
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 16665
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def STRATGY(m, pc):
    """Colossus237.P51-P53.STRATGY"""
    while True:
        if pc == 16667:  # 751: BONCLR
            nxt = 16668
            try:
                m.write16(116, agcmem.cpu_of(16669))
                m.write_raw(2097151, 0)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 512), 512)
                m.write16(63, ones.and16(t_w, 65023))
                if t_on:
                    t_j = 16682
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 16670
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16670:  # 754: XCHX,1 XCHX,2
            nxt = 16671
            try:
                m.write16(116, agcmem.cpu_of(16671))
                m.write_raw(2097151, 1065246)
                t_p = 194
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                t_k = ones.corr15(m.read16(agcmem.cpu_of(t_p)))
                t_x = ones.corr15(m.read16(nat.add(m.read16(80), 38)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(t_x))
                m.write16(nat.add(m.read16(80), 38), ones.ext16(t_k))
                nxt = 1065246
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065246:  # 754: (XCHX)
            nxt = 1065247
            try:
                m.write16(116, agcmem.cpu_of(16672))
                m.write_raw(2097151, 0)
                t_p = 195
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                t_k = ones.corr15(m.read16(agcmem.cpu_of(t_p)))
                t_x = ones.corr15(m.read16(nat.add(m.read16(80), 39)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(t_x))
                m.write16(nat.add(m.read16(80), 39), ones.ext16(t_k))
                nxt = 16673
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def STRAT(m, pc):
    """Colossus237.P51-P53.STRAT"""
    while True:
        if pc == 16673:  # 757: VLOAD* DOT*
            nxt = 16674
            try:
                m.write16(116, agcmem.cpu_of(16674))
                m.write_raw(2097151, 1065249)
                t_p = nat.work(nat.sub(17384, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 16676:  # 760: PUSH BOFINV
            nxt = 16677
            try:
                m.write16(116, agcmem.cpu_of(16676))
                m.write_raw(2097151, 1065252)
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
        if pc == 16679:  # 763: DLOAD DSU
            nxt = 16680
            try:
                m.write16(116, agcmem.cpu_of(16679))
                m.write_raw(2097151, 1065255)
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
        if pc == 16680:  # 764: BPL
            nxt = 16681
            try:
                m.write16(116, agcmem.cpu_of(16681))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 16635
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 16682
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065249:  # 757: (DOT)
            nxt = 1065250
            try:
                m.write16(116, agcmem.cpu_of(16675))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(17384, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 39))))), m.read16(80), 45)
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
        if pc == 1065252:  # 760: (BOFINV)
            nxt = 1065253
            try:
                m.write16(116, agcmem.cpu_of(16678))
                m.write_raw(2097151, 0)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 512), 512)
                m.write16(63, ones.xor16(t_w, 512))
                if ones.eq(t_on, 0):
                    t_j = 16670
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 16679
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065255:  # 763: (DSU)
            nxt = 1065256
            try:
                m.write16(116, agcmem.cpu_of(16679))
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
        return pc

def NEWPAR(m, pc):
    """Colossus237.P51-P53.NEWPAR"""
    while True:
        if pc == 16682:  # 766: SXA,1 SXA,2
            nxt = 16683
            try:
                m.write16(116, agcmem.cpu_of(16683))
                m.write_raw(2097151, 1065258)
                t_p = 194
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))
                nxt = 1065258
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16685:  # 769: GOTO
            nxt = 16686
            try:
                m.write16(116, agcmem.cpu_of(16686))
                m.write_raw(2097151, 0)
                t_j = 16635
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
        if pc == 1065258:  # 766: (SXA)
            nxt = 1065259
            try:
                m.write16(116, agcmem.cpu_of(16684))
                m.write_raw(2097151, 0)
                t_p = 195
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))
                nxt = 16685
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def OCCULT(m, pc):
    """Colossus237.P51-P53.OCCULT"""
    while True:
        if pc == 16687:  # 771: MXV BVSU
            nxt = 16688
            try:
                m.write16(116, agcmem.cpu_of(16688))
                m.write_raw(2097151, 1065263)
                t_p = 1501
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
        if pc == 16690:  # 774: BZE
            nxt = 16691
            try:
                m.write16(116, agcmem.cpu_of(16691))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), 0):
                    t_j = 16702
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 16692
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16692:  # 776: BMN SIGN
            nxt = 16693
            try:
                m.write16(116, agcmem.cpu_of(16693))
                m.write_raw(2097151, 1065268)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 16702
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1065268
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16695:  # 779: BMN SIGN
            nxt = 16696
            try:
                m.write16(116, agcmem.cpu_of(16696))
                m.write_raw(2097151, 1065271)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 16702
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1065271
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16698:  # 782: BMN CLRGO
            nxt = 16699
            try:
                m.write16(116, agcmem.cpu_of(16699))
                m.write_raw(2097151, 1065274)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 16702
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1065274
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065263:  # 771: (BVSU)
            nxt = 1065264
            try:
                m.write16(116, agcmem.cpu_of(16689))
                m.write_raw(2097151, 0)
                t_p = nat.work(14, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3589
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065268:  # 776: (SIGN)
            nxt = 1065269
            try:
                m.write16(116, agcmem.cpu_of(16694))
                m.write_raw(2097151, 0)
                t_p = 111
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3988
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065271:  # 779: (SIGN)
            nxt = 1065272
            try:
                m.write16(116, agcmem.cpu_of(16697))
                m.write_raw(2097151, 0)
                t_p = 113
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3988
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065274:  # 782: (CLRGO)
            nxt = 1065275
            try:
                m.write16(116, agcmem.cpu_of(16701))
                m.write_raw(2097151, 0)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 64), 64)
                m.write16(63, ones.and16(t_w, 65471))
                t_p = nat.work(42, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                t_c = m.read16(agcmem.cpu_of(t_p))
                t_cd = ones.corr15(t_c)
                m.write16(4, agcmem.fbank_of_cadr(t_cd, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = m.jump(agcmem.window_of_cadr(t_cd))
                raise _Out
                nxt = 16702
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CULTED(m, pc):
    """Colossus237.P51-P53.CULTED"""
    while True:
        if pc == 16702:  # 786: SETGO
            nxt = 16703
            try:
                m.write16(116, agcmem.cpu_of(16704))
                m.write_raw(2097151, 0)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 64), 64)
                m.write16(63, ones.or16(t_w, 64))
                t_p = nat.work(42, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                t_c = m.read16(agcmem.cpu_of(t_p))
                t_cd = ones.corr15(t_c)
                m.write16(4, agcmem.fbank_of_cadr(t_cd, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = m.jump(agcmem.window_of_cadr(t_cd))
                raise _Out
                nxt = 16705
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PICEND(m, pc):
    """Colossus237.P51-P53.PICEND"""
    while True:
        if pc == 16715:  # 796: BOFF EXIT
            nxt = 16716
            try:
                m.write16(116, agcmem.cpu_of(16717))
                m.write_raw(2097151, 1065291)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 512), 512)
                if ones.eq(t_on, 0):
                    t_j = 16719
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1065291
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16718:  # 799: TC PICBXT
            nxt = 16719
            try:
                m.charge(1)
                m.write16(2, 1359)
                nxt = m.jump(m.addr(1361))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065291:  # 796: (EXIT)
            nxt = 1065292
            try:
                m.write16(116, agcmem.cpu_of(16717))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 16718
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PICGXT(m, pc):
    """Colossus237.P51-P53.PICGXT"""
    while True:
        if pc == 16719:  # 800: EXIT
            nxt = 16720
            try:
                m.write16(116, agcmem.cpu_of(16719))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 16720
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16720:  # 801: INCR QMIN
            nxt = 16721
            try:
                m.charge(2)
                m.write16(m.addr(1023), ones.add16(m.read16(m.addr(1023)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PICBXT(m, pc):
    """Colossus237.P51-P53.PICBXT"""
    while True:
        if pc == 16721:  # 802: CA QMIN
            nxt = 16722
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1023)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16722:  # 803: TC SWCALL
            nxt = 16723
            try:
                m.charge(1)
                m.write16(2, 1363)
                nxt = m.jump(m.addr(2417))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R51(m, pc):
    """Colossus237.P51-P53.R51"""
    while True:
        if pc == 16723:  # 815: EXIT
            nxt = 16724
            try:
                m.write16(116, agcmem.cpu_of(16723))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 16724
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16724:  # 816: CAF BIT1
            nxt = 16725
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16725:  # 817: TS STARIND
            nxt = 16726
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(196), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 16727
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16726:  # 818: TS MARKINDX
            nxt = 16727
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(193), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 16728
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R51_2e_2(m, pc):
    """Colossus237.P51-P53.R51·2"""
    while True:
        if pc == 16727:  # 819: TC INTPRET
            nxt = 16728
            try:
                m.charge(1)
                m.write16(2, 1368)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R51_2e_3(m, pc):
    """Colossus237.P51-P53.R51·3"""
    while True:
        if pc == 16728:  # 820: CLEAR CLEAR
            nxt = 16729
            try:
                m.write16(116, agcmem.cpu_of(16729))
                m.write_raw(2097151, 1065304)
                t_w = m.read16(61)
                t_on = ones.eq(ones.and16(t_w, 256), 256)
                m.write16(61, ones.and16(t_w, 65279))
                nxt = 1065304
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16731:  # 823: EXIT
            nxt = 16732
            try:
                m.write16(116, agcmem.cpu_of(16731))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 16732
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16732:  # 824: TC PHASCHNG
            nxt = 16733
            try:
                m.charge(1)
                m.write16(2, 1373)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16735:  # 827: INDEX STARIND
            nxt = 16736
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(196))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 16736:  # 828: CA BESTI
            nxt = 16737
            try:
                t_r = m.reword(12482, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 16736)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(194)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16737:  # 829: EXTEND
            nxt = 16738
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 16738:  # 830: MP 1/6TH
            nxt = 16739
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(1478)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16739:  # 831: TS STARCODE
            nxt = 16740
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(477), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 16741
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16740:  # 832: CAF V01N70
            nxt = 16741
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1477)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16741:  # 833: TC BANKCALL
            nxt = 16742
            try:
                m.charge(1)
                m.write16(2, 1382)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16743:  # 835: TC GOTOPOOH
            nxt = 16744
            try:
                m.charge(1)
                m.write16(2, 1384)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16744:  # 836: TC +5
            nxt = 16745
            try:
                m.charge(1)
                m.write16(2, 1385)
                nxt = m.jump(m.addr(1389))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16745:  # 837: TC -5
            nxt = 16746
            try:
                m.charge(1)
                m.write16(2, 1386)
                nxt = m.jump(m.addr(1380))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16746:  # 838: CAF SIX
            nxt = 16747
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(3209)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16747:  # 839: TC BLANKET
            nxt = 16748
            try:
                m.charge(1)
                m.write16(2, 1388)
                nxt = m.jump(m.addr(2829))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16748:  # 840: TCF ENDOFJOB
            nxt = 16749
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2634))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16749:  # 841: TC INTPRET
            nxt = 16750
            try:
                m.charge(1)
                m.write16(2, 1390)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16750:  # 842: RTB CALL
            nxt = 16751
            try:
                m.write16(116, agcmem.cpu_of(16751))
                m.write_raw(2097151, 1065326)
                m.write16(116, agcmem.cpu_of(16751))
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
        if pc == 16753:  # 845: SSP LXA,1
            nxt = 16754
            try:
                m.write16(116, agcmem.cpu_of(16755))
                m.write_raw(2097151, 1065329)
                t_p = nat.work(40, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(0))
                nxt = 1065329
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16757:  # 849: TIX,1
            nxt = 16758
            try:
                m.write16(116, agcmem.cpu_of(16758))
                m.write_raw(2097151, 0)
                t_d = nat.sub(nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))), nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 40)))))
                if nat.gt(t_d, 0):
                    m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.add15(ones.corr15(m.read16(nat.add(m.read16(80), 38))), ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 40)))))))
                    t_j = 16761
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 16759
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16759:  # 851: STCALL  STARSAV2
            nxt = 16760
            try:
                m.write16(116, agcmem.cpu_of(16759))
                m.write_raw(2097151, 1065335)
                t_p = 1422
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
        if pc == 1065304:  # 820: (CLEAR)
            nxt = 1065305
            try:
                m.write16(116, agcmem.cpu_of(16730))
                m.write_raw(2097151, 0)
                t_w = m.read16(61)
                t_on = ones.eq(ones.and16(t_w, 512), 512)
                m.write16(61, ones.and16(t_w, 65023))
                nxt = 16731
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065326:  # 842: (CALL)
            nxt = 1065327
            try:
                m.write16(116, agcmem.cpu_of(16752))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16753)))
                t_j = 17651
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
        if pc == 1065329:  # 845: (LXA)
            nxt = 1065330
            try:
                m.write16(116, agcmem.cpu_of(16756))
                m.write_raw(2097151, 0)
                t_p = 196
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.corr15(m.read16(agcmem.cpu_of(t_p)))))
                nxt = 16757
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065335:  # 851: (CALL)
            nxt = 1065336
            try:
                m.write16(116, agcmem.cpu_of(16760))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16761)))
                t_j = 16762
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

def R51ST(m, pc):
    """Colossus237.P51-P53.R51ST"""
    while True:
        if pc == 16761:  # 853: STORE  STARSAV1
            nxt = 16762
            try:
                m.write16(116, agcmem.cpu_of(16761))
                m.write_raw(2097151, 0)
                t_p = 1416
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
        if pc == 16762:  # 854: EXIT
            nxt = 16763
            try:
                m.write16(116, agcmem.cpu_of(16762))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 16763
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16763:  # 855: CS MODREG
            nxt = 16764
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(521))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16764:  # 856: AD OCT66
            nxt = 16765
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1476))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16765:  # 858: EXTEND
            nxt = 16766
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 16766:  # 859: BZF R51B
            nxt = 16767
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1471))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16767:  # 860: TC INTPRET
            nxt = 16768
            try:
                m.charge(1)
                m.write16(2, 1408)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16768:  # 861: CALL
            nxt = 16769
            try:
                m.write16(116, agcmem.cpu_of(16769))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16770)))
                t_j = 16386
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

def R51A(m, pc):
    """Colossus237.P51-P53.R51A"""
    while True:
        if pc == 16770:  # 863: CALL
            nxt = 16771
            try:
                m.write16(116, agcmem.cpu_of(16771))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16772)))
                t_j = 17083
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
        if pc == 16772:  # 865: STORE  STARSAV2
            nxt = 16773
            try:
                m.write16(116, agcmem.cpu_of(16772))
                m.write_raw(2097151, 0)
                t_p = 1422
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
        if pc == 16773:  # 866: EXIT
            nxt = 16774
            try:
                m.write16(116, agcmem.cpu_of(16773))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 16774
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16774:  # 867: TC BANKCALL
            nxt = 16775
            try:
                m.charge(1)
                m.write16(2, 1415)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16776:  # 869: TC INTPRET
            nxt = 16777
            try:
                m.charge(1)
                m.write16(2, 1417)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16777:  # 870: DLOAD CALL
            nxt = 16778
            try:
                m.write16(116, agcmem.cpu_of(16778))
                m.write_raw(2097151, 1065353)
                t_p = 1414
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
        if pc == 16780:  # 873: EXIT
            nxt = 16781
            try:
                m.write16(116, agcmem.cpu_of(16780))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 16781
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16781:  # 874: CCS STARIND
            nxt = 16782
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(196)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 16785
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 16784
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 16783
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16782:  # 875: TC R51.4
            nxt = 16783
            try:
                m.charge(1)
                m.write16(2, 1423)
                nxt = m.jump(m.addr(1460))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16783:  # 876: TC INTPRET
            nxt = 16784
            try:
                m.charge(1)
                m.write16(2, 1424)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16784:  # 877: MXV UNIT
            nxt = 16785
            try:
                m.write16(116, agcmem.cpu_of(16785))
                m.write_raw(2097151, 1065360)
                t_p = 989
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
        if pc == 16786:  # 879: STORE  STARAD
            nxt = 16787
            try:
                m.write16(116, agcmem.cpu_of(16786))
                m.write_raw(2097151, 0)
                t_p = 1501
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
        if pc == 16787:  # 880: EXIT
            nxt = 16788
            try:
                m.write16(116, agcmem.cpu_of(16787))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 16788
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16788:  # 881: TC PHASCHNG
            nxt = 16789
            try:
                m.charge(1)
                m.write16(2, 1429)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16791:  # 884: TC INTPRET
            nxt = 16792
            try:
                m.charge(1)
                m.write16(2, 1432)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16792:  # 885: VLOAD
            nxt = 16793
            try:
                m.write16(116, agcmem.cpu_of(16793))
                m.write_raw(2097151, 0)
                t_p = 1422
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
        if pc == 16794:  # 887: STOVL  6D
            nxt = 16795
            try:
                m.write16(116, agcmem.cpu_of(16794))
                m.write_raw(2097151, 1065370)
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
        if pc == 16796:  # 889: STOVL  12D
            nxt = 16797
            try:
                m.write16(116, agcmem.cpu_of(16796))
                m.write_raw(2097151, 1065372)
                t_p = nat.work(12, m.read16(80), 45)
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
        if pc == 16798:  # 891: STCALL  STARAD +6
            nxt = 16799
            try:
                m.write16(116, agcmem.cpu_of(16798))
                m.write_raw(2097151, 1065374)
                t_p = 1507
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
        if pc == 16800:  # 893: BOFF CALL
            nxt = 16801
            try:
                m.write16(116, agcmem.cpu_of(16802))
                m.write_raw(2097151, 1065376)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 4), 4)
                if ones.eq(t_on, 0):
                    t_j = 16808
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1065376
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16804:  # 897: CALL
            nxt = 16805
            try:
                m.write16(116, agcmem.cpu_of(16805))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16806)))
                t_j = 17539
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
        if pc == 16806:  # 899: CLEAR
            nxt = 16807
            try:
                m.write16(116, agcmem.cpu_of(16807))
                m.write_raw(2097151, 0)
                t_w = m.read16(62)
                t_on = ones.eq(ones.and16(t_w, 8), 8)
                m.write16(62, ones.and16(t_w, 65527))
                nxt = 16808
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065353:  # 870: (CALL)
            nxt = 1065354
            try:
                m.write16(116, agcmem.cpu_of(16779))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16780)))
                t_j = 17651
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
        if pc == 1065360:  # 877: (UNIT)
            nxt = 1065361
            try:
                m.write16(116, agcmem.cpu_of(16785))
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
        if pc == 1065370:  # 887: (VLOAD)
            nxt = 1065371
            try:
                m.write16(116, agcmem.cpu_of(16795))
                m.write_raw(2097151, 0)
                t_p = 1416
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
        if pc == 1065372:  # 889: (VLOAD)
            nxt = 1065373
            try:
                m.write16(116, agcmem.cpu_of(16797))
                m.write_raw(2097151, 0)
                t_p = 1408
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
        if pc == 1065374:  # 891: (CALL)
            nxt = 1065375
            try:
                m.write16(116, agcmem.cpu_of(16799))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16800)))
                t_j = 16839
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
        if pc == 1065376:  # 893: (CALL)
            nxt = 1065377
            try:
                m.write16(116, agcmem.cpu_of(16803))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16804)))
                t_j = 24284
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

def R51K(m, pc):
    """Colossus237.P51-P53.R51K"""
    while True:
        if pc == 16808:  # 901: EXIT
            nxt = 16809
            try:
                m.write16(116, agcmem.cpu_of(16808))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 16809
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16809:  # 902: CAF OCT14
            nxt = 16810
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2992)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16810:  # 903: TC BANKCALL
            nxt = 16811
            try:
                m.charge(1)
                m.write16(2, 1451)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16812:  # 905: TC GOTOPOOH
            nxt = 16813
            try:
                m.charge(1)
                m.write16(2, 1453)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16813:  # 906: TC +2
            nxt = 16814
            try:
                m.charge(1)
                m.write16(2, 1454)
                nxt = m.jump(m.addr(1455))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16814:  # 907: TC +3
            nxt = 16815
            try:
                m.charge(1)
                m.write16(2, 1455)
                nxt = m.jump(m.addr(1457))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16815:  # 909: TC BANKCALL
            nxt = 16816
            try:
                m.charge(1)
                m.write16(2, 1456)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16817:  # 911: TC INTPRET
            nxt = 16818
            try:
                m.charge(1)
                m.write16(2, 1458)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16818:  # 912: GOTO
            nxt = 16819
            try:
                m.write16(116, agcmem.cpu_of(16819))
                m.write_raw(2097151, 0)
                t_j = 17507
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

def R51_2e_4(m, pc):
    """Colossus237.P51-P53.R51·4"""
    while True:
        if pc == 16820:  # 914: TC INTPRET
            nxt = 16821
            try:
                m.charge(1)
                m.write16(2, 1461)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16821:  # 915: MXV UNIT
            nxt = 16822
            try:
                m.write16(116, agcmem.cpu_of(16822))
                m.write_raw(2097151, 1065397)
                t_p = 989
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
        if pc == 16823:  # 917: STOVL  PLANVEC
            nxt = 16824
            try:
                m.write16(116, agcmem.cpu_of(16823))
                m.write_raw(2097151, 1065399)
                t_p = 1408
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
        if pc == 16825:  # 919: STORE  STARSAV1
            nxt = 16826
            try:
                m.write16(116, agcmem.cpu_of(16825))
                m.write_raw(2097151, 0)
                t_p = 1416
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
        if pc == 16826:  # 920: SSP
            nxt = 16827
            try:
                m.write16(116, agcmem.cpu_of(16828))
                m.write_raw(2097151, 0)
                t_p = 196
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(0))
                nxt = 16829
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16829:  # 923: GOTO
            nxt = 16830
            try:
                m.write16(116, agcmem.cpu_of(16830))
                m.write_raw(2097151, 0)
                t_j = 16728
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
        if pc == 1065397:  # 915: (UNIT)
            nxt = 1065398
            try:
                m.write16(116, agcmem.cpu_of(16822))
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
        if pc == 1065399:  # 917: (VLOAD)
            nxt = 1065400
            try:
                m.write16(116, agcmem.cpu_of(16824))
                m.write_raw(2097151, 0)
                t_p = 1422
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

def R51B(m, pc):
    """Colossus237.P51-P53.R51B"""
    while True:
        if pc == 16831:  # 925: TC INTPRET
            nxt = 16832
            try:
                m.charge(1)
                m.write16(2, 1472)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16832:  # 926: CALL
            nxt = 16833
            try:
                m.write16(116, agcmem.cpu_of(16833))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16834)))
                t_j = 17578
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
        if pc == 16834:  # 928: GOTO
            nxt = 16835
            try:
                m.write16(116, agcmem.cpu_of(16835))
                m.write_raw(2097151, 0)
                t_j = 16770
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

def CHKSDATA(m, pc):
    """Colossus237.P51-P53.CHKSDATA"""
    while True:
        if pc == 16839:  # 1002: STQ SET
            nxt = 16840
            try:
                m.write16(116, agcmem.cpu_of(16840))
                m.write_raw(2097151, 1065415)
                t_p = 1535
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1065415
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065415:  # 1002: (SET)
            nxt = 1065416
            try:
                m.write16(116, agcmem.cpu_of(16841))
                m.write_raw(2097151, 0)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 4), 4)
                m.write16(60, ones.or16(t_w, 4))
                nxt = 16842
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CHKSAB(m, pc):
    """Colossus237.P51-P53.CHKSAB"""
    while True:
        if pc == 16842:  # 1005: AXC,1
            nxt = 16843
            try:
                m.write16(116, agcmem.cpu_of(16843))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(1501)))
                nxt = 16844
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CHKSB(m, pc):
    """Colossus237.P51-P53.CHKSB"""
    while True:
        if pc == 16844:  # 1008: VLOAD* DOT*
            nxt = 16845
            try:
                m.write16(116, agcmem.cpu_of(16845))
                m.write_raw(2097151, 1065420)
                t_p = nat.work(nat.sub(0, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 16847:  # 1011: SL1 ACOS
            nxt = 16848
            try:
                m.write16(116, agcmem.cpu_of(16847))
                m.write_raw(2097151, 1065423)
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
        if pc == 16848:  # 1012: STORE  THETA
            nxt = 16849
            try:
                m.write16(116, agcmem.cpu_of(16848))
                m.write_raw(2097151, 0)
                t_p = nat.work(20, m.read16(80), 45)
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
        if pc == 16849:  # 1013: BOFF INVERT
            nxt = 16850
            try:
                m.write16(116, agcmem.cpu_of(16851))
                m.write_raw(2097151, 1065425)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 4), 4)
                if ones.eq(t_on, 0):
                    t_j = 16859
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1065425
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16853:  # 1017: AXC,1 DLOAD
            nxt = 16854
            try:
                m.write16(116, agcmem.cpu_of(16854))
                m.write_raw(2097151, 1065429)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(6)))
                nxt = 1065429
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16856:  # 1020: STORE  18D
            nxt = 16857
            try:
                m.write16(116, agcmem.cpu_of(16856))
                m.write_raw(2097151, 0)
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
        if pc == 16857:  # 1021: GOTO
            nxt = 16858
            try:
                m.write16(116, agcmem.cpu_of(16858))
                m.write_raw(2097151, 0)
                t_j = 16844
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
        if pc == 1065420:  # 1008: (DOT)
            nxt = 1065421
            try:
                m.write16(116, agcmem.cpu_of(16846))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(6, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 1065423:  # 1011: (ACOS)
            nxt = 1065424
            try:
                m.write16(116, agcmem.cpu_of(16847))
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
        if pc == 1065425:  # 1013: (INVERT)
            nxt = 1065426
            try:
                m.write16(116, agcmem.cpu_of(16852))
                m.write_raw(2097151, 0)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 4), 4)
                m.write16(60, ones.xor16(t_w, 4))
                nxt = 16853
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065429:  # 1017: (DLOAD)
            nxt = 1065430
            try:
                m.write16(116, agcmem.cpu_of(16855))
                m.write_raw(2097151, 0)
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
        return pc

def CAL53A(m, pc):
    """Colossus237.P51-P53.CAL53A"""
    while True:
        if pc == 16883:  # 1059: STQ CALL
            nxt = 16884
            try:
                m.write16(116, agcmem.cpu_of(16884))
                m.write_raw(2097151, 1065459)
                t_p = nat.work(29, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1065459
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16886:  # 1062: RTB SSP
            nxt = 16887
            try:
                m.write16(116, agcmem.cpu_of(16887))
                m.write_raw(2097151, 1065462)
                m.write16(116, agcmem.cpu_of(16887))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 17566
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16890:  # 1066: AXT,1 SETPD
            nxt = 16891
            try:
                m.write16(116, agcmem.cpu_of(16891))
                m.write_raw(2097151, 1065466)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(3))
                nxt = 1065466
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065459:  # 1059: (CALL)
            nxt = 1065460
            try:
                m.write16(116, agcmem.cpu_of(16885))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16886)))
                t_j = 13486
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
        if pc == 1065462:  # 1062: (SSP)
            nxt = 1065463
            try:
                m.write16(116, agcmem.cpu_of(16889))
                m.write_raw(2097151, 0)
                t_p = nat.work(40, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(1))
                nxt = 16890
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065466:  # 1066: (SETPD)
            nxt = 1065467
            try:
                m.write16(116, agcmem.cpu_of(16892))
                m.write_raw(2097151, 0)
                t_p = nat.work(4, m.read16(80), 45)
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

def CALOOP(m, pc):
    """Colossus237.P51-P53.CALOOP"""
    while True:
        if pc == 16893:  # 1069: DLOAD* SR1
            nxt = 16894
            try:
                m.write16(116, agcmem.cpu_of(16894))
                m.write_raw(2097151, 1065469)
                t_p = 621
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
        if pc == 16895:  # 1071: PDDL* SR1
            nxt = 16896
            try:
                m.write16(116, agcmem.cpu_of(16896))
                m.write_raw(2097151, 1065471)
                t_p = nat.work(nat.sub(4, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 16897:  # 1073: DSU ABS
            nxt = 16898
            try:
                m.write16(116, agcmem.cpu_of(16897))
                m.write_raw(2097151, 1065473)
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
        if pc == 16898:  # 1074: PUSH DSU
            nxt = 16899
            try:
                m.write16(116, agcmem.cpu_of(16898))
                m.write_raw(2097151, 1065474)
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
        if pc == 16900:  # 1076: BMN DLOAD
            nxt = 16901
            try:
                m.write16(116, agcmem.cpu_of(16901))
                m.write_raw(2097151, 1065476)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 16924
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1065476
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16902:  # 1078: DSU BPL
            nxt = 16903
            try:
                m.write16(116, agcmem.cpu_of(16903))
                m.write_raw(2097151, 1065478)
                t_p = 16944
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
        if pc == 1065469:  # 1069: (SR1)
            nxt = 1065470
            try:
                m.write16(116, agcmem.cpu_of(16894))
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
        if pc == 1065471:  # 1071: (SR1)
            nxt = 1065472
            try:
                m.write16(116, agcmem.cpu_of(16896))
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
        if pc == 1065473:  # 1073: (ABS)
            nxt = 1065474
            try:
                m.write16(116, agcmem.cpu_of(16897))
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
        if pc == 1065474:  # 1074: (DSU)
            nxt = 1065475
            try:
                m.write16(116, agcmem.cpu_of(16899))
                m.write_raw(2097151, 0)
                t_p = 16943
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
        if pc == 1065476:  # 1076: (DLOAD)
            nxt = 1065477
            try:
                m.write16(116, agcmem.cpu_of(16901))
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
        if pc == 1065478:  # 1078: (BPL)
            nxt = 1065479
            try:
                m.write16(116, agcmem.cpu_of(16904))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 16924
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 16905
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def COARFINE(m, pc):
    """Colossus237.P51-P53.COARFINE"""
    while True:
        if pc == 16905:  # 1081: EXIT
            nxt = 16906
            try:
                m.write16(116, agcmem.cpu_of(16905))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 16906
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16906:  # 1082: TC BANKCALL
            nxt = 16907
            try:
                m.charge(1)
                m.write16(2, 1547)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16908:  # 1084: TC BANKCALL
            nxt = 16909
            try:
                m.charge(1)
                m.write16(2, 1549)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16910:  # 1086: TC CURTAINS
            nxt = 16911
            try:
                m.charge(1)
                m.write16(2, 1551)
                nxt = m.jump(m.addr(2982))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16911:  # 1088: TC BANKCALL
            nxt = 16912
            try:
                m.charge(1)
                m.write16(2, 1552)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16913:  # 1090: TC BANKCALL
            nxt = 16914
            try:
                m.charge(1)
                m.write16(2, 1554)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16915:  # 1092: TC CURTAINS
            nxt = 16916
            try:
                m.charge(1)
                m.write16(2, 1556)
                nxt = m.jump(m.addr(2982))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16916:  # 1093: TC INTPRET
            nxt = 16917
            try:
                m.charge(1)
                m.write16(2, 1557)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16917:  # 1094: RTB VLOAD
            nxt = 16918
            try:
                m.write16(116, agcmem.cpu_of(16918))
                m.write_raw(2097151, 1065493)
                m.write16(116, agcmem.cpu_of(16918))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 17080
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16920:  # 1097: STORE  GCOMP
            nxt = 16921
            try:
                m.write16(116, agcmem.cpu_of(16920))
                m.write_raw(2097151, 0)
                t_p = 825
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
        if pc == 16921:  # 1098: SET GOTO
            nxt = 16922
            try:
                m.write16(116, agcmem.cpu_of(16922))
                m.write_raw(2097151, 1065497)
                t_w = m.read16(62)
                t_on = ones.eq(ones.and16(t_w, 16384), 16384)
                m.write16(62, ones.or16(t_w, 16384))
                nxt = 1065497
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065493:  # 1094: (VLOAD)
            nxt = 1065494
            try:
                m.write16(116, agcmem.cpu_of(16919))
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
        if pc == 1065497:  # 1098: (GOTO)
            nxt = 1065498
            try:
                m.write16(116, agcmem.cpu_of(16923))
                m.write_raw(2097151, 0)
                t_j = 16926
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

def CALOOP1(m, pc):
    """Colossus237.P51-P53.CALOOP1"""
    while True:
        if pc == 16924:  # 1101: TIX,1
            nxt = 16925
            try:
                m.write16(116, agcmem.cpu_of(16925))
                m.write_raw(2097151, 0)
                t_d = nat.sub(nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))), nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 40)))))
                if nat.gt(t_d, 0):
                    m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.add15(ones.corr15(m.read16(nat.add(m.read16(80), 38))), ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 40)))))))
                    t_j = 16893
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 16926
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def FINEONLY(m, pc):
    """Colossus237.P51-P53.FINEONLY"""
    while True:
        if pc == 16926:  # 1103: AXC,1 AXC,2
            nxt = 16927
            try:
                m.write16(116, agcmem.cpu_of(16927))
                m.write_raw(2097151, 1065502)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(1465)))
                nxt = 1065502
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16929:  # 1106: CALL
            nxt = 16930
            try:
                m.write16(116, agcmem.cpu_of(16930))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(16931)))
                t_j = 16933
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
        if pc == 16931:  # 1108: GOTO
            nxt = 16932
            try:
                m.write16(116, agcmem.cpu_of(16932))
                m.write_raw(2097151, 0)
                t_p = nat.work(29, m.read16(80), 45)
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
        if pc == 1065502:  # 1103: (AXC)
            nxt = 1065503
            try:
                m.write16(116, agcmem.cpu_of(16928))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.neg15(989)))
                nxt = 16929
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P51(m, pc):
    """Colossus237.P51-P53.P51"""
    while True:
        if pc == 16945:  # 1338: CS IMODES30
            nxt = 16946
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(720))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16946:  # 1339: MASK BIT9
            nxt = 16947
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2498))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16947:  # 1340: CCS A
            nxt = 16948
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 16951
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 16950
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 16949
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16948:  # 1341: TC P51A
            nxt = 16949
            try:
                m.charge(1)
                m.write16(2, 1589)
                nxt = m.jump(m.addr(1592))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16949:  # 1343: TC ALARM
            nxt = 16950
            try:
                m.charge(1)
                m.write16(2, 1590)
                nxt = m.jump(m.addr(2911))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16951:  # 1345: TC GOTOPOOH
            nxt = 16952
            try:
                m.charge(1)
                m.write16(2, 1592)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P51A(m, pc):
    """Colossus237.P51-P53.P51A"""
    while True:
        if pc == 16952:  # 1346: TC BANKCALL
            nxt = 16953
            try:
                m.charge(1)
                m.write16(2, 1593)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P51AA(m, pc):
    """Colossus237.P51-P53.P51AA"""
    while True:
        if pc == 16954:  # 1349: CAF PRFMSTAQ
            nxt = 16955
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2512)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16955:  # 1350: TC BANKCALL
            nxt = 16956
            try:
                m.charge(1)
                m.write16(2, 1596)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16957:  # 1352: TC GOTOPOOH
            nxt = 16958
            try:
                m.charge(1)
                m.write16(2, 1598)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16958:  # 1353: TC P51B
            nxt = 16959
            try:
                m.charge(1)
                m.write16(2, 1599)
                nxt = m.jump(m.addr(1633))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16959:  # 1354: TC PHASCHNG
            nxt = 16960
            try:
                m.charge(1)
                m.write16(2, 1600)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16962:  # 1357: CAF P51ZERO
            nxt = 16963
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16963:  # 1358: TS THETAD
            nxt = 16964
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(621), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 16965
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16964:  # 1359: TS THETAD +1
            nxt = 16965
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(622), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 16966
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16965:  # 1360: TS THETAD +2
            nxt = 16966
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(623), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 16967
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16966:  # 1361: CAF V6N22
            nxt = 16967
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1718)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16967:  # 1362: TC BANKCALL
            nxt = 16968
            try:
                m.charge(1)
                m.write16(2, 1608)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16969:  # 1364: CAF V41K
            nxt = 16970
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1719)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16970:  # 1365: TC BANKCALL
            nxt = 16971
            try:
                m.charge(1)
                m.write16(2, 1611)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16972:  # 1367: TC BANKCALL
            nxt = 16973
            try:
                m.charge(1)
                m.write16(2, 1613)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16974:  # 1369: TC BANKCALL
            nxt = 16975
            try:
                m.charge(1)
                m.write16(2, 1615)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16976:  # 1371: TC CURTAINS
            nxt = 16977
            try:
                m.charge(1)
                m.write16(2, 1617)
                nxt = m.jump(m.addr(2982))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16977:  # 1372: TC BANKCALL
            nxt = 16978
            try:
                m.charge(1)
                m.write16(2, 1618)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16979:  # 1374: TC BANKCALL
            nxt = 16980
            try:
                m.charge(1)
                m.write16(2, 1620)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16981:  # 1376: TC CURTAINS
            nxt = 16982
            try:
                m.charge(1)
                m.write16(2, 1622)
                nxt = m.jump(m.addr(2982))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16982:  # 1377: TC INTPRET
            nxt = 16983
            try:
                m.charge(1)
                m.write16(2, 1623)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16983:  # 1378: RTB VLOAD
            nxt = 16984
            try:
                m.write16(116, agcmem.cpu_of(16984))
                m.write_raw(2097151, 1065559)
                m.write16(116, agcmem.cpu_of(16984))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 17080
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16986:  # 1381: STORE  GCOMP
            nxt = 16987
            try:
                m.write16(116, agcmem.cpu_of(16986))
                m.write_raw(2097151, 0)
                t_p = 825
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
        if pc == 16987:  # 1382: SET EXIT
            nxt = 16988
            try:
                m.write16(116, agcmem.cpu_of(16988))
                m.write_raw(2097151, 1065563)
                t_w = m.read16(62)
                t_on = ones.eq(ones.and16(t_w, 16384), 16384)
                m.write16(62, ones.or16(t_w, 16384))
                nxt = 1065563
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16989:  # 1384: TC PHASCHNG
            nxt = 16990
            try:
                m.charge(1)
                m.write16(2, 1630)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16992:  # 1387: TCF P51AA
            nxt = 16993
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1594))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065559:  # 1378: (VLOAD)
            nxt = 1065560
            try:
                m.write16(116, agcmem.cpu_of(16985))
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
        if pc == 1065563:  # 1382: (EXIT)
            nxt = 1065564
            try:
                m.write16(116, agcmem.cpu_of(16988))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 16989
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P51B(m, pc):
    """Colossus237.P51-P53.P51B"""
    while True:
        if pc == 16993:  # 1391: TC PHASCHNG
            nxt = 16994
            try:
                m.charge(1)
                m.write16(2, 1634)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16995:  # 1393: TC INTPRET
            nxt = 16996
            try:
                m.charge(1)
                m.write16(2, 1636)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 16996:  # 1394: SSP SETPD
            nxt = 16997
            try:
                m.write16(116, agcmem.cpu_of(16998))
                m.write_raw(2097151, 1065572)
                t_p = 196
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(0))
                nxt = 1065572
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17000:  # 1398: CLEAR EXIT
            nxt = 17001
            try:
                m.write16(116, agcmem.cpu_of(17001))
                m.write_raw(2097151, 1065576)
                t_w = m.read16(61)
                t_on = ones.eq(ones.and16(t_w, 256), 256)
                m.write16(61, ones.and16(t_w, 65279))
                nxt = 1065576
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17002:  # 1400: CAF BIT1
            nxt = 17003
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17003:  # 1401: TS MARKINDX
            nxt = 17004
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(193), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17005
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065572:  # 1394: (SETPD)
            nxt = 1065573
            try:
                m.write16(116, agcmem.cpu_of(16999))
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
        if pc == 1065576:  # 1398: (EXIT)
            nxt = 1065577
            try:
                m.write16(116, agcmem.cpu_of(17001))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 17002
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P51C(m, pc):
    """Colossus237.P51-P53.P51C"""
    while True:
        if pc == 17004:  # 1403: TC PHASCHNG
            nxt = 17005
            try:
                m.charge(1)
                m.write16(2, 1645)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17007:  # 1406: TC CHECKMM
            nxt = 17008
            try:
                m.charge(1)
                m.write16(2, 1648)
                nxt = m.jump(m.addr(2731))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17009:  # 1408: TCF P51C.1
            nxt = 17010
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1655))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17010:  # 1409: TC INTPRET
            nxt = 17011
            try:
                m.charge(1)
                m.write16(2, 1651)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17011:  # 1410: CALL
            nxt = 17012
            try:
                m.write16(116, agcmem.cpu_of(17012))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17013)))
                t_j = 17578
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
        if pc == 17013:  # 1412: GOTO
            nxt = 17014
            try:
                m.write16(116, agcmem.cpu_of(17014))
                m.write_raw(2097151, 0)
                t_j = 17018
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

def P51C_2e_1(m, pc):
    """Colossus237.P51-P53.P51C·1"""
    while True:
        if pc == 17015:  # 1414: TC INTPRET
            nxt = 17016
            try:
                m.charge(1)
                m.write16(2, 1656)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17016:  # 1415: CALL
            nxt = 17017
            try:
                m.write16(116, agcmem.cpu_of(17017))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17018)))
                t_j = 17111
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

def P51C_2e_2(m, pc):
    """Colossus237.P51-P53.P51C·2"""
    while True:
        if pc == 17018:  # 1417: CALL
            nxt = 17019
            try:
                m.write16(116, agcmem.cpu_of(17019))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17020)))
                t_j = 17083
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
        if pc == 17020:  # 1419: PUSH
            nxt = 17021
            try:
                m.write16(116, agcmem.cpu_of(17020))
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
        if pc == 17021:  # 1420: SLOAD BZE
            nxt = 17022
            try:
                m.write16(116, agcmem.cpu_of(17022))
                m.write_raw(2097151, 1065597)
                t_p = 196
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
        if pc == 17024:  # 1423: VLOAD STADR
            nxt = 17025
            try:
                m.write16(116, agcmem.cpu_of(17024))
                m.write_raw(2097151, 1065600)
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
        if pc == 17025:  # 1424: STORE  STARSAV2
            nxt = 17026
            try:
                m.write16(116, agcmem.cpu_of(17025))
                m.write_raw(2097151, 0)
                t_p = 1422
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
        if pc == 17026:  # 1425: GOTO
            nxt = 17027
            try:
                m.write16(116, agcmem.cpu_of(17027))
                m.write_raw(2097151, 0)
                t_j = 17034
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
        if pc == 1065597:  # 1420: (BZE)
            nxt = 1065598
            try:
                m.write16(116, agcmem.cpu_of(17023))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), 0):
                    t_j = 17028
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 17024
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065600:  # 1423: (STADR)
            nxt = 1065601
            try:
                m.write16(116, agcmem.cpu_of(17024))
                m.write_raw(2097151, 0)
                nxt = 17025
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P51D(m, pc):
    """Colossus237.P51-P53.P51D"""
    while True:
        if pc == 17028:  # 1427: VLOAD STADR
            nxt = 17029
            try:
                m.write16(116, agcmem.cpu_of(17028))
                m.write_raw(2097151, 1065604)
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
        if pc == 17029:  # 1428: STODL  STARSAV1
            nxt = 17030
            try:
                m.write16(116, agcmem.cpu_of(17029))
                m.write_raw(2097151, 1065605)
                t_p = 1416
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
        if pc == 17031:  # 1430: CALL
            nxt = 17032
            try:
                m.write16(116, agcmem.cpu_of(17032))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17033)))
                t_j = 17651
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
        if pc == 17033:  # 1432: STORE  PLANVEC
            nxt = 17034
            try:
                m.write16(116, agcmem.cpu_of(17033))
                m.write_raw(2097151, 0)
                t_p = 1408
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
        if pc == 1065604:  # 1427: (STADR)
            nxt = 1065605
            try:
                m.write16(116, agcmem.cpu_of(17028))
                m.write_raw(2097151, 0)
                nxt = 17029
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065605:  # 1428: (DLOAD)
            nxt = 1065606
            try:
                m.write16(116, agcmem.cpu_of(17030))
                m.write_raw(2097151, 0)
                t_p = 1414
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

def P51E(m, pc):
    """Colossus237.P51-P53.P51E"""
    while True:
        if pc == 17034:  # 1433: EXIT
            nxt = 17035
            try:
                m.write16(116, agcmem.cpu_of(17034))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 17035
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17035:  # 1434: TC PHASCHNG
            nxt = 17036
            try:
                m.charge(1)
                m.write16(2, 1676)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17038:  # 1437: TC BANKCALL
            nxt = 17039
            try:
                m.charge(1)
                m.write16(2, 1679)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17040:  # 1440: CCS STARIND
            nxt = 17041
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(196)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 17044
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 17043
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 17042
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17041:  # 1441: TCF P51F
            nxt = 17042
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1688))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17042:  # 1442: TC PHASCHNG
            nxt = 17043
            try:
                m.charge(1)
                m.write16(2, 1683)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17045:  # 1445: CAF BIT1
            nxt = 17046
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17046:  # 1446: TS STARIND
            nxt = 17047
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(196), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17048
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17047:  # 1447: TCF P51C
            nxt = 17048
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1644))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P51F(m, pc):
    """Colossus237.P51-P53.P51F"""
    while True:
        if pc == 17048:  # 1448: TC PHASCHNG
            nxt = 17049
            try:
                m.charge(1)
                m.write16(2, 1689)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17051:  # 1451: TC INTPRET
            nxt = 17052
            try:
                m.charge(1)
                m.write16(2, 1692)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17052:  # 1452: DLOAD CALL
            nxt = 17053
            try:
                m.write16(116, agcmem.cpu_of(17053))
                m.write_raw(2097151, 1065628)
                t_p = 1414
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
        if pc == 17055:  # 1455: STOVL  12D
            nxt = 17056
            try:
                m.write16(116, agcmem.cpu_of(17055))
                m.write_raw(2097151, 1065631)
                t_p = nat.work(12, m.read16(80), 45)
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
        if pc == 17057:  # 1457: STOVL  6D
            nxt = 17058
            try:
                m.write16(116, agcmem.cpu_of(17057))
                m.write_raw(2097151, 1065633)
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
        if pc == 17059:  # 1459: STOVL  STARAD
            nxt = 17060
            try:
                m.write16(116, agcmem.cpu_of(17059))
                m.write_raw(2097151, 1065635)
                t_p = 1501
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
        if pc == 17061:  # 1461: STCALL  STARAD +6
            nxt = 17062
            try:
                m.write16(116, agcmem.cpu_of(17061))
                m.write_raw(2097151, 1065637)
                t_p = 1507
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
        if pc == 17063:  # 1463: BON EXIT
            nxt = 17064
            try:
                m.write16(116, agcmem.cpu_of(17065))
                m.write_raw(2097151, 1065639)
                t_w = m.read16(60)
                t_on = ones.eq(ones.and16(t_w, 4), 4)
                if t_on:
                    t_j = 17067
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1065639
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17066:  # 1466: TC P51AA
            nxt = 17067
            try:
                m.charge(1)
                m.write16(2, 1707)
                nxt = m.jump(m.addr(1594))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065628:  # 1452: (CALL)
            nxt = 1065629
            try:
                m.write16(116, agcmem.cpu_of(17054))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17055)))
                t_j = 17651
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
        if pc == 1065631:  # 1455: (VLOAD)
            nxt = 1065632
            try:
                m.write16(116, agcmem.cpu_of(17056))
                m.write_raw(2097151, 0)
                t_p = 1408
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
        if pc == 1065633:  # 1457: (VLOAD)
            nxt = 1065634
            try:
                m.write16(116, agcmem.cpu_of(17058))
                m.write_raw(2097151, 0)
                t_p = 1416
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
        if pc == 1065635:  # 1459: (VLOAD)
            nxt = 1065636
            try:
                m.write16(116, agcmem.cpu_of(17060))
                m.write_raw(2097151, 0)
                t_p = 1422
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
        if pc == 1065637:  # 1461: (CALL)
            nxt = 1065638
            try:
                m.write16(116, agcmem.cpu_of(17062))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17063)))
                t_j = 16839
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
        if pc == 1065639:  # 1463: (EXIT)
            nxt = 1065640
            try:
                m.write16(116, agcmem.cpu_of(17065))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 17066
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P51G(m, pc):
    """Colossus237.P51-P53.P51G"""
    while True:
        if pc == 17067:  # 1467: CALL
            nxt = 17068
            try:
                m.write16(116, agcmem.cpu_of(17068))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17069)))
                t_j = 24284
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
        if pc == 17069:  # 1469: AXC,1 AXC,2
            nxt = 17070
            try:
                m.write16(116, agcmem.cpu_of(17070))
                m.write_raw(2097151, 1065645)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(1483)))
                nxt = 1065645
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17072:  # 1472: CLEAR CALL
            nxt = 17073
            try:
                m.write16(116, agcmem.cpu_of(17073))
                m.write_raw(2097151, 1065648)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 4096), 4096)
                m.write16(63, ones.and16(t_w, 61439))
                nxt = 1065648
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17075:  # 1475: SET GOTO
            nxt = 17076
            try:
                m.write16(116, agcmem.cpu_of(17076))
                m.write_raw(2097151, 1065651)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 4096), 4096)
                m.write16(63, ones.or16(t_w, 4096))
                nxt = 1065651
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065645:  # 1469: (AXC)
            nxt = 1065646
            try:
                m.write16(116, agcmem.cpu_of(17071))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.neg15(989)))
                nxt = 17072
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065648:  # 1472: (CALL)
            nxt = 1065649
            try:
                m.write16(116, agcmem.cpu_of(17074))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17075)))
                t_j = 16933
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
        if pc == 1065651:  # 1475: (GOTO)
            nxt = 1065652
            try:
                m.write16(116, agcmem.cpu_of(17077))
                m.write_raw(2097151, 0)
                t_j = 17507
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

def SET1_2f_PDT(m, pc):
    """Colossus237.P51-P53.SET1/PDT"""
    while True:
        if pc == 17080:  # 1483: CA TIME1
            nxt = 17081
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(21)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17081:  # 1484: TS 1/PIPADT
            nxt = 17082
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(572), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17083
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17082:  # 1485: TCF DANZIG
            nxt = 17083
            try:
                m.charge(1)
                nxt = m.jump(m.addr(3096))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SXTSM(m, pc):
    """Colossus237.P51-P53.SXTSM"""
    while True:
        if pc == 17083:  # 1490: STQ
            nxt = 17084
            try:
                m.write16(116, agcmem.cpu_of(17084))
                m.write_raw(2097151, 0)
                t_p = 192
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 17085
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17085:  # 1492: LXC,1 DLOAD*
            nxt = 17086
            try:
                m.write16(116, agcmem.cpu_of(17086))
                m.write_raw(2097151, 1065661)
                t_p = 728
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(ones.corr15(m.read16(agcmem.cpu_of(t_p))))))
                nxt = 1065661
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17088:  # 1495: STORE  TSIGHT
            nxt = 17089
            try:
                m.write16(116, agcmem.cpu_of(17088))
                m.write_raw(2097151, 0)
                t_p = 1414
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
        if pc == 17089:  # 1496: AXC,2 SLOAD*
            nxt = 17090
            try:
                m.write16(116, agcmem.cpu_of(17090))
                m.write_raw(2097151, 1065665)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.neg15(196)))
                nxt = 1065665
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17092:  # 1499: AXC,2 VLOAD*
            nxt = 17093
            try:
                m.write16(116, agcmem.cpu_of(17093))
                m.write_raw(2097151, 1065668)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.neg15(108)))
                nxt = 1065668
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17095:  # 1502: STORE  0,2
            nxt = 17096
            try:
                m.write16(116, agcmem.cpu_of(17095))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(0, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 39))))), m.read16(80), 45)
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
        if pc == 17096:  # 1503: DLOAD*
            nxt = 17097
            try:
                m.write16(116, agcmem.cpu_of(17097))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(5, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 17098:  # 1505: STORE  5,2
            nxt = 17099
            try:
                m.write16(116, agcmem.cpu_of(17098))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(5, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 39))))), m.read16(80), 45)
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
        if pc == 17099:  # 1506: CALL
            nxt = 17100
            try:
                m.write16(116, agcmem.cpu_of(17100))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17101)))
                t_j = 23552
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
        if pc == 17101:  # 1508: LXA,1 INCR,1
            nxt = 17102
            try:
                m.write16(116, agcmem.cpu_of(17102))
                m.write_raw(2097151, 1065677)
                t_p = 728
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.corr15(m.read16(agcmem.cpu_of(t_p)))))
                nxt = 1065677
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17104:  # 1511: SXA,1 CALL
            nxt = 17105
            try:
                m.write16(116, agcmem.cpu_of(17105))
                m.write_raw(2097151, 1065680)
                t_p = nat.work(40, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))
                nxt = 1065680
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17107:  # 1514: GOTO
            nxt = 17108
            try:
                m.write16(116, agcmem.cpu_of(17108))
                m.write_raw(2097151, 0)
                t_p = 192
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
        if pc == 1065661:  # 1492: (DLOAD)
            nxt = 1065662
            try:
                m.write16(116, agcmem.cpu_of(17087))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(0, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 1065665:  # 1496: (SLOAD)
            nxt = 1065666
            try:
                m.write16(116, agcmem.cpu_of(17091))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(17109, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 39))))), m.read16(80), 45)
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
        if pc == 1065668:  # 1499: (VLOAD)
            nxt = 1065669
            try:
                m.write16(116, agcmem.cpu_of(17094))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(0, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 1065677:  # 1508: (INCR)
            nxt = 1065678
            try:
                m.write16(116, agcmem.cpu_of(17103))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.add15(ones.corr15(m.read16(nat.add(m.read16(80), 38))), 2)))
                nxt = 17104
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1065680:  # 1511: (CALL)
            nxt = 1065681
            try:
                m.write16(116, agcmem.cpu_of(17106))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17107)))
                t_j = 24417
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

def PROG52(m, pc):
    """Colossus237.P51-P53.PROG52"""
    while True:
        if pc == 17408:  # 116: TC PHASCHNG
            nxt = 17409
            try:
                m.charge(1)
                m.write16(2, 1025)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17410:  # 118: TC DOWNFLAG
            nxt = 17411
            try:
                m.charge(1)
                m.write16(2, 1027)
                nxt = m.jump(m.addr(2855))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17412:  # 121: TC DOWNFLAG
            nxt = 17413
            try:
                m.charge(1)
                m.write16(2, 1029)
                nxt = m.jump(m.addr(2855))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17414:  # 123: TC BANKCALL
            nxt = 17415
            try:
                m.charge(1)
                m.write16(2, 1031)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17416:  # 125: CAF BIT4
            nxt = 17417
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2503)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17417:  # 126: MASK STATE +2
            nxt = 17418
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(62))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17418:  # 127: CCS A
            nxt = 17419
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 17422
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 17421
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 17420
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17419:  # 128: TC P52A
            nxt = 17420
            try:
                m.charge(1)
                m.write16(2, 1036)
                nxt = m.jump(m.addr(1038))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17420:  # 129: CAF BIT2
            nxt = 17421
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2505)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17421:  # 130: TC P52A +1
            nxt = 17422
            try:
                m.charge(1)
                m.write16(2, 1038)
                nxt = m.jump(m.addr(1039))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P52B(m, pc):
    """Colossus237.P51-P53.P52B"""
    while True:
        if pc == 17424:  # 133: CAF BIT1
            nxt = 17425
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17425:  # 134: TC BANKCALL
            nxt = 17426
            try:
                m.charge(1)
                m.write16(2, 1042)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17427:  # 136: TC GOTOPOOH
            nxt = 17428
            try:
                m.charge(1)
                m.write16(2, 1044)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17428:  # 137: TC +5
            nxt = 17429
            try:
                m.charge(1)
                m.write16(2, 1045)
                nxt = m.jump(m.addr(1049))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17429:  # 138: TC P52B
            nxt = 17430
            try:
                m.charge(1)
                m.write16(2, 1046)
                nxt = m.jump(m.addr(1040))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17430:  # 139: TC PHASCHNG
            nxt = 17431
            try:
                m.charge(1)
                m.write16(2, 1047)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17432:  # 141: TC ENDOFJOB
            nxt = 17433
            try:
                m.charge(1)
                m.write16(2, 1049)
                nxt = m.jump(m.addr(2634))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17433:  # 142: CA OPTION2
            nxt = 17434
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(602)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17434:  # 143: MASK THREE
            nxt = 17435
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(3212))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17435:  # 144: INDEX A
            nxt = 17436
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17436:  # 145: TC +1
            nxt = 17437
            try:
                t_r = m.reword(1053, 0, 'tc')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 17436)
                    raise _Out
                m.charge(1)
                m.write16(2, 1053)
                nxt = m.jump(m.addr(1053))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17437:  # 146: TC P52T
            nxt = 17438
            try:
                m.charge(1)
                m.write16(2, 1054)
                nxt = m.jump(m.addr(1057))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17438:  # 147: TC P52J
            nxt = 17439
            try:
                m.charge(1)
                m.write16(2, 1055)
                nxt = m.jump(m.addr(1096))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17439:  # 148: TC P52T
            nxt = 17440
            try:
                m.charge(1)
                m.write16(2, 1056)
                nxt = m.jump(m.addr(1057))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17440:  # 149: TCF P52C
            nxt = 17441
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1104))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P52D(m, pc):
    """Colossus237.P51-P53.P52D"""
    while True:
        if pc == 17472:  # 183: CALL
            nxt = 17473
            try:
                m.write16(116, agcmem.cpu_of(17473))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17474)))
                t_j = 13486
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
        if pc == 17474:  # 185: EXIT
            nxt = 17475
            try:
                m.write16(116, agcmem.cpu_of(17474))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 17475
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17475:  # 186: CAF VB06N22
            nxt = 17476
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1134)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17476:  # 187: TC BANKCALL
            nxt = 17477
            try:
                m.charge(1)
                m.write16(2, 1093)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17478:  # 189: TC GOTOPOOH
            nxt = 17479
            try:
                m.charge(1)
                m.write16(2, 1095)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17479:  # 190: TC +4
            nxt = 17480
            try:
                m.charge(1)
                m.write16(2, 1096)
                nxt = m.jump(m.addr(1099))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P52J(m, pc):
    """Colossus237.P51-P53.P52J"""
    while True:
        if pc == 17480:  # 191: TC INTPRET
            nxt = 17481
            try:
                m.charge(1)
                m.write16(2, 1097)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17481:  # 192: GOTO
            nxt = 17482
            try:
                m.write16(116, agcmem.cpu_of(17482))
                m.write_raw(2097151, 0)
                t_j = 17472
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
        if pc == 17483:  # 194: TC INTPRET
            nxt = 17484
            try:
                m.charge(1)
                m.write16(2, 1100)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17484:  # 195: CALL
            nxt = 17485
            try:
                m.write16(116, agcmem.cpu_of(17485))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17486)))
                t_j = 16883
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
        if pc == 17486:  # 197: SET EXIT
            nxt = 17487
            try:
                m.write16(116, agcmem.cpu_of(17487))
                m.write_raw(2097151, 1066062)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 4096), 4096)
                m.write16(63, ones.or16(t_w, 4096))
                nxt = 1066062
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1066062:  # 197: (EXIT)
            nxt = 1066063
            try:
                m.write16(116, agcmem.cpu_of(17487))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 17488
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P52C(m, pc):
    """Colossus237.P51-P53.P52C"""
    while True:
        if pc == 17488:  # 199: CAF ALRM15
            nxt = 17489
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2512)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17489:  # 200: TC BANKCALL
            nxt = 17490
            try:
                m.charge(1)
                m.write16(2, 1106)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17491:  # 202: TC GOTOPOOH
            nxt = 17492
            try:
                m.charge(1)
                m.write16(2, 1108)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17492:  # 203: TC +2
            nxt = 17493
            try:
                m.charge(1)
                m.write16(2, 1109)
                nxt = m.jump(m.addr(1110))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17493:  # 204: TC P52F
            nxt = 17494
            try:
                m.charge(1)
                m.write16(2, 1110)
                nxt = m.jump(m.addr(1120))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17494:  # 205: TC INTPRET
            nxt = 17495
            try:
                m.charge(1)
                m.write16(2, 1111)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17495:  # 206: RTB DAD
            nxt = 17496
            try:
                m.write16(116, agcmem.cpu_of(17496))
                m.write_raw(2097151, 1066071)
                m.write16(116, agcmem.cpu_of(17496))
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
        if pc == 17498:  # 209: CALL
            nxt = 17499
            try:
                m.write16(116, agcmem.cpu_of(17499))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17500)))
                t_j = 16526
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
        if pc == 17500:  # 211: EXIT
            nxt = 17501
            try:
                m.write16(116, agcmem.cpu_of(17500))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 17501
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1066071:  # 206: (DAD)
            nxt = 1066072
            try:
                m.write16(116, agcmem.cpu_of(17497))
                m.write_raw(2097151, 0)
                t_p = 17533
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

def P52E(m, pc):
    """Colossus237.P51-P53.P52E"""
    while True:
        if pc == 17501:  # 212: TC BANKCALL
            nxt = 17502
            try:
                m.charge(1)
                m.write16(2, 1118)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17503:  # 214: TC P52I
            nxt = 17504
            try:
                m.charge(1)
                m.write16(2, 1120)
                nxt = m.jump(m.addr(1125))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P52F(m, pc):
    """Colossus237.P51-P53.P52F"""
    while True:
        if pc == 17504:  # 215: TC INTPRET
            nxt = 17505
            try:
                m.charge(1)
                m.write16(2, 1121)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17505:  # 216: CALL
            nxt = 17506
            try:
                m.write16(116, agcmem.cpu_of(17506))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17507)))
                t_j = 16723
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

def ENDP50S(m, pc):
    """Colossus237.P51-P53.ENDP50S"""
    while True:
        if pc == 17507:  # 218: EXIT
            nxt = 17508
            try:
                m.write16(116, agcmem.cpu_of(17507))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 17508
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17508:  # 219: TC GOTOPOOH
            nxt = 17509
            try:
                m.charge(1)
                m.write16(2, 1125)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P52I(m, pc):
    """Colossus237.P51-P53.P52I"""
    while True:
        if pc == 17509:  # 220: TC ALARM
            nxt = 17510
            try:
                m.charge(1)
                m.write16(2, 1126)
                nxt = m.jump(m.addr(2911))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17511:  # 223: CAF V05N09
            nxt = 17512
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2531)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17512:  # 224: TC BANKCALL
            nxt = 17513
            try:
                m.charge(1)
                m.write16(2, 1129)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17514:  # 226: TC GOTOPOOH
            nxt = 17515
            try:
                m.charge(1)
                m.write16(2, 1131)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17515:  # 227: TC P52F
            nxt = 17516
            try:
                m.charge(1)
                m.write16(2, 1132)
                nxt = m.jump(m.addr(1120))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17516:  # 228: TC P52C
            nxt = 17517
            try:
                m.charge(1)
                m.write16(2, 1133)
                nxt = m.jump(m.addr(1104))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R55(m, pc):
    """Colossus237.P51-P53.R55"""
    while True:
        if pc == 17539:  # 944: STQ
            nxt = 17540
            try:
                m.write16(116, agcmem.cpu_of(17540))
                m.write_raw(2097151, 0)
                t_p = 1535
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 17541
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17541:  # 946: CALL
            nxt = 17542
            try:
                m.write16(116, agcmem.cpu_of(17542))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17543)))
                t_j = 24160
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

def PULSEM(m, pc):
    """Colossus237.P51-P53.PULSEM"""
    while True:
        if pc == 17543:  # 948: EXIT
            nxt = 17544
            try:
                m.write16(116, agcmem.cpu_of(17543))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 17544
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R55_2e_1(m, pc):
    """Colossus237.P51-P53.R55·1"""
    while True:
        if pc == 17544:  # 949: CAF V06N93
            nxt = 17545
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1180)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17545:  # 950: TC BANKCALL
            nxt = 17546
            try:
                m.charge(1)
                m.write16(2, 1162)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17547:  # 952: TC GOTOPOOH
            nxt = 17548
            try:
                m.charge(1)
                m.write16(2, 1164)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17548:  # 953: TC R55.2
            nxt = 17549
            try:
                m.charge(1)
                m.write16(2, 1165)
                nxt = m.jump(m.addr(1166))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17549:  # 954: TC R55RET
            nxt = 17550
            try:
                m.charge(1)
                m.write16(2, 1166)
                nxt = m.jump(m.addr(1177))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R55_2e_2(m, pc):
    """Colossus237.P51-P53.R55·2"""
    while True:
        if pc == 17550:  # 955: TC PHASCHNG
            nxt = 17551
            try:
                m.charge(1)
                m.write16(2, 1167)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17552:  # 957: CA R55CDR
            nxt = 17553
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1181)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17553:  # 958: TC BANKCALL
            nxt = 17554
            try:
                m.charge(1)
                m.write16(2, 1170)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17555:  # 960: TC BANKCALL
            nxt = 17556
            try:
                m.charge(1)
                m.write16(2, 1172)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17557:  # 962: TC CURTAINS
            nxt = 17558
            try:
                m.charge(1)
                m.write16(2, 1174)
                nxt = m.jump(m.addr(2982))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17558:  # 963: TC PHASCHNG
            nxt = 17559
            try:
                m.charge(1)
                m.write16(2, 1175)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def RDCDUS(m, pc):
    """Colossus237.P51-P53.RDCDUS"""
    while True:
        if pc == 17566:  # 1124: INHINT
            nxt = 17567
            try:
                m.charge(1)
                m.effect('interrupts', 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17567:  # 1125: CA CDUX
            nxt = 17568
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(26)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17568:  # 1126: INDEX FIXLOC
            nxt = 17569
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(80))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17569:  # 1127: TS 1
            nxt = 17570
            try:
                t_r = m.reword(22529, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 17569)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17571
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17570:  # 1128: CA CDUY
            nxt = 17571
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(27)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17571:  # 1129: INDEX FIXLOC
            nxt = 17572
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(80))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17572:  # 1130: TS 2
            nxt = 17573
            try:
                t_r = m.reword(22530, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 17572)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(2), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17574
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17573:  # 1131: CA CDUZ
            nxt = 17574
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(28)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17574:  # 1132: INDEX FIXLOC
            nxt = 17575
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(80))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17575:  # 1133: TS 3
            nxt = 17576
            try:
                t_r = m.reword(22531, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 17575)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(3), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17577
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17576:  # 1134: RELINT
            nxt = 17577
            try:
                m.charge(1)
                m.effect('interrupts', 1)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17577:  # 1135: TC DANZIG
            nxt = 17578
            try:
                m.charge(1)
                m.write16(2, 1194)
                nxt = m.jump(m.addr(3096))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R56(m, pc):
    """Colossus237.P51-P53.R56"""
    while True:
        if pc == 17578:  # 1932: EXIT
            nxt = 17579
            try:
                m.write16(116, agcmem.cpu_of(17578))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 17579
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17579:  # 1933: CAF V06N94B
            nxt = 17580
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1266)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17580:  # 1934: TC BANKCALL
            nxt = 17581
            try:
                m.charge(1)
                m.write16(2, 1197)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17582:  # 1936: TC GOTOPOOH
            nxt = 17583
            try:
                m.charge(1)
                m.write16(2, 1199)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17583:  # 1937: TC R56A
            nxt = 17584
            try:
                m.charge(1)
                m.write16(2, 1200)
                nxt = m.jump(m.addr(1201))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17584:  # 1938: TC -5
            nxt = 17585
            try:
                m.charge(1)
                m.write16(2, 1201)
                nxt = m.jump(m.addr(1195))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def R56A(m, pc):
    """Colossus237.P51-P53.R56A"""
    while True:
        if pc == 17585:  # 1939: TC BANKCALL
            nxt = 17586
            try:
                m.charge(1)
                m.write16(2, 1202)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17587:  # 1942: CAF ZERO
            nxt = 17588
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17588:  # 1943: TC BANKCALL
            nxt = 17589
            try:
                m.charge(1)
                m.write16(2, 1205)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17590:  # 1946: CAF VB53
            nxt = 17591
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1264)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17591:  # 1947: TC BANKCALL
            nxt = 17592
            try:
                m.charge(1)
                m.write16(2, 1208)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17593:  # 1950: TCF GOTOPOOH
            nxt = 17594
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17594:  # 1951: TCF R56A +2
            nxt = 17595
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1203))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17595:  # 1952: TC INTPRET
            nxt = 17596
            try:
                m.charge(1)
                m.write16(2, 1212)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17596:  # 1953: DLOAD
            nxt = 17597
            try:
                m.write16(116, agcmem.cpu_of(17597))
                m.write_raw(2097151, 0)
                t_p = 2008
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
        if pc == 17598:  # 1955: STODL  SAC
            nxt = 17599
            try:
                m.write16(116, agcmem.cpu_of(17598))
                m.write_raw(2097151, 1066174)
                t_p = 1531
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
        if pc == 17600:  # 1957: STORE  PAC
            nxt = 17601
            try:
                m.write16(116, agcmem.cpu_of(17600))
                m.write_raw(2097151, 0)
                t_p = 1533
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
        if pc == 17601:  # 1958: EXIT
            nxt = 17602
            try:
                m.write16(116, agcmem.cpu_of(17601))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 17602
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17602:  # 1959: INHINT
            nxt = 17603
            try:
                m.charge(1)
                m.effect('interrupts', 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17603:  # 1960: EXTEND
            nxt = 17604
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17604:  # 1961: DCA TIME2
            nxt = 17605
            try:
                m.charge(3)
                t_h = m.read16(m.addr(20))
                t_l = m.read16(nat.add(m.addr(20), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17605:  # 1962: INDEX MARKSTAT
            nxt = 17606
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(728))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17606:  # 1963: DXCH 0
            nxt = 17607
            try:
                t_r = m.reword(21505, 0, 'dxch')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 17606)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(0))
                t_l = m.read16(nat.add(m.addr(0), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(0), t_a)
                m.write16(nat.add(m.addr(0), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17607:  # 1964: CA CDUY
            nxt = 17608
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(27)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17608:  # 1965: INDEX MARKSTAT
            nxt = 17609
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(728))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17609:  # 1966: TS 2
            nxt = 17610
            try:
                t_r = m.reword(22530, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 17609)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(2), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17611
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17610:  # 1967: CA SAC
            nxt = 17611
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1019)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17611:  # 1968: INDEX MARKSTAT
            nxt = 17612
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(728))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17612:  # 1969: TS 3
            nxt = 17613
            try:
                t_r = m.reword(22531, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 17612)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(3), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17614
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17613:  # 1970: CA CDUZ
            nxt = 17614
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(28)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17614:  # 1971: INDEX MARKSTAT
            nxt = 17615
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(728))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17615:  # 1972: TS 4
            nxt = 17616
            try:
                t_r = m.reword(22532, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 17615)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(4), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17617
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17616:  # 1973: CA PAC
            nxt = 17617
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1021)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17617:  # 1974: INDEX MARKSTAT
            nxt = 17618
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(728))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17618:  # 1975: TS 5
            nxt = 17619
            try:
                t_r = m.reword(22533, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 17618)
                    raise _Out
                m.charge(2)
                m.write16(5, 1235)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(5), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17620
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17619:  # 1976: CA CDUX
            nxt = 17620
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(26)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17620:  # 1977: INDEX MARKSTAT
            nxt = 17621
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(728))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17621:  # 1978: TS 6
            nxt = 17622
            try:
                t_r = m.reword(22534, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 17621)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(6), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17623
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17622:  # 1979: RELINT
            nxt = 17623
            try:
                m.charge(1)
                m.effect('interrupts', 1)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17623:  # 1980: TC CLEARMRK
            nxt = 17624
            try:
                m.charge(1)
                m.write16(2, 1240)
                nxt = m.jump(m.addr(2837))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17624:  # 1981: CAF OCT16
            nxt = 17625
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2267)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17625:  # 1982: TC BANKCALL
            nxt = 17626
            try:
                m.charge(1)
                m.write16(2, 1242)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17627:  # 1984: TC GOTOPOOH
            nxt = 17628
            try:
                m.charge(1)
                m.write16(2, 1244)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17628:  # 1985: TCF R56B
            nxt = 17629
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1246))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17629:  # 1986: TCF R56A +2
            nxt = 17630
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1203))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1066174:  # 1955: (DLOAD)
            nxt = 1066175
            try:
                m.write16(116, agcmem.cpu_of(17599))
                m.write_raw(2097151, 0)
                t_p = 2010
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

def R56B(m, pc):
    """Colossus237.P51-P53.R56B"""
    while True:
        if pc == 17630:  # 1987: CAF ZERO
            nxt = 17631
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17631:  # 1988: TC BANKCALL
            nxt = 17632
            try:
                m.charge(1)
                m.write16(2, 1248)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17633:  # 1991: CAF V01N71B
            nxt = 17634
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1265)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17634:  # 1992: TC BANKCALL
            nxt = 17635
            try:
                m.charge(1)
                m.write16(2, 1251)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17636:  # 1994: TC GOTOPOOH
            nxt = 17637
            try:
                m.charge(1)
                m.write16(2, 1253)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17637:  # 1995: TC +2
            nxt = 17638
            try:
                m.charge(1)
                m.write16(2, 1254)
                nxt = m.jump(m.addr(1255))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17638:  # 1996: TCF R56B
            nxt = 17639
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1246))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17639:  # 1997: CS HIGH9
            nxt = 17640
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(4043))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17640:  # 1998: MASK STARCODE
            nxt = 17641
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(477))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17641:  # 1999: EXTEND
            nxt = 17642
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17642:  # 2001: MP SIX
            nxt = 17643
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
        if pc == 17643:  # 2002: XCH L
            nxt = 17644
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
        if pc == 17644:  # 2003: INDEX STARIND
            nxt = 17645
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(196))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17645:  # 2004: TS BESTI
            nxt = 17646
            try:
                t_r = m.reword(22722, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 17645)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(194), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17647
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17646:  # 2005: TC INTPRET
            nxt = 17647
            try:
                m.charge(1)
                m.write16(2, 1263)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17647:  # 2006: RVQ
            nxt = 17648
            try:
                m.write16(116, agcmem.cpu_of(17647))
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

def PLANET(m, pc):
    """Colossus237.P51-P53.PLANET"""
    while True:
        if pc == 17651:  # 2010: STORE  TSIGHT
            nxt = 17652
            try:
                m.write16(116, agcmem.cpu_of(17651))
                m.write_raw(2097151, 0)
                t_p = 1414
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
        if pc == 17652:  # 2011: STQ CALL
            nxt = 17653
            try:
                m.write16(116, agcmem.cpu_of(17653))
                m.write_raw(2097151, 1066228)
                t_p = 1535
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1066228
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17655:  # 2014: VLOAD
            nxt = 17656
            try:
                m.write16(116, agcmem.cpu_of(17656))
                m.write_raw(2097151, 0)
                t_p = 1501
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
        if pc == 17657:  # 2016: STOVL  0D
            nxt = 17658
            try:
                m.write16(116, agcmem.cpu_of(17657))
                m.write_raw(2097151, 1066233)
                t_p = nat.work(0, m.read16(80), 45)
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
        if pc == 17659:  # 2018: STOVL  VEARTH
            nxt = 17660
            try:
                m.write16(116, agcmem.cpu_of(17659))
                m.write_raw(2097151, 1066235)
                t_p = 1501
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
        if pc == 17661:  # 2020: STORE  VSUN
            nxt = 17662
            try:
                m.write16(116, agcmem.cpu_of(17661))
                m.write_raw(2097151, 0)
                t_p = 1507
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
        if pc == 1066228:  # 2011: (CALL)
            nxt = 1066229
            try:
                m.write16(116, agcmem.cpu_of(17654))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(17655)))
                t_j = 16526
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
        if pc == 1066233:  # 2016: (VLOAD)
            nxt = 1066234
            try:
                m.write16(116, agcmem.cpu_of(17658))
                m.write_raw(2097151, 0)
                t_p = 1507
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
        if pc == 1066235:  # 2018: (VLOAD)
            nxt = 1066236
            try:
                m.write16(116, agcmem.cpu_of(17660))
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
        return pc

def NOSAM(m, pc):
    """Colossus237.P51-P53.NOSAM"""
    while True:
        if pc == 17662:  # 2021: EXIT
            nxt = 17663
            try:
                m.write16(116, agcmem.cpu_of(17662))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 17663
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17663:  # 2022: CS HIGH9
            nxt = 17664
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(4043))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17664:  # 2023: MASK STARCODE
            nxt = 17665
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(477))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17665:  # 2024: EXTEND
            nxt = 17666
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17666:  # 2025: MP SIGHTSIX
            nxt = 17667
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
        if pc == 17667:  # 2026: XCH L
            nxt = 17668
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
        if pc == 17668:  # 2027: INDEX STARIND
            nxt = 17669
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(196))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17669:  # 2028: TS BESTI
            nxt = 17670
            try:
                t_r = m.reword(22722, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 17669)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(194), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17671
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17670:  # 2029: CCS A
            nxt = 17671
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 17674
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 17673
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 17672
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17671:  # 2030: TCF NOTPLAN
            nxt = 17672
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1299))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17672:  # 2031: CAF VNPLANV
            nxt = 17673
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1323)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17673:  # 2032: TC BANKCALL
            nxt = 17674
            try:
                m.charge(1)
                m.write16(2, 1290)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17675:  # 2034: TC GOTOPOOH
            nxt = 17676
            try:
                m.charge(1)
                m.write16(2, 1292)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17676:  # 2035: TC +2
            nxt = 17677
            try:
                m.charge(1)
                m.write16(2, 1293)
                nxt = m.jump(m.addr(1294))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17677:  # 2036: TC -5
            nxt = 17678
            try:
                m.charge(1)
                m.write16(2, 1294)
                nxt = m.jump(m.addr(1288))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17678:  # 2037: TC INTPRET
            nxt = 17679
            try:
                m.charge(1)
                m.write16(2, 1295)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17679:  # 2038: VLOAD UNIT
            nxt = 17680
            try:
                m.write16(116, agcmem.cpu_of(17680))
                m.write_raw(2097151, 1066255)
                t_p = 1525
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
        if pc == 17681:  # 2040: GOTO
            nxt = 17682
            try:
                m.write16(116, agcmem.cpu_of(17682))
                m.write_raw(2097151, 0)
                t_j = 17702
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
        if pc == 1066255:  # 2038: (UNIT)
            nxt = 1066256
            try:
                m.write16(116, agcmem.cpu_of(17680))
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
        return pc

def P52LS(m, pc):
    """Colossus237.P51-P53.P52LS"""
    while True:
        if pc == 18758:  # 257: STQ SET
            nxt = 18759
            try:
                m.write16(116, agcmem.cpu_of(18759))
                m.write_raw(2097151, 1067334)
                t_p = 192
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1067334
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18761:  # 260: DLOAD
            nxt = 18762
            try:
                m.write16(116, agcmem.cpu_of(18762))
                m.write_raw(2097151, 0)
                t_p = 549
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
        if pc == 18763:  # 262: STORE  TSIGHT
            nxt = 18764
            try:
                m.write16(116, agcmem.cpu_of(18763))
                m.write_raw(2097151, 0)
                t_p = 1414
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
        if pc == 18764:  # 263: VLOAD SET
            nxt = 18765
            try:
                m.write16(116, agcmem.cpu_of(18765))
                m.write_raw(2097151, 1067340)
                t_p = 1045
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
        if pc == 18767:  # 266: STODL  0D
            nxt = 18768
            try:
                m.write16(116, agcmem.cpu_of(18767))
                m.write_raw(2097151, 1067343)
                t_p = nat.work(0, m.read16(80), 45)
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
        if pc == 18769:  # 268: STCALL  6D
            nxt = 18770
            try:
                m.write16(116, agcmem.cpu_of(18769))
                m.write_raw(2097151, 1067345)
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
        if pc == 18771:  # 270: VSR2
            nxt = 18772
            try:
                m.write16(116, agcmem.cpu_of(18771))
                m.write_raw(2097151, 0)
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
        if pc == 18772:  # 271: STODL  ALPHAV
            nxt = 18773
            try:
                m.write16(116, agcmem.cpu_of(18772))
                m.write_raw(2097151, 1067348)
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
        if pc == 18774:  # 274: CALL
            nxt = 18775
            try:
                m.write16(116, agcmem.cpu_of(18775))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(18776)))
                t_j = 15570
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
        if pc == 18776:  # 276: CALL
            nxt = 18777
            try:
                m.write16(116, agcmem.cpu_of(18777))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(18778)))
                t_j = 29406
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
        if pc == 18778:  # 278: EXIT
            nxt = 18779
            try:
                m.write16(116, agcmem.cpu_of(18778))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 18779
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1067334:  # 257: (SET)
            nxt = 1067335
            try:
                m.write16(116, agcmem.cpu_of(18760))
                m.write_raw(2097151, 0)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 2048), 2048)
                m.write16(63, ones.or16(t_w, 2048))
                nxt = 18761
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1067340:  # 263: (SET)
            nxt = 1067341
            try:
                m.write16(116, agcmem.cpu_of(18766))
                m.write_raw(2097151, 0)
                t_w = m.read16(61)
                t_on = ones.eq(ones.and16(t_w, 4096), 4096)
                m.write16(61, ones.or16(t_w, 4096))
                nxt = 18767
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1067343:  # 266: (DLOAD)
            nxt = 1067344
            try:
                m.write16(116, agcmem.cpu_of(18768))
                m.write_raw(2097151, 0)
                t_p = 1414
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
        if pc == 1067345:  # 268: (CALL)
            nxt = 1067346
            try:
                m.write16(116, agcmem.cpu_of(18770))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(18771)))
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
        if pc == 1067348:  # 271: (DLOAD)
            nxt = 1067349
            try:
                m.write16(116, agcmem.cpu_of(18773))
                m.write_raw(2097151, 0)
                t_p = 1414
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

def LSDISP(m, pc):
    """Colossus237.P51-P53.LSDISP"""
    while True:
        if pc == 18779:  # 279: CAF V06N89*
            nxt = 18780
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1349)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18780:  # 280: TC BANKCALL
            nxt = 18781
            try:
                m.charge(1)
                m.write16(2, 1373)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18782:  # 282: TC GOTOPOOH
            nxt = 18783
            try:
                m.charge(1)
                m.write16(2, 1375)
                nxt = m.jump(m.addr(2118))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18783:  # 283: TC +2
            nxt = 18784
            try:
                m.charge(1)
                m.write16(2, 1376)
                nxt = m.jump(m.addr(1377))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18784:  # 284: TC LSDISP
            nxt = 18785
            try:
                m.charge(1)
                m.write16(2, 1377)
                nxt = m.jump(m.addr(1371))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18785:  # 285: TC INTPRET
            nxt = 18786
            try:
                m.charge(1)
                m.write16(2, 1378)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18786:  # 286: CALL
            nxt = 18787
            try:
                m.write16(116, agcmem.cpu_of(18787))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(18788)))
                t_j = 29413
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
        if pc == 18788:  # 288: DLOAD CALL
            nxt = 18789
            try:
                m.write16(116, agcmem.cpu_of(18789))
                m.write_raw(2097151, 1067364)
                t_p = 1414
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
        if pc == 18791:  # 291: VLOAD UNIT
            nxt = 18792
            try:
                m.write16(116, agcmem.cpu_of(18792))
                m.write_raw(2097151, 1067367)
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
        if pc == 18793:  # 293: STODL  XSMD
            nxt = 18794
            try:
                m.write16(116, agcmem.cpu_of(18793))
                m.write_raw(2097151, 1067369)
                t_p = 198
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
        if pc == 18795:  # 295: STCALL  TDEC1
            nxt = 18796
            try:
                m.write16(116, agcmem.cpu_of(18795))
                m.write_raw(2097151, 1067371)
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
        if pc == 18797:  # 297: VLOAD VXV
            nxt = 18798
            try:
                m.write16(116, agcmem.cpu_of(18798))
                m.write_raw(2097151, 1067373)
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
        if pc == 18800:  # 300: VXV UNIT
            nxt = 18801
            try:
                m.write16(116, agcmem.cpu_of(18801))
                m.write_raw(2097151, 1067376)
                t_p = 198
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
        if pc == 18802:  # 302: STORE  ZSMD
            nxt = 18803
            try:
                m.write16(116, agcmem.cpu_of(18802))
                m.write_raw(2097151, 0)
                t_p = 210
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
        if pc == 18803:  # 303: VXV UNIT
            nxt = 18804
            try:
                m.write16(116, agcmem.cpu_of(18804))
                m.write_raw(2097151, 1067379)
                t_p = 198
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
        if pc == 18805:  # 305: STCALL  YSMD
            nxt = 18806
            try:
                m.write16(116, agcmem.cpu_of(18805))
                m.write_raw(2097151, 1067381)
                t_p = 204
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
        if pc == 1067364:  # 288: (CALL)
            nxt = 1067365
            try:
                m.write16(116, agcmem.cpu_of(18790))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(18791)))
                t_j = 15611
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
        if pc == 1067367:  # 291: (UNIT)
            nxt = 1067368
            try:
                m.write16(116, agcmem.cpu_of(18792))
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
        if pc == 1067369:  # 293: (DLOAD)
            nxt = 1067370
            try:
                m.write16(116, agcmem.cpu_of(18794))
                m.write_raw(2097151, 0)
                t_p = 1414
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
        if pc == 1067371:  # 295: (CALL)
            nxt = 1067372
            try:
                m.write16(116, agcmem.cpu_of(18796))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(18797)))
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
        if pc == 1067373:  # 297: (VXV)
            nxt = 1067374
            try:
                m.write16(116, agcmem.cpu_of(18799))
                m.write_raw(2097151, 0)
                t_p = nat.work(6, m.read16(80), 45)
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
        if pc == 1067376:  # 300: (UNIT)
            nxt = 1067377
            try:
                m.write16(116, agcmem.cpu_of(18801))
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
        if pc == 1067379:  # 303: (UNIT)
            nxt = 1067380
            try:
                m.write16(116, agcmem.cpu_of(18804))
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
        if pc == 1067381:  # 305: (CALL)
            nxt = 1067382
            try:
                m.write16(116, agcmem.cpu_of(18806))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(18807)))
                t_p = 192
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

def CALCSMSC(m, pc):
    """Colossus237.P51-P53.CALCSMSC"""
    while True:
        if pc == 18807:  # 1147: DLOAD DMP
            nxt = 18808
            try:
                m.write16(116, agcmem.cpu_of(18808))
                m.write_raw(2097151, 1067383)
                t_p = 478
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
        if pc == 18810:  # 1150: DCOMP
            nxt = 18811
            try:
                m.write16(116, agcmem.cpu_of(18810))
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
        if pc == 18811:  # 1151: PDDL SR1
            nxt = 18812
            try:
                m.write16(116, agcmem.cpu_of(18812))
                m.write_raw(2097151, 1067387)
                t_p = 480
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
        if pc == 18813:  # 1153: PDDL DMP
            nxt = 18814
            try:
                m.write16(116, agcmem.cpu_of(18814))
                m.write_raw(2097151, 1067389)
                t_p = 484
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
        if pc == 18816:  # 1156: VDEF VSL1
            nxt = 18817
            try:
                m.write16(116, agcmem.cpu_of(18816))
                m.write_raw(2097151, 1067392)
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
        if pc == 18817:  # 1157: STORE  XNB
            nxt = 18818
            try:
                m.write16(116, agcmem.cpu_of(18817))
                m.write_raw(2097151, 0)
                t_p = 1483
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
        if pc == 18818:  # 1158: DLOAD DMP
            nxt = 18819
            try:
                m.write16(116, agcmem.cpu_of(18819))
                m.write_raw(2097151, 1067394)
                t_p = 482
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
        if pc == 18821:  # 1161: SL1
            nxt = 18822
            try:
                m.write16(116, agcmem.cpu_of(18821))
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
        if pc == 18822:  # 1162: STORE  26D
            nxt = 18823
            try:
                m.write16(116, agcmem.cpu_of(18822))
                m.write_raw(2097151, 0)
                t_p = nat.work(26, m.read16(80), 45)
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
        if pc == 18823:  # 1163: DMP
            nxt = 18824
            try:
                m.write16(116, agcmem.cpu_of(18824))
                m.write_raw(2097151, 0)
                t_p = 478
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
        if pc == 18825:  # 1165: PDDL DMP
            nxt = 18826
            try:
                m.write16(116, agcmem.cpu_of(18826))
                m.write_raw(2097151, 1067401)
                t_p = 488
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
        if pc == 18828:  # 1168: DSU
            nxt = 18829
            try:
                m.write16(116, agcmem.cpu_of(18828))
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
        if pc == 18829:  # 1169: PDDL DMP
            nxt = 18830
            try:
                m.write16(116, agcmem.cpu_of(18830))
                m.write_raw(2097151, 1067405)
                t_p = 482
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
        if pc == 18832:  # 1172: DCOMP
            nxt = 18833
            try:
                m.write16(116, agcmem.cpu_of(18832))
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
        if pc == 18833:  # 1173: PDDL DMP
            nxt = 18834
            try:
                m.write16(116, agcmem.cpu_of(18834))
                m.write_raw(2097151, 1067409)
                t_p = 488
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
        if pc == 18836:  # 1176: PDDL DMP
            nxt = 18837
            try:
                m.write16(116, agcmem.cpu_of(18837))
                m.write_raw(2097151, 1067412)
                t_p = 484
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
        if pc == 18839:  # 1179: DAD VDEF
            nxt = 18840
            try:
                m.write16(116, agcmem.cpu_of(18839))
                m.write_raw(2097151, 1067415)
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
        if pc == 18840:  # 1180: VSL1
            nxt = 18841
            try:
                m.write16(116, agcmem.cpu_of(18840))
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
        if pc == 18841:  # 1181: STORE  ZNB
            nxt = 18842
            try:
                m.write16(116, agcmem.cpu_of(18841))
                m.write_raw(2097151, 0)
                t_p = 1495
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
        if pc == 18842:  # 1182: VXV VSL1
            nxt = 18843
            try:
                m.write16(116, agcmem.cpu_of(18843))
                m.write_raw(2097151, 1067418)
                t_p = 1483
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
        if pc == 18844:  # 1184: STORE  YNB
            nxt = 18845
            try:
                m.write16(116, agcmem.cpu_of(18844))
                m.write_raw(2097151, 0)
                t_p = 1489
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
        if pc == 18845:  # 1185: RVQ
            nxt = 18846
            try:
                m.write16(116, agcmem.cpu_of(18845))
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
        if pc == 1067383:  # 1147: (DMP)
            nxt = 1067384
            try:
                m.write16(116, agcmem.cpu_of(18809))
                m.write_raw(2097151, 0)
                t_p = 486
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
        if pc == 1067387:  # 1151: (SR1)
            nxt = 1067388
            try:
                m.write16(116, agcmem.cpu_of(18812))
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
        if pc == 1067389:  # 1153: (DMP)
            nxt = 1067390
            try:
                m.write16(116, agcmem.cpu_of(18815))
                m.write_raw(2097151, 0)
                t_p = 486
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
        if pc == 1067392:  # 1156: (VSL1)
            nxt = 1067393
            try:
                m.write16(116, agcmem.cpu_of(18816))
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
        if pc == 1067394:  # 1158: (DMP)
            nxt = 1067395
            try:
                m.write16(116, agcmem.cpu_of(18820))
                m.write_raw(2097151, 0)
                t_p = 480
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
        if pc == 1067401:  # 1165: (DMP)
            nxt = 1067402
            try:
                m.write16(116, agcmem.cpu_of(18827))
                m.write_raw(2097151, 0)
                t_p = 484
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
        if pc == 1067405:  # 1169: (DMP)
            nxt = 1067406
            try:
                m.write16(116, agcmem.cpu_of(18831))
                m.write_raw(2097151, 0)
                t_p = 486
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
        if pc == 1067409:  # 1173: (DMP)
            nxt = 1067410
            try:
                m.write16(116, agcmem.cpu_of(18835))
                m.write_raw(2097151, 0)
                t_p = 478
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
        if pc == 1067412:  # 1176: (DMP)
            nxt = 1067413
            try:
                m.write16(116, agcmem.cpu_of(18838))
                m.write_raw(2097151, 0)
                t_p = nat.work(26, m.read16(80), 45)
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
        if pc == 1067415:  # 1179: (VDEF)
            nxt = 1067416
            try:
                m.write16(116, agcmem.cpu_of(18839))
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
        if pc == 1067418:  # 1182: (VSL1)
            nxt = 1067419
            try:
                m.write16(116, agcmem.cpu_of(18843))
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

def S52_2e_3(m, pc):
    """Colossus237.P51-P53.S52·3"""
    while True:
        if pc == 18846:  # 1879: STQ
            nxt = 18847
            try:
                m.write16(116, agcmem.cpu_of(18847))
                m.write_raw(2097151, 0)
                t_p = 192
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 18848
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18848:  # 1881: STCALL  TDEC1
            nxt = 18849
            try:
                m.write16(116, agcmem.cpu_of(18848))
                m.write_raw(2097151, 1067424)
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
        if pc == 18850:  # 1883: SETPD
            nxt = 18851
            try:
                m.write16(116, agcmem.cpu_of(18851))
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
        if pc == 18852:  # 1885: VLOAD VCOMP
            nxt = 18853
            try:
                m.write16(116, agcmem.cpu_of(18853))
                m.write_raw(2097151, 1067428)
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
        if pc == 18854:  # 1887: UNIT
            nxt = 18855
            try:
                m.write16(116, agcmem.cpu_of(18854))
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
        if pc == 18855:  # 1888: STOVL  ZSMD
            nxt = 18856
            try:
                m.write16(116, agcmem.cpu_of(18855))
                m.write_raw(2097151, 1067431)
                t_p = 210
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
        if pc == 18857:  # 1890: VXV UNIT
            nxt = 18858
            try:
                m.write16(116, agcmem.cpu_of(18858))
                m.write_raw(2097151, 1067433)
                t_p = nat.work(0, m.read16(80), 45)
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
        if pc == 18859:  # 1892: STORE  YSMD
            nxt = 18860
            try:
                m.write16(116, agcmem.cpu_of(18859))
                m.write_raw(2097151, 0)
                t_p = 204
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
        if pc == 18860:  # 1893: VXV UNIT
            nxt = 18861
            try:
                m.write16(116, agcmem.cpu_of(18861))
                m.write_raw(2097151, 1067436)
                t_p = 210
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
        if pc == 18862:  # 1895: STCALL  XSMD
            nxt = 18863
            try:
                m.write16(116, agcmem.cpu_of(18862))
                m.write_raw(2097151, 1067438)
                t_p = 198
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
        if pc == 1067424:  # 1881: (CALL)
            nxt = 1067425
            try:
                m.write16(116, agcmem.cpu_of(18849))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(18850)))
                t_j = 15909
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
        if pc == 1067428:  # 1885: (VCOMP)
            nxt = 1067429
            try:
                m.write16(116, agcmem.cpu_of(18853))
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
        if pc == 1067431:  # 1888: (VLOAD)
            nxt = 1067432
            try:
                m.write16(116, agcmem.cpu_of(18856))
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
        if pc == 1067433:  # 1890: (UNIT)
            nxt = 1067434
            try:
                m.write16(116, agcmem.cpu_of(18858))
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
        if pc == 1067436:  # 1893: (UNIT)
            nxt = 1067437
            try:
                m.write16(116, agcmem.cpu_of(18861))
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
        if pc == 1067438:  # 1895: (CALL)
            nxt = 1067439
            try:
                m.write16(116, agcmem.cpu_of(18863))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(18864)))
                t_p = 192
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

def REDOSAT(m, pc):
    """Colossus237.P11.REDOSAT"""
    while True:
        if pc == 24053:  # 790: LXCH BANKRUPT
            nxt = 24054
            try:
                m.charge(2)
                t_k = m.read16(m.addr(14))
                t_r = m.read16(1)
                m.write16(m.addr(14), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24054:  # 791: EXTEND
            nxt = 24055
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 24055:  # 792: QXCH QRUPT
            nxt = 24056
            try:
                m.charge(2)
                t_k = m.read16(m.addr(10))
                t_r = m.read16(2)
                m.write16(m.addr(10), t_r)
                m.write16(2, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24056:  # 793: CS RCSFLAGS
            nxt = 24057
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(833))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24057:  # 794: MASK BIT3
            nxt = 24058
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2504))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24058:  # 795: ADS RCSFLAGS
            nxt = 24059
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(833)))
                m.write16(0, t_s)
                m.write16(m.addr(833), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24059:  # 796: TC IBNKCALL
            nxt = 24060
            try:
                m.charge(1)
                m.write16(2, 1532)
                nxt = m.jump(m.addr(2459))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24061:  # 798: CAF BIT9
            nxt = 24062
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2498)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24062:  # 799: EXTEND
            nxt = 24063
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 24063:  # 800: WOR CHAN12
            nxt = 24064
            try:
                m.charge(2)
                t_v = ones.or16(m.read16(0), m.chan_read(m.addr(10)))
                m.write16(0, t_v)
                m.chan_write(m.addr(10), t_v)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24064:  # 801: EXTEND
            nxt = 24065
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 24065:  # 802: DCA 2SATSTCK
            nxt = 24066
            try:
                m.charge(3)
                t_h = m.read16(m.addr(1573))
                t_l = m.read16(nat.add(m.addr(1573), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24066:  # 803: DXCH T5LOC
            nxt = 24067
            try:
                m.charge(3)
                t_h = m.read16(m.addr(714))
                t_l = m.read16(nat.add(m.addr(714), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(714), t_a)
                m.write16(nat.add(m.addr(714), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24067:  # 804: CAF 100MST5
            nxt = 24068
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1572)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24068:  # 805: TS TIME5
            nxt = 24069
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(24), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 24070
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24069:  # 806: TCF RESUME
            nxt = 24070
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2706))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CD_2a_TR_2a_G(m, pc):
    """Colossus237.POWERED_FLIGHT_SUBROUTINES.CD*TR*G"""
    while True:
        if pc == 24350:  # 60: EXIT
            nxt = 24351
            try:
                m.write16(116, agcmem.cpu_of(24350))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 24351
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24351:  # 61: TC CD*TR*GS
            nxt = 24352
            try:
                m.charge(1)
                m.write16(2, 1824)
                nxt = m.jump(m.addr(1832))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24352:  # 62: TC INTPRET
            nxt = 24353
            try:
                m.charge(1)
                m.write16(2, 1825)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24353:  # 63: RVQ
            nxt = 24354
            try:
                m.write16(116, agcmem.cpu_of(24353))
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

def TRG_2a_SMNB(m, pc):
    """Colossus237.POWERED_FLIGHT_SUBROUTINES.TRG*SMNB"""
    while True:
        if pc == 24431:  # 181: EXIT
            nxt = 24432
            try:
                m.write16(116, agcmem.cpu_of(24431))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 24432
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24432:  # 182: TC CD*TR*GS
            nxt = 24433
            try:
                m.charge(1)
                m.write16(2, 1905)
                nxt = m.jump(m.addr(1832))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CDU_2a_NBSM(m, pc):
    """Colossus237.POWERED_FLIGHT_SUBROUTINES.CDU*NBSM"""
    while True:
        if pc == 24439:  # 190: EXIT
            nxt = 24440
            try:
                m.write16(116, agcmem.cpu_of(24439))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 24440
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24440:  # 191: TC CDUTRIGS
            nxt = 24441
            try:
                m.charge(1)
                m.write16(2, 1913)
                nxt = m.jump(m.addr(1826))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24441:  # 193: TCF C*MM*N3
            nxt = 24442
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1916))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SMCDURES(m, pc):
    """Colossus237.POWERED_FLIGHT_SUBROUTINES.SMCDURES"""
    while True:
        if pc == 24509:  # 328: DLOAD DMP
            nxt = 24510
            try:
                m.write16(116, agcmem.cpu_of(24510))
                m.write_raw(2097151, 1073085)
                t_p = 1673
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
        if pc == 24512:  # 332: PDDL DMP
            nxt = 24513
            try:
                m.write16(116, agcmem.cpu_of(24513))
                m.write_raw(2097151, 1073088)
                t_p = 1677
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
        if pc == 24515:  # 336: BDSU
            nxt = 24516
            try:
                m.write16(116, agcmem.cpu_of(24515))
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
        if pc == 24516:  # 337: DDV
            nxt = 24517
            try:
                m.write16(116, agcmem.cpu_of(24517))
                m.write_raw(2097151, 0)
                t_p = 486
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
        if pc == 24518:  # 339: STORE  DCDU
            nxt = 24519
            try:
                m.write16(116, agcmem.cpu_of(24518))
                m.write_raw(2097151, 0)
                t_p = 1667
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
        if pc == 24519:  # 341: DMP SL1
            nxt = 24520
            try:
                m.write16(116, agcmem.cpu_of(24520))
                m.write_raw(2097151, 1073095)
                t_p = 480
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
        if pc == 24521:  # 343: BDSU
            nxt = 24522
            try:
                m.write16(116, agcmem.cpu_of(24522))
                m.write_raw(2097151, 0)
                t_p = 1675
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
        if pc == 24523:  # 346: STODL  DCDU +2
            nxt = 24524
            try:
                m.write16(116, agcmem.cpu_of(24523))
                m.write_raw(2097151, 1073099)
                t_p = 1669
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
        if pc == 24525:  # 349: DMP PDDL
            nxt = 24526
            try:
                m.write16(116, agcmem.cpu_of(24526))
                m.write_raw(2097151, 1073101)
                t_p = 478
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
        if pc == 24528:  # 353: DMP DAD
            nxt = 24529
            try:
                m.write16(116, agcmem.cpu_of(24529))
                m.write_raw(2097151, 1073104)
                t_p = 484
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
        if pc == 24530:  # 355: SL1
            nxt = 24531
            try:
                m.write16(116, agcmem.cpu_of(24530))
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
        if pc == 24531:  # 356: STORE  DCDU +4
            nxt = 24532
            try:
                m.write16(116, agcmem.cpu_of(24531))
                m.write_raw(2097151, 0)
                t_p = 1671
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
        if pc == 24532:  # 357: RVQ
            nxt = 24533
            try:
                m.write16(116, agcmem.cpu_of(24532))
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
        if pc == 1073085:  # 328: (DMP)
            nxt = 1073086
            try:
                m.write16(116, agcmem.cpu_of(24511))
                m.write_raw(2097151, 0)
                t_p = 484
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
        if pc == 1073088:  # 332: (DMP)
            nxt = 1073089
            try:
                m.write16(116, agcmem.cpu_of(24514))
                m.write_raw(2097151, 0)
                t_p = 478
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
        if pc == 1073095:  # 341: (SL1)
            nxt = 1073096
            try:
                m.write16(116, agcmem.cpu_of(24520))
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
        if pc == 1073099:  # 346: (DLOAD)
            nxt = 1073100
            try:
                m.write16(116, agcmem.cpu_of(24524))
                m.write_raw(2097151, 0)
                t_p = 1673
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
        if pc == 1073101:  # 349: (PDDL)
            nxt = 1073102
            try:
                m.write16(116, agcmem.cpu_of(24527))
                m.write_raw(2097151, 0)
                t_p = 1677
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
        if pc == 1073104:  # 353: (DAD)
            nxt = 1073105
            try:
                m.write16(116, agcmem.cpu_of(24529))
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
        return pc

def P41CSM(m, pc):
    """Colossus237.P40-P47.P41CSM"""
    while True:
        if pc == 24733:  # 224: TC UPFLAG
            nxt = 24734
            try:
                m.charge(1)
                m.write16(2, 1182)
                nxt = m.jump(m.addr(2845))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24735:  # 227: TC INTPRET
            nxt = 24736
            try:
                m.charge(1)
                m.write16(2, 1184)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24736:  # 228: DLOAD
            nxt = 24737
            try:
                m.write16(116, agcmem.cpu_of(24737))
                m.write_raw(2097151, 0)
                t_p = 27353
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
        if pc == 24738:  # 230: STORE  CSTEER
            nxt = 24739
            try:
                m.write16(116, agcmem.cpu_of(24738))
                m.write_raw(2097151, 0)
                t_p = 1986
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
        if pc == 24739:  # 232: DLOAD BON
            nxt = 24740
            try:
                m.write16(116, agcmem.cpu_of(24740))
                m.write_raw(2097151, 1073315)
                t_p = 24798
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
        if pc == 24743:  # 236: DAD GOTO
            nxt = 24744
            try:
                m.write16(116, agcmem.cpu_of(24744))
                m.write_raw(2097151, 1073319)
                t_p = 24798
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
        if pc == 1073315:  # 232: (BON)
            nxt = 1073316
            try:
                m.write16(116, agcmem.cpu_of(24742))
                m.write_raw(2097151, 0)
                t_w = m.read16(61)
                t_on = ones.eq(ones.and16(t_w, 16384), 16384)
                if t_on:
                    t_j = 24589
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 24743
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1073319:  # 236: (GOTO)
            nxt = 1073320
            try:
                m.write16(116, agcmem.cpu_of(24745))
                m.write_raw(2097151, 0)
                t_j = 24589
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

def GTSCPSS1(m, pc):
    """Colossus237.SYSTEM_TEST_STANDARD_LEAD_INS.GTSCPSS1"""
    while True:
        if pc == 31745:  # 131: TC GTSCPSS
            nxt = 31746
            try:
                m.charge(1)
                m.write16(2, 1026)
                nxt = m.jump(m.addr(1627))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NBPOSPL(m, pc):
    """Colossus237.IMU_CALIBRATION_AND_ALIGNMENT.NBPOSPL"""
    while True:
        if pc == 31775:  # 64: CA DEC17
            nxt = 31776
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2301)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31777:  # 66: CA XNBADR
            nxt = 31778
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1317)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31778:  # 68: TC ZEROING
            nxt = 31779
            try:
                m.charge(1)
                m.write16(2, 1059)
                nxt = m.jump(m.addr(1262))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31779:  # 69: CA HALF
            nxt = 31780
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2493)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31780:  # 70: TS XNB
            nxt = 31781
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(971), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 31782
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31781:  # 71: TC INTPRET
            nxt = 31782
            try:
                m.charge(1)
                m.write16(2, 1062)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31782:  # 72: DLOAD SIN
            nxt = 31783
            try:
                m.write16(116, agcmem.cpu_of(31783))
                m.write_raw(2097151, 1080358)
                t_p = 1280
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
        if pc == 31784:  # 74: STORE  YNB +2
            nxt = 31785
            try:
                m.write16(116, agcmem.cpu_of(31784))
                m.write_raw(2097151, 0)
                t_p = 1491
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
        if pc == 31785:  # 75: STODL  ZNB +4
            nxt = 31786
            try:
                m.write16(116, agcmem.cpu_of(31785))
                m.write_raw(2097151, 1080361)
                t_p = 1499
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
        if pc == 31787:  # 77: COS
            nxt = 31788
            try:
                m.write16(116, agcmem.cpu_of(31787))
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
        if pc == 31788:  # 78: STORE  YNB +4
            nxt = 31789
            try:
                m.write16(116, agcmem.cpu_of(31788))
                m.write_raw(2097151, 0)
                t_p = 1493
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
        if pc == 31789:  # 79: DCOMP
            nxt = 31790
            try:
                m.write16(116, agcmem.cpu_of(31789))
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
        if pc == 31790:  # 80: STORE  ZNB +2
            nxt = 31791
            try:
                m.write16(116, agcmem.cpu_of(31790))
                m.write_raw(2097151, 0)
                t_p = 1497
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
        if pc == 31791:  # 81: EXIT
            nxt = 31792
            try:
                m.write16(116, agcmem.cpu_of(31791))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 31792
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31792:  # 82: TC CHECKMM
            nxt = 31793
            try:
                m.charge(1)
                m.write16(2, 1073)
                nxt = m.jump(m.addr(2731))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31794:  # 84: TCF +2
            nxt = 31795
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1076))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31795:  # 85: TCF SETNBPOS +1
            nxt = 31796
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1819))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31796:  # 86: TC INTPRET
            nxt = 31797
            try:
                m.charge(1)
                m.write16(2, 1077)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31797:  # 87: CALL
            nxt = 31798
            try:
                m.write16(116, agcmem.cpu_of(31798))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(31799)))
                t_j = 24228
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
        if pc == 31799:  # 89: EXIT
            nxt = 31800
            try:
                m.write16(116, agcmem.cpu_of(31799))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 31800
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31800:  # 90: TC BANKCALL
            nxt = 31801
            try:
                m.charge(1)
                m.write16(2, 1081)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31802:  # 92: CAF BIT14
            nxt = 31803
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2493)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31803:  # 93: MASK FLAGWRD3
            nxt = 31804
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(63))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31804:  # 94: EXTEND
            nxt = 31805
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 31805:  # 95: BZF +2
            nxt = 31806
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1087))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31807:  # 97: TC DOWNFLAG
            nxt = 31808
            try:
                m.charge(1)
                m.write16(2, 1088)
                nxt = m.jump(m.addr(2855))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31809:  # 99: TC IMUSTLLG
            nxt = 31810
            try:
                m.charge(1)
                m.write16(2, 1090)
                nxt = m.jump(m.addr(1230))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31810:  # 100: CCS NDXCTR
            nxt = 31811
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(785)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 31814
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 31813
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 31812
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31811:  # 101: TC PIPACHK
            nxt = 31812
            try:
                m.charge(1)
                m.write16(2, 1092)
                nxt = m.jump(m.addr(1113))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31812:  # 102: TC BANKCALL
            nxt = 31813
            try:
                m.charge(1)
                m.write16(2, 1093)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31814:  # 104: TC IMUSTLLG
            nxt = 31815
            try:
                m.charge(1)
                m.write16(2, 1095)
                nxt = m.jump(m.addr(1230))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31815:  # 105: EXTEND
            nxt = 31816
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 31816:  # 106: DCA PERFDLAY
            nxt = 31817
            try:
                m.charge(3)
                t_h = m.read16(m.addr(942))
                t_l = m.read16(nat.add(m.addr(942), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31817:  # 107: TC LONGCALL
            nxt = 31818
            try:
                m.charge(1)
                m.write16(2, 1098)
                nxt = m.jump(m.addr(2713))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31820:  # 111: CA ESTICADR
            nxt = 31821
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1105)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31821:  # 112: TC JOBSLEEP
            nxt = 31822
            try:
                m.charge(1)
                m.write16(2, 1102)
                nxt = m.jump(m.addr(2616))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1080358:  # 72: (SIN)
            nxt = 1080359
            try:
                m.write16(116, agcmem.cpu_of(31783))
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
        if pc == 1080361:  # 75: (DLOAD)
            nxt = 1080362
            try:
                m.write16(116, agcmem.cpu_of(31786))
                m.write_raw(2097151, 0)
                t_p = 1280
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

def RSTGTS1(m, pc):
    """Colossus237.IMU_CALIBRATION_AND_ALIGNMENT.RSTGTS1"""
    while True:
        if pc == 32046:  # 488: INHINT
            nxt = 32047
            try:
                m.charge(1)
                m.effect('interrupts', 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32047:  # 489: CA TIME1
            nxt = 32048
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(21)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32049:  # 491: CAF ZERO
            nxt = 32050
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32050:  # 492: TS PIPAX
            nxt = 32051
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(31), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 32052
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32051:  # 493: TS PIPAY
            nxt = 32052
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(32), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 32053
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32052:  # 494: TS PIPAZ
            nxt = 32053
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(33), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 32054
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32053:  # 495: RELINT
            nxt = 32054
            try:
                m.charge(1)
                m.effect('interrupts', 1)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32054:  # 496: CA 77DECML
            nxt = 32055
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1625)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32056:  # 498: CA ALXXXZ
            nxt = 32057
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1626)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32057:  # 499: TC ZEROING
            nxt = 32058
            try:
                m.charge(1)
                m.write16(2, 1338)
                nxt = m.jump(m.addr(1262))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32058:  # 500: TC INTPRET
            nxt = 32059
            try:
                m.charge(1)
                m.write16(2, 1339)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32059:  # 501: SLOAD
            nxt = 32060
            try:
                m.write16(116, agcmem.cpu_of(32060))
                m.write_raw(2097151, 0)
                t_p = 32330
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
        if pc == 32067:  # 509: EXIT
            nxt = 32068
            try:
                m.write16(116, agcmem.cpu_of(32067))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 32068
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32068:  # 511: CCS GEOCOMP1
            nxt = 32069
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(931)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 32072
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 32071
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 32070
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32069:  # 512: TC +2
            nxt = 32070
            try:
                m.charge(1)
                m.write16(2, 1350)
                nxt = m.jump(m.addr(1351))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32070:  # 513: TC SLEEPIE +1
            nxt = 32071
            try:
                m.charge(1)
                m.write16(2, 1351)
                nxt = m.jump(m.addr(1363))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32071:  # 514: TC INTPRET
            nxt = 32072
            try:
                m.charge(1)
                m.write16(2, 1352)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32072:  # 515: CALL
            nxt = 32073
            try:
                m.write16(116, agcmem.cpu_of(32073))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(32074)))
                t_j = 30720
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
        if pc == 32074:  # 517: EXIT
            nxt = 32075
            try:
                m.write16(116, agcmem.cpu_of(32074))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 32075
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32075:  # 518: CA LENGTHOT
            nxt = 32076
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(778)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32077:  # 521: TC NEWMODEX
            nxt = 32078
            try:
                m.charge(1)
                m.write16(2, 1358)
                nxt = m.jump(m.addr(2723))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32079:  # 523: TC BANKCALL
            nxt = 32080
            try:
                m.charge(1)
                m.write16(2, 1360)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32081:  # 526: TC ANNNNNN
            nxt = 32082
            try:
                m.charge(1)
                m.write16(2, 1362)
                nxt = m.jump(m.addr(1791))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1080637:  # 503: (VLOAD)
            nxt = 1080638
            try:
                m.write16(116, agcmem.cpu_of(32062))
                m.write_raw(2097151, 0)
                t_p = 32339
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
        if pc == 1080639:  # 505: (VLOAD)
            nxt = 1080640
            try:
                m.write16(116, agcmem.cpu_of(32064))
                m.write_raw(2097151, 0)
                t_p = 32330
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

def RSTGTS1_40_pbiasx(m, pc):
    """Colossus237.IMU_CALIBRATION_AND_ALIGNMENT.RSTGTS1@pbiasx"""
    while True:
        if pc == 32061:  # 503: STOVL  GCOMPSW -1
            nxt = 32062
            try:
                m.write16(116, agcmem.cpu_of(32061))
                m.write_raw(2097151, 1080637)
                t_p = 830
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
        if pc == 32065:  # 507: STORE  GCOMP
            nxt = 32066
            try:
                m.write16(116, agcmem.cpu_of(32065))
                m.write_raw(2097151, 0)
                t_p = 825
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

def GTSCPSS(m, pc):
    """Colossus237.IMU_CALIBRATION_AND_ALIGNMENT.GTSCPSS"""
    while True:
        if pc == 32347:  # 856: CAF ONE
            nxt = 32348
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32348:  # 857: TS GEOCOMP1
            nxt = 32349
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(931), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 32350
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32349:  # 859: CA 1/PIPAGT
            nxt = 32350
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1813)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32350:  # 860: TS 1/PIPADT
            nxt = 32351
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(572), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 32352
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SETNBPOS(m, pc):
    """Colossus237.IMU_CALIBRATION_AND_ALIGNMENT.SETNBPOS"""
    while True:
        if pc == 32538:  # 1089: TC NBPOSPL
            nxt = 32539
            try:
                m.charge(1)
                m.write16(2, 1819)
                nxt = m.jump(m.addr(1055))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32539:  # 1090: TC BANKCALL
            nxt = 32540
            try:
                m.charge(1)
                m.write16(2, 1820)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CONTIN33(m, pc):
    """Colossus237.IMU_CALIBRATION_AND_ALIGNMENT.CONTIN33"""
    while True:
        if pc == 32601:  # 1164: CA ONE
            nxt = 32602
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32602:  # 1165: TS STARCODE
            nxt = 32603
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(477), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 32604
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32603:  # 1166: CA ZERO
            nxt = 32604
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32604:  # 1167: TC TARGDRVE
            nxt = 32605
            try:
                m.charge(1)
                m.write16(2, 1885)
                nxt = m.jump(m.addr(1942))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32605:  # 1168: TC INTPRET
            nxt = 32606
            try:
                m.charge(1)
                m.write16(2, 1886)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32606:  # 1169: CALL
            nxt = 32607
            try:
                m.write16(116, agcmem.cpu_of(32607))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(32608)))
                t_j = 32570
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

def NEXBNKSS(m, pc):
    """Colossus237.IMU_CALIBRATION_AND_ALIGNMENT.NEXBNKSS"""
    while True:
        if pc == 32623:  # 1189: CAF TWO
            nxt = 32624
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2505)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32624:  # 1190: TS STARCODE
            nxt = 32625
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(477), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 32626
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32625:  # 1191: CAF SIX
            nxt = 32626
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(3209)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32626:  # 1192: TC TARGDRVE
            nxt = 32627
            try:
                m.charge(1)
                m.write16(2, 1907)
                nxt = m.jump(m.addr(1942))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32627:  # 1193: TC INTPRET
            nxt = 32628
            try:
                m.charge(1)
                m.write16(2, 1908)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32628:  # 1194: CALL
            nxt = 32629
            try:
                m.write16(116, agcmem.cpu_of(32629))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(32630)))
                t_j = 32723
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
        if pc == 32630:  # 1196: STOVL  12D
            nxt = 32631
            try:
                m.write16(116, agcmem.cpu_of(32630))
                m.write_raw(2097151, 1081206)
                t_p = nat.work(12, m.read16(80), 45)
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
        if pc == 32632:  # 1198: STCALL  06D
            nxt = 32633
            try:
                m.write16(116, agcmem.cpu_of(32632))
                m.write_raw(2097151, 1081208)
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
        if pc == 32634:  # 1200: CALL
            nxt = 32635
            try:
                m.write16(116, agcmem.cpu_of(32635))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(32636)))
                t_j = 24160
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
        if pc == 32636:  # 1202: EXIT
            nxt = 32637
            try:
                m.write16(116, agcmem.cpu_of(32636))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 32637
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1081206:  # 1196: (VLOAD)
            nxt = 1081207
            try:
                m.write16(116, agcmem.cpu_of(32631))
                m.write_raw(2097151, 0)
                t_p = 1291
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
        if pc == 1081208:  # 1198: (CALL)
            nxt = 1081209
            try:
                m.write16(116, agcmem.cpu_of(32633))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(32634)))
                t_j = 24284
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

def MATRXJOB(m, pc):
    """Colossus237.P11.MATRXJOB"""
    while True:
        if pc == 32855:  # 251: TC INTPRET
            nxt = 32856
            try:
                m.charge(1)
                m.write16(2, 1112)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32859:  # 255: DLOAD PDDL
            nxt = 32860
            try:
                m.write16(116, agcmem.cpu_of(32860))
                m.write_raw(2097151, 1081435)
                t_p = 698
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
        if pc == 32862:  # 258: PDDL VDEF
            nxt = 32863
            try:
                m.write16(116, agcmem.cpu_of(32863))
                m.write_raw(2097151, 1081438)
                t_p = 1282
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
        if pc == 32866:  # 262: CLEAR CALL
            nxt = 32867
            try:
                m.write16(116, agcmem.cpu_of(32867))
                m.write_raw(2097151, 1081442)
                t_w = m.read16(61)
                t_on = ones.eq(ones.and16(t_w, 4096), 4096)
                m.write16(61, ones.and16(t_w, 61439))
                nxt = 1081442
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32869:  # 266: STCALL  RN1
            nxt = 32870
            try:
                m.write16(116, agcmem.cpu_of(32869))
                m.write_raw(2097151, 1081445)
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
        if pc == 32871:  # 268: UNIT
            nxt = 32872
            try:
                m.write16(116, agcmem.cpu_of(32871))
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
        if pc == 32874:  # 271: VXV VXSC
            nxt = 32875
            try:
                m.write16(116, agcmem.cpu_of(32875))
                m.write_raw(2097151, 1081450)
                t_p = 971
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
        if pc == 32877:  # 275: VSL4
            nxt = 32878
            try:
                m.write16(116, agcmem.cpu_of(32877))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(52))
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
        if pc == 32878:  # 276: STOVL  VN1
            nxt = 32879
            try:
                m.write16(116, agcmem.cpu_of(32878))
                m.write_raw(2097151, 1081454)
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
        if pc == 32880:  # 278: VXV UNIT
            nxt = 32881
            try:
                m.write16(116, agcmem.cpu_of(32881))
                m.write_raw(2097151, 1081456)
                t_p = 971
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
        if pc == 32882:  # 280: PUSH VXV
            nxt = 32883
            try:
                m.write16(116, agcmem.cpu_of(32882))
                m.write_raw(2097151, 1081458)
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
        if pc == 32884:  # 282: UNIT PDDL
            nxt = 32885
            try:
                m.write16(116, agcmem.cpu_of(32884))
                m.write_raw(2097151, 1081460)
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
        if pc == 32886:  # 284: COS VXSC
            nxt = 32887
            try:
                m.write16(116, agcmem.cpu_of(32886))
                m.write_raw(2097151, 1081462)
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
        if pc == 32887:  # 285: STADR
            nxt = 32888
            try:
                m.write16(116, agcmem.cpu_of(32887))
                m.write_raw(2097151, 0)
                nxt = 32888
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32890:  # 288: SIN VXSC
            nxt = 32891
            try:
                m.write16(116, agcmem.cpu_of(32890))
                m.write_raw(2097151, 1081466)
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
        if pc == 32891:  # 289: VAD UNIT
            nxt = 32892
            try:
                m.write16(116, agcmem.cpu_of(32892))
                m.write_raw(2097151, 1081467)
                t_p = 989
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
        if pc == 32894:  # 293: VXV UNIT
            nxt = 32895
            try:
                m.write16(116, agcmem.cpu_of(32895))
                m.write_raw(2097151, 1081470)
                t_p = 1001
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
        if pc == 32896:  # 295: VCOMP
            nxt = 32897
            try:
                m.write16(116, agcmem.cpu_of(32896))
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
        if pc == 32898:  # 297: DLOAD DSU
            nxt = 32899
            try:
                m.write16(116, agcmem.cpu_of(32899))
                m.write_raw(2097151, 1081474)
                t_p = 27351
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
        if pc == 32901:  # 300: DAD PDDL
            nxt = 32902
            try:
                m.write16(116, agcmem.cpu_of(32902))
                m.write_raw(2097151, 1081477)
                t_p = 1280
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
        if pc == 32904:  # 303: SIGN STADR
            nxt = 32905
            try:
                m.write16(116, agcmem.cpu_of(32904))
                m.write_raw(2097151, 1081480)
                t_n = 2
                m.write16(118, nat.sub(m.read16(118), t_n))
                t_p = m.read16(118)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                t_j = 3988
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32906:  # 305: SET EXIT
            nxt = 32907
            try:
                m.write16(116, agcmem.cpu_of(32907))
                m.write_raw(2097151, 1081482)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 4096), 4096)
                m.write16(63, ones.or16(t_w, 4096))
                nxt = 1081482
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32908:  # 308: TC PHASCHNG
            nxt = 32909
            try:
                m.charge(1)
                m.write16(2, 1165)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32910:  # 311: EXTEND
            nxt = 32911
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 32911:  # 312: DCA P11SCADR
            nxt = 32912
            try:
                m.charge(3)
                t_h = m.read16(m.addr(1217))
                t_l = m.read16(nat.add(m.addr(1217), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32913:  # 315: CA PRIO31
            nxt = 32914
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(4021)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32915:  # 319: CA EBANK6
            nxt = 32916
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2538)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32916:  # 320: TS EBANK
            nxt = 32917
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(3), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 32918
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32917:  # 322: INHINT
            nxt = 32918
            try:
                m.charge(1)
                m.effect('interrupts', 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32918:  # 323: CS ZERO
            nxt = 32919
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2508))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32920:  # 326: CS TIME1
            nxt = 32921
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(21))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32921:  # 327: AD 2SECS
            nxt = 32922
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2525))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32922:  # 329: CCS A
            nxt = 32923
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 32926
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 32925
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 32924
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32923:  # 330: TCF +3
            nxt = 32924
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1182))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32924:  # 331: TCF +2
            nxt = 32925
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1182))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32925:  # 332: CA ZERO
            nxt = 32926
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32926:  # 333: AD ONE
            nxt = 32927
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32927:  # 335: TC WAITLIST
            nxt = 32928
            try:
                m.charge(1)
                m.write16(2, 1184)
                nxt = m.jump(m.addr(2656))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32930:  # 338: TC 2PHSCHNG
            nxt = 32931
            try:
                m.charge(1)
                m.write16(2, 1187)
                nxt = m.jump(m.addr(2737))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32933:  # 342: TC POSTJUMP
            nxt = 32934
            try:
                m.charge(1)
                m.write16(2, 1190)
                nxt = m.jump(m.addr(2428))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1081435:  # 255: (PDDL)
            nxt = 1081436
            try:
                m.write16(116, agcmem.cpu_of(32861))
                m.write_raw(2097151, 0)
                t_p = 691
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
        if pc == 1081438:  # 258: (VDEF)
            nxt = 1081439
            try:
                m.write16(116, agcmem.cpu_of(32863))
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
        if pc == 1081440:  # 260: (DLOAD)
            nxt = 1081441
            try:
                m.write16(116, agcmem.cpu_of(32865))
                m.write_raw(2097151, 0)
                t_p = 27353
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
        if pc == 1081442:  # 262: (CALL)
            nxt = 1081443
            try:
                m.write16(116, agcmem.cpu_of(32868))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(32869)))
                t_j = 15611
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
        if pc == 1081445:  # 266: (CALL)
            nxt = 1081446
            try:
                m.write16(116, agcmem.cpu_of(32870))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(32871)))
                t_j = 36528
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
        if pc == 1081448:  # 269: (VLOAD)
            nxt = 1081449
            try:
                m.write16(116, agcmem.cpu_of(32873))
                m.write_raw(2097151, 0)
                t_p = 665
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
        if pc == 1081450:  # 271: (VXSC)
            nxt = 1081451
            try:
                m.write16(116, agcmem.cpu_of(32876))
                m.write_raw(2097151, 0)
                t_p = 32959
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
        if pc == 1081454:  # 276: (VLOAD)
            nxt = 1081455
            try:
                m.write16(116, agcmem.cpu_of(32879))
                m.write_raw(2097151, 0)
                t_p = 1001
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
        if pc == 1081456:  # 278: (UNIT)
            nxt = 1081457
            try:
                m.write16(116, agcmem.cpu_of(32881))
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
        if pc == 1081458:  # 280: (VXV)
            nxt = 1081459
            try:
                m.write16(116, agcmem.cpu_of(32883))
                m.write_raw(2097151, 0)
                t_p = 1001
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
        if pc == 1081460:  # 282: (PDDL)
            nxt = 1081461
            try:
                m.write16(116, agcmem.cpu_of(32885))
                m.write_raw(2097151, 0)
                t_p = 1435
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
        if pc == 1081462:  # 284: (VXSC)
            nxt = 1081463
            try:
                m.write16(116, agcmem.cpu_of(32886))
                m.write_raw(2097151, 0)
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
        if pc == 1081464:  # 286: (DLOAD)
            nxt = 1081465
            try:
                m.write16(116, agcmem.cpu_of(32889))
                m.write_raw(2097151, 0)
                t_p = 1435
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
        if pc == 1081466:  # 288: (VXSC)
            nxt = 1081467
            try:
                m.write16(116, agcmem.cpu_of(32890))
                m.write_raw(2097151, 0)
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
        if pc == 1081467:  # 289: (UNIT)
            nxt = 1081468
            try:
                m.write16(116, agcmem.cpu_of(32892))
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
        if pc == 1081470:  # 293: (UNIT)
            nxt = 1081471
            try:
                m.write16(116, agcmem.cpu_of(32895))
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
        if pc == 1081474:  # 297: (DSU)
            nxt = 1081475
            try:
                m.write16(116, agcmem.cpu_of(32900))
                m.write_raw(2097151, 0)
                t_p = 1435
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
        if pc == 1081477:  # 300: (PDDL)
            nxt = 1081478
            try:
                m.write16(116, agcmem.cpu_of(32903))
                m.write_raw(2097151, 0)
                t_p = 1728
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
        if pc == 1081480:  # 303: (STADR)
            nxt = 1081481
            try:
                m.write16(116, agcmem.cpu_of(32904))
                m.write_raw(2097151, 0)
                nxt = 32905
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1081482:  # 305: (EXIT)
            nxt = 1081483
            try:
                m.write16(116, agcmem.cpu_of(32907))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 32908
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def MATRXJOB_40_refsmmat(m, pc):
    """Colossus237.P11.MATRXJOB@refsmmat"""
    while True:
        if pc == 32872:  # 269: STOVL  REFSMMAT +12D
            nxt = 32873
            try:
                m.write16(116, agcmem.cpu_of(32872))
                m.write_raw(2097151, 1081448)
                t_p = 1001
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
        if pc == 32888:  # 286: STODL  REFSMMAT
            nxt = 32889
            try:
                m.write16(116, agcmem.cpu_of(32888))
                m.write_raw(2097151, 1081464)
                t_p = 989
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
        if pc == 32893:  # 291: STORE  REFSMMAT
            nxt = 32894
            try:
                m.write16(116, agcmem.cpu_of(32893))
                m.write_raw(2097151, 0)
                t_p = 989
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
        if pc == 32897:  # 296: STORE  REFSMMAT +6
            nxt = 32898
            try:
                m.write16(116, agcmem.cpu_of(32897))
                m.write_raw(2097151, 0)
                t_p = 995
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

def MATRXJOB_40_1_5f_pipadt(m, pc):
    """Colossus237.P11.MATRXJOB@1_pipadt"""
    while True:
        if pc == 32914:  # 316: TS 1/PIPADT
            nxt = 32915
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(572), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 32916
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def REP11(m, pc):
    """Colossus237.P11.REP11"""
    while True:
        if pc == 32935:  # 347: INHINT
            nxt = 32936
            try:
                m.charge(1)
                m.effect('interrupts', 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32936:  # 348: CCS PHASE5
            nxt = 32937
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(499)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 32940
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 32939
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 32938
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32937:  # 349: TC ENDOFJOB
            nxt = 32938
            try:
                m.charge(1)
                m.write16(2, 1194)
                nxt = m.jump(m.addr(2634))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32938:  # 351: CCS LIFTTEMP
            nxt = 32939
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(693)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 32942
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 32941
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 32940
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32939:  # 352: TCF +4
            nxt = 32940
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1199))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32940:  # 353: TCF +3
            nxt = 32941
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1199))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32941:  # 354: TCF +2
            nxt = 32942
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1199))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32942:  # 355: TCF P11+7
            nxt = 32943
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1035))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32943:  # 357: CS TLIFTOFF
            nxt = 32944
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(734))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32944:  # 358: EXTEND
            nxt = 32945
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 32945:  # 359: BZMF ENDREP11
            nxt = 32946
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1207))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32946:  # 361: CCS TIME2
            nxt = 32947
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(20)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 32950
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 32949
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 32948
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32947:  # 362: TCF REP11A -5
            nxt = 32948
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1041))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32948:  # 364: EXTEND
            nxt = 32949
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 32949:  # 365: DCA LIFTTEMP
            nxt = 32950
            try:
                m.charge(3)
                t_h = m.read16(m.addr(693))
                t_l = m.read16(nat.add(m.addr(693), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32950:  # 366: TCF REP11A-2
            nxt = 32951
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1044))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ENDREP11(m, pc):
    """Colossus237.P11.ENDREP11"""
    while True:
        if pc == 32951:  # 368: EXTEND
            nxt = 32952
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 32952:  # 369: DCA REP11SA
            nxt = 32953
            try:
                m.charge(3)
                t_h = m.read16(m.addr(1212))
                t_l = m.read16(nat.add(m.addr(1212), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32953:  # 370: TCF REP11A-1
            nxt = 32954
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1045))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def VHHDOT(m, pc):
    """Colossus237.P11.VHHDOT"""
    while True:
        if pc == 32963:  # 388: TC INTPRET
            nxt = 32964
            try:
                m.charge(1)
                m.write16(2, 1220)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32964:  # 389: CALL
            nxt = 32965
            try:
                m.write16(116, agcmem.cpu_of(32965))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(32966)))
                t_j = 33054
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
        if pc == 32966:  # 391: EXIT
            nxt = 32967
            try:
                m.write16(116, agcmem.cpu_of(32966))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 32967
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32967:  # 392: CAF V06N62
            nxt = 32968
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1353)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32968:  # 393: TC BANKCALL
            nxt = 32969
            try:
                m.charge(1)
                m.write16(2, 1225)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32970:  # 395: TC BANKCALL
            nxt = 32971
            try:
                m.charge(1)
                m.write16(2, 1227)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ATERJOB(m, pc):
    """Colossus237.P11.ATERJOB"""
    while True:
        if pc == 32982:  # 461: CAE TIME2
            nxt = 32983
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(20)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32983:  # 462: EXTEND
            nxt = 32984
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 32984:  # 463: BZMF +2
            nxt = 32985
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1242))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32985:  # 464: TCF SATCLEAR
            nxt = 32986
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1300))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32986:  # 465: CAE FLAGWRD6
            nxt = 32987
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(66)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32987:  # 466: MASK OCT60000
            nxt = 32988
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2117))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32988:  # 467: EXTEND
            nxt = 32989
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 32989:  # 468: BZF ATTDISP
            nxt = 32990
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1247))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32990:  # 469: TC ATERSET
            nxt = 32991
            try:
                m.charge(1)
                m.write16(2, 1247)
                nxt = m.jump(m.addr(1296))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ATTDISP(m, pc):
    """Colossus237.P11.ATTDISP"""
    while True:
        if pc == 32991:  # 470: CS RPSTART
            nxt = 32992
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(962))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32992:  # 471: AD TIME1
            nxt = 32993
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(21))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32993:  # 473: EXTEND
            nxt = 32994
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 32994:  # 474: BZMF NOPOLY
            nxt = 32995
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1348))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32995:  # 475: TS MPAC
            nxt = 32996
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(108), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 32997
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32996:  # 476: TS SPOLYARG
            nxt = 32997
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(967), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 32998
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32997:  # 477: AD POLYSTOP
            nxt = 32998
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(963))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32998:  # 478: EXTEND
            nxt = 32999
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 32999:  # 479: BZMF +2
            nxt = 33000
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1257))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33000:  # 480: TCF SATOUT
            nxt = 33001
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1294))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33001:  # 481: CAE POLYNUM
            nxt = 33002
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(945)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33002:  # 482: TS L
            nxt = 33003
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 33004
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33003:  # 483: CAF COEFPOLY
            nxt = 33004
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1352)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33004:  # 484: TC POWRSERS
            nxt = 33005
            try:
                m.charge(1)
                m.write16(2, 1261)
                nxt = m.jump(m.addr(3700))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33005:  # 500: CA ZERO
            nxt = 33006
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33006:  # 501: TS MODE
            nxt = 33007
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(115), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 33008
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33007:  # 502: TC INTPRET
            nxt = 33008
            try:
                m.charge(1)
                m.write16(2, 1264)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33008:  # 503: SETPD SL
            nxt = 33009
            try:
                m.write16(116, agcmem.cpu_of(33009))
                m.write_raw(2097151, 1081584)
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
        if pc == 33011:  # 506: PUSH
            nxt = 33012
            try:
                m.write16(116, agcmem.cpu_of(33011))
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
        if pc == 33012:  # 508: GOTO
            nxt = 33013
            try:
                m.write16(116, agcmem.cpu_of(33013))
                m.write_raw(2097151, 0)
                t_j = 35907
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
        if pc == 1081584:  # 503: (SL)
            nxt = 1081585
            try:
                m.write16(116, agcmem.cpu_of(33010))
                m.write_raw(2097151, 0)
                m.write16(78, ones.ext16(1157))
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

def ATTDISP2(m, pc):
    """Colossus237.P11.ATTDISP2"""
    while True:
        if pc == 33014:  # 604: STODL  16D
            nxt = 33015
            try:
                m.write16(116, agcmem.cpu_of(33014))
                m.write_raw(2097151, 1081590)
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
        if pc == 33016:  # 606: DMP PUSH
            nxt = 33017
            try:
                m.write16(116, agcmem.cpu_of(33017))
                m.write_raw(2097151, 1081592)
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
        if pc == 33018:  # 608: DMP SL1
            nxt = 33019
            try:
                m.write16(116, agcmem.cpu_of(33019))
                m.write_raw(2097151, 1081594)
                t_p = 488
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
        if pc == 33020:  # 610: PDDL DMP
            nxt = 33021
            try:
                m.write16(116, agcmem.cpu_of(33021))
                m.write_raw(2097151, 1081596)
                t_p = 482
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
        if pc == 33023:  # 613: DAD SL1
            nxt = 33024
            try:
                m.write16(116, agcmem.cpu_of(33023))
                m.write_raw(2097151, 1081599)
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
        if pc == 33024:  # 614: STADR
            nxt = 33025
            try:
                m.write16(116, agcmem.cpu_of(33024))
                m.write_raw(2097151, 0)
                nxt = 33025
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33025:  # 615: STODL  17D
            nxt = 33026
            try:
                m.write16(116, agcmem.cpu_of(33025))
                m.write_raw(2097151, 1081601)
                t_p = nat.work(17, m.read16(80), 45)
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
        if pc == 33026:  # 616: DMP SL1
            nxt = 33027
            try:
                m.write16(116, agcmem.cpu_of(33027))
                m.write_raw(2097151, 1081602)
                t_p = 482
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
        if pc == 33028:  # 618: PDDL DMP
            nxt = 33029
            try:
                m.write16(116, agcmem.cpu_of(33029))
                m.write_raw(2097151, 1081604)
                t_p = 488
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
        if pc == 33031:  # 621: DSU SL1
            nxt = 33032
            try:
                m.write16(116, agcmem.cpu_of(33031))
                m.write_raw(2097151, 1081607)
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
        if pc == 33032:  # 622: STADR
            nxt = 33033
            try:
                m.write16(116, agcmem.cpu_of(33032))
                m.write_raw(2097151, 0)
                nxt = 33033
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33033:  # 623: STORE  18D
            nxt = 33034
            try:
                m.write16(116, agcmem.cpu_of(33033))
                m.write_raw(2097151, 0)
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
        if pc == 33034:  # 624: TLOAD
            nxt = 33035
            try:
                m.write16(116, agcmem.cpu_of(33035))
                m.write_raw(2097151, 0)
                t_p = nat.work(16, m.read16(80), 45)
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
        if pc == 33037:  # 628: EXIT
            nxt = 33038
            try:
                m.write16(116, agcmem.cpu_of(33037))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 33038
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1081590:  # 604: (DLOAD)
            nxt = 1081591
            try:
                m.write16(116, agcmem.cpu_of(33015))
                m.write_raw(2097151, 0)
                t_p = 486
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
        if pc == 1081592:  # 606: (PUSH)
            nxt = 1081593
            try:
                m.write16(116, agcmem.cpu_of(33017))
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
        if pc == 1081594:  # 608: (SL1)
            nxt = 1081595
            try:
                m.write16(116, agcmem.cpu_of(33019))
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
        if pc == 1081596:  # 610: (DMP)
            nxt = 1081597
            try:
                m.write16(116, agcmem.cpu_of(33022))
                m.write_raw(2097151, 0)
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
        if pc == 1081599:  # 613: (SL1)
            nxt = 1081600
            try:
                m.write16(116, agcmem.cpu_of(33023))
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
        if pc == 1081601:  # 615: (DLOAD)
            nxt = 1081602
            try:
                m.write16(116, agcmem.cpu_of(33025))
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
        if pc == 1081602:  # 616: (SL1)
            nxt = 1081603
            try:
                m.write16(116, agcmem.cpu_of(33027))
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
        if pc == 1081604:  # 618: (DMP)
            nxt = 1081605
            try:
                m.write16(116, agcmem.cpu_of(33030))
                m.write_raw(2097151, 0)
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
        if pc == 1081607:  # 621: (SL1)
            nxt = 1081608
            try:
                m.write16(116, agcmem.cpu_of(33031))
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

def SATOUT(m, pc):
    """Colossus237.P11.SATOUT"""
    while True:
        if pc == 33038:  # 632: TC BANKCALL
            nxt = 33039
            try:
                m.charge(1)
                m.write16(2, 1295)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ATERSET(m, pc):
    """Colossus237.P11.ATERSET"""
    while True:
        if pc == 33040:  # 634: CAF OCT31
            nxt = 33041
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2123)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33041:  # 635: TC BANKCALL
            nxt = 33042
            try:
                m.charge(1)
                m.write16(2, 1298)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33043:  # 637: TC ATERJOB
            nxt = 33044
            try:
                m.charge(1)
                m.write16(2, 1300)
                nxt = m.jump(m.addr(1238))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def S11_2e_1(m, pc):
    """Colossus237.P11.S11·1"""
    while True:
        if pc == 33054:  # 650: VLOAD ABVAL
            nxt = 33055
            try:
                m.write16(116, agcmem.cpu_of(33055))
                m.write_raw(2097151, 1081630)
                t_p = 638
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
        if pc == 33056:  # 652: STOVL  VMAGI
            nxt = 33057
            try:
                m.write16(116, agcmem.cpu_of(33056))
                m.write_raw(2097151, 1081632)
                t_p = 2002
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
        if pc == 33058:  # 654: ABVAL DSU
            nxt = 33059
            try:
                m.write16(116, agcmem.cpu_of(33058))
                m.write_raw(2097151, 1081634)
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
        if pc == 33060:  # 656: STOVL  ALTI
            nxt = 33061
            try:
                m.write16(116, agcmem.cpu_of(33060))
                m.write_raw(2097151, 1081636)
                t_p = 2012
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
        if pc == 33062:  # 658: UNIT DOT
            nxt = 33063
            try:
                m.write16(116, agcmem.cpu_of(33062))
                m.write_raw(2097151, 1081638)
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
        if pc == 33064:  # 660: SL1
            nxt = 33065
            try:
                m.write16(116, agcmem.cpu_of(33064))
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
        if pc == 33065:  # 661: STORE  HDOT
            nxt = 33066
            try:
                m.write16(116, agcmem.cpu_of(33065))
                m.write_raw(2097151, 0)
                t_p = 2014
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
        if pc == 33066:  # 662: RVQ
            nxt = 33067
            try:
                m.write16(116, agcmem.cpu_of(33066))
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
        if pc == 1081630:  # 650: (ABVAL)
            nxt = 1081631
            try:
                m.write16(116, agcmem.cpu_of(33055))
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
        if pc == 1081632:  # 652: (VLOAD)
            nxt = 1081633
            try:
                m.write16(116, agcmem.cpu_of(33057))
                m.write_raw(2097151, 0)
                t_p = 632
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
        if pc == 1081634:  # 654: (DSU)
            nxt = 1081635
            try:
                m.write16(116, agcmem.cpu_of(33059))
                m.write_raw(2097151, 0)
                t_p = 23240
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
        if pc == 1081636:  # 656: (VLOAD)
            nxt = 1081637
            try:
                m.write16(116, agcmem.cpu_of(33061))
                m.write_raw(2097151, 0)
                t_p = 632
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
        if pc == 1081638:  # 658: (DOT)
            nxt = 1081639
            try:
                m.write16(116, agcmem.cpu_of(33063))
                m.write_raw(2097151, 0)
                t_p = 638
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
        return pc

def RLTST(m, pc):
    """Colossus237.P11.RLTST"""
    while True:
        if pc == 33083:  # 680: CA MPAC
            nxt = 33084
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(108)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33084:  # 681: EXTEND
            nxt = 33085
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 33085:  # 682: MP SATRLRT +1
            nxt = 33086
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(961)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33086:  # 683: EXTEND
            nxt = 33087
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 33087:  # 684: BZMF DANZIG
            nxt = 33088
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(3096))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33088:  # 685: EXTEND
            nxt = 33089
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 33089:  # 686: DCA MBDYTCTL +2
            nxt = 33090
            try:
                m.charge(3)
                t_h = m.read16(m.addr(1906))
                t_l = m.read16(nat.add(m.addr(1906), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33090:  # 687: DXCH MPAC
            nxt = 33091
            try:
                m.charge(3)
                t_h = m.read16(m.addr(108))
                t_l = m.read16(nat.add(m.addr(108), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(108), t_a)
                m.write16(nat.add(m.addr(108), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33091:  # 688: TC DANZIG
            nxt = 33092
            try:
                m.charge(1)
                m.write16(2, 1348)
                nxt = m.jump(m.addr(3096))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NOPOLY(m, pc):
    """Colossus237.P11.NOPOLY"""
    while True:
        if pc == 33092:  # 689: TC INTPRET
            nxt = 33093
            try:
                m.charge(1)
                m.write16(2, 1349)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33093:  # 690: SETPD GOTO
            nxt = 33094
            try:
                m.write16(116, agcmem.cpu_of(33094))
                m.write_raw(2097151, 1081669)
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
        if pc == 1081669:  # 690: (GOTO)
            nxt = 1081670
            try:
                m.write16(116, agcmem.cpu_of(33095))
                m.write_raw(2097151, 0)
                t_j = 35953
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

def ATTDISP1(m, pc):
    """Colossus237.P11.ATTDISP1"""
    while True:
        if pc == 35907:  # 518: COS DCOMP
            nxt = 35908
            try:
                m.write16(116, agcmem.cpu_of(35907))
                m.write_raw(2097151, 1084483)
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
        if pc == 35908:  # 519: STODL  14D
            nxt = 35909
            try:
                m.write16(116, agcmem.cpu_of(35908))
                m.write_raw(2097151, 1084484)
                t_p = nat.work(14, m.read16(80), 45)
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
        if pc == 35909:  # 520: SIN
            nxt = 35910
            try:
                m.write16(116, agcmem.cpu_of(35909))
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
        if pc == 35910:  # 521: STODL  10D
            nxt = 35911
            try:
                m.write16(116, agcmem.cpu_of(35910))
                m.write_raw(2097151, 1084486)
                t_p = nat.work(10, m.read16(80), 45)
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
        if pc == 35912:  # 524: STORE  12D
            nxt = 35913
            try:
                m.write16(116, agcmem.cpu_of(35912))
                m.write_raw(2097151, 0)
                t_p = nat.work(12, m.read16(80), 45)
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
        if pc == 35913:  # 527: SLOAD DMP
            nxt = 35914
            try:
                m.write16(116, agcmem.cpu_of(35914))
                m.write_raw(2097151, 1084489)
                t_p = 1735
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
        if pc == 35916:  # 530: SL DSU
            nxt = 35917
            try:
                m.write16(116, agcmem.cpu_of(35917))
                m.write_raw(2097151, 1084492)
                m.write16(78, ones.ext16(1166))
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
        if pc == 35919:  # 533: DAD DSU
            nxt = 35920
            try:
                m.write16(116, agcmem.cpu_of(35920))
                m.write_raw(2097151, 1084495)
                t_p = 1435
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
        if pc == 35922:  # 536: RTB
            nxt = 35923
            try:
                m.write16(116, agcmem.cpu_of(35923))
                m.write_raw(2097151, 0)
                m.write16(116, agcmem.cpu_of(35923))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 33083
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084483:  # 518: (DCOMP)
            nxt = 1084484
            try:
                m.write16(116, agcmem.cpu_of(35907))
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
        if pc == 1084484:  # 519: (DLOAD)
            nxt = 1084485
            try:
                m.write16(116, agcmem.cpu_of(35908))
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
        if pc == 1084486:  # 521: (DLOAD)
            nxt = 1084487
            try:
                m.write16(116, agcmem.cpu_of(35911))
                m.write_raw(2097151, 0)
                t_p = 27353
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
        if pc == 1084489:  # 527: (DMP)
            nxt = 1084490
            try:
                m.write16(116, agcmem.cpu_of(35915))
                m.write_raw(2097151, 0)
                t_p = 1728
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
        if pc == 1084492:  # 530: (DSU)
            nxt = 1084493
            try:
                m.write16(116, agcmem.cpu_of(35918))
                m.write_raw(2097151, 0)
                t_p = 27351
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
        if pc == 1084495:  # 533: (DSU)
            nxt = 1084496
            try:
                m.write16(116, agcmem.cpu_of(35921))
                m.write_raw(2097151, 0)
                t_p = 1280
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
        return pc

def ATTDISPR(m, pc):
    """Colossus237.P11.ATTDISPR"""
    while True:
        if pc == 35924:  # 538: PUSH COS
            nxt = 35925
            try:
                m.write16(116, agcmem.cpu_of(35924))
                m.write_raw(2097151, 1084500)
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
        if pc == 35925:  # 539: PUSH
            nxt = 35926
            try:
                m.write16(116, agcmem.cpu_of(35925))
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
        if pc == 35926:  # 540: DMP SL1
            nxt = 35927
            try:
                m.write16(116, agcmem.cpu_of(35927))
                m.write_raw(2097151, 1084502)
                t_p = nat.work(14, m.read16(80), 45)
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
        if pc == 35928:  # 542: STODL  22D
            nxt = 35929
            try:
                m.write16(116, agcmem.cpu_of(35928))
                m.write_raw(2097151, 1084504)
                t_p = nat.work(22, m.read16(80), 45)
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
        if pc == 35929:  # 543: DCOMP
            nxt = 35930
            try:
                m.write16(116, agcmem.cpu_of(35929))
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
        if pc == 35930:  # 544: STORE  18D
            nxt = 35931
            try:
                m.write16(116, agcmem.cpu_of(35930))
                m.write_raw(2097151, 0)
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
        if pc == 35931:  # 545: DMP SL1
            nxt = 35932
            try:
                m.write16(116, agcmem.cpu_of(35932))
                m.write_raw(2097151, 1084507)
                t_p = nat.work(10, m.read16(80), 45)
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
        if pc == 35933:  # 547: STODL  26D
            nxt = 35934
            try:
                m.write16(116, agcmem.cpu_of(35933))
                m.write_raw(2097151, 1084509)
                t_p = nat.work(26, m.read16(80), 45)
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
        if pc == 35934:  # 548: SIN PUSH
            nxt = 35935
            try:
                m.write16(116, agcmem.cpu_of(35934))
                m.write_raw(2097151, 1084510)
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
        if pc == 35935:  # 549: STORE  24D
            nxt = 35936
            try:
                m.write16(116, agcmem.cpu_of(35935))
                m.write_raw(2097151, 0)
                t_p = nat.work(24, m.read16(80), 45)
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
        if pc == 35936:  # 550: DMP SL1
            nxt = 35937
            try:
                m.write16(116, agcmem.cpu_of(35937))
                m.write_raw(2097151, 1084512)
                t_p = nat.work(14, m.read16(80), 45)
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
        if pc == 35938:  # 552: STODL  16D
            nxt = 35939
            try:
                m.write16(116, agcmem.cpu_of(35938))
                m.write_raw(2097151, 1084514)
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
        if pc == 35939:  # 553: DCOMP
            nxt = 35940
            try:
                m.write16(116, agcmem.cpu_of(35939))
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
        if pc == 35940:  # 554: DMP SL1
            nxt = 35941
            try:
                m.write16(116, agcmem.cpu_of(35941))
                m.write_raw(2097151, 1084516)
                t_p = nat.work(10, m.read16(80), 45)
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
        if pc == 35942:  # 556: STOVL  20D
            nxt = 35943
            try:
                m.write16(116, agcmem.cpu_of(35942))
                m.write_raw(2097151, 1084518)
                t_p = nat.work(20, m.read16(80), 45)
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
        if pc == 35944:  # 561: UNIT
            nxt = 35945
            try:
                m.write16(116, agcmem.cpu_of(35944))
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
        if pc == 35945:  # 562: STOVL  XDC
            nxt = 35946
            try:
                m.write16(116, agcmem.cpu_of(35945))
                m.write_raw(2097151, 1084521)
                t_p = 1483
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
        if pc == 35947:  # 564: UNIT
            nxt = 35948
            try:
                m.write16(116, agcmem.cpu_of(35947))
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
        if pc == 35948:  # 565: STOVL  YDC
            nxt = 35949
            try:
                m.write16(116, agcmem.cpu_of(35948))
                m.write_raw(2097151, 1084524)
                t_p = 1489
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
        if pc == 35950:  # 567: UNIT
            nxt = 35951
            try:
                m.write16(116, agcmem.cpu_of(35950))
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
        if pc == 35951:  # 568: STCALL  ZDC
            nxt = 35952
            try:
                m.write16(116, agcmem.cpu_of(35951))
                m.write_raw(2097151, 1084527)
                t_p = 1495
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
        if pc == 1084500:  # 538: (COS)
            nxt = 1084501
            try:
                m.write16(116, agcmem.cpu_of(35924))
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
        if pc == 1084502:  # 540: (SL1)
            nxt = 1084503
            try:
                m.write16(116, agcmem.cpu_of(35927))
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
        if pc == 1084504:  # 542: (DLOAD)
            nxt = 1084505
            try:
                m.write16(116, agcmem.cpu_of(35928))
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
        if pc == 1084507:  # 545: (SL1)
            nxt = 1084508
            try:
                m.write16(116, agcmem.cpu_of(35932))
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
        if pc == 1084509:  # 547: (DLOAD)
            nxt = 1084510
            try:
                m.write16(116, agcmem.cpu_of(35933))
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
        if pc == 1084510:  # 548: (PUSH)
            nxt = 1084511
            try:
                m.write16(116, agcmem.cpu_of(35934))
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
        if pc == 1084512:  # 550: (SL1)
            nxt = 1084513
            try:
                m.write16(116, agcmem.cpu_of(35937))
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
        if pc == 1084514:  # 552: (DLOAD)
            nxt = 1084515
            try:
                m.write16(116, agcmem.cpu_of(35938))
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
        if pc == 1084516:  # 554: (SL1)
            nxt = 1084517
            try:
                m.write16(116, agcmem.cpu_of(35941))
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
        if pc == 1084518:  # 556: (VLOAD)
            nxt = 1084519
            try:
                m.write16(116, agcmem.cpu_of(35943))
                m.write_raw(2097151, 0)
                t_p = nat.work(10, m.read16(80), 45)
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
        if pc == 1084521:  # 562: (VLOAD)
            nxt = 1084522
            try:
                m.write16(116, agcmem.cpu_of(35946))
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
        if pc == 1084524:  # 565: (VLOAD)
            nxt = 1084525
            try:
                m.write16(116, agcmem.cpu_of(35949))
                m.write_raw(2097151, 0)
                t_p = nat.work(22, m.read16(80), 45)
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
        if pc == 1084527:  # 568: (CALL)
            nxt = 1084528
            try:
                m.write16(116, agcmem.cpu_of(35952))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(35953)))
                t_j = 24160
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

def NOPOLYM(m, pc):
    """Colossus237.P11.NOPOLYM"""
    while True:
        if pc == 35953:  # 577: VLOAD PUSH
            nxt = 35954
            try:
                m.write16(116, agcmem.cpu_of(35954))
                m.write_raw(2097151, 1084529)
                t_p = 1519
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
        if pc == 35955:  # 579: PUSH CALL
            nxt = 35956
            try:
                m.write16(116, agcmem.cpu_of(35955))
                m.write_raw(2097151, 1084531)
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
        if pc == 35957:  # 581: VLOAD RTB
            nxt = 35958
            try:
                m.write16(116, agcmem.cpu_of(35958))
                m.write_raw(2097151, 1084533)
                t_p = nat.work(2, m.read16(80), 45)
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
        if pc == 35962:  # 586: STOVL  0
            nxt = 35963
            try:
                m.write16(116, agcmem.cpu_of(35962))
                m.write_raw(2097151, 1084538)
                t_p = nat.work(0, m.read16(80), 45)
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
        if pc == 35964:  # 588: RTB RTB
            nxt = 35965
            try:
                m.write16(116, agcmem.cpu_of(35965))
                m.write_raw(2097151, 1084540)
                m.write16(116, agcmem.cpu_of(35965))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 23399
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 35967:  # 591: STODL  10D
            nxt = 35968
            try:
                m.write16(116, agcmem.cpu_of(35967))
                m.write_raw(2097151, 1084543)
                t_p = nat.work(10, m.read16(80), 45)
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
        if pc == 35969:  # 593: DMP SL1
            nxt = 35970
            try:
                m.write16(116, agcmem.cpu_of(35970))
                m.write_raw(2097151, 1084545)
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
        if pc == 35971:  # 595: DAD SR2
            nxt = 35972
            try:
                m.write16(116, agcmem.cpu_of(35972))
                m.write_raw(2097151, 1084547)
                t_p = nat.work(4, m.read16(80), 45)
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
        if pc == 35973:  # 597: GOTO
            nxt = 35974
            try:
                m.write16(116, agcmem.cpu_of(35974))
                m.write_raw(2097151, 0)
                t_j = 33014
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
        if pc == 1084529:  # 577: (PUSH)
            nxt = 1084530
            try:
                m.write16(116, agcmem.cpu_of(35954))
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
        if pc == 1084531:  # 579: (CALL)
            nxt = 1084532
            try:
                m.write16(116, agcmem.cpu_of(35956))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(35957)))
                t_j = 24346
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
        if pc == 1084533:  # 581: (RTB)
            nxt = 1084534
            try:
                m.write16(116, agcmem.cpu_of(35959))
                m.write_raw(2097151, 0)
                m.write16(116, agcmem.cpu_of(35959))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 23399
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084536:  # 584: (VLOAD)
            nxt = 1084537
            try:
                m.write16(116, agcmem.cpu_of(35961))
                m.write_raw(2097151, 0)
                t_p = 27353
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
        if pc == 1084538:  # 586: (VLOAD)
            nxt = 1084539
            try:
                m.write16(116, agcmem.cpu_of(35963))
                m.write_raw(2097151, 0)
                t_p = 502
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
        if pc == 1084540:  # 588: (RTB)
            nxt = 1084541
            try:
                m.write16(116, agcmem.cpu_of(35966))
                m.write_raw(2097151, 0)
                m.write16(116, agcmem.cpu_of(35966))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 33067
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1084543:  # 591: (DLOAD)
            nxt = 1084544
            try:
                m.write16(116, agcmem.cpu_of(35968))
                m.write_raw(2097151, 0)
                t_p = 480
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
        if pc == 1084545:  # 593: (SL1)
            nxt = 1084546
            try:
                m.write16(116, agcmem.cpu_of(35970))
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
        if pc == 1084547:  # 595: (SR2)
            nxt = 1084548
            try:
                m.write16(116, agcmem.cpu_of(35972))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(44))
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

def NOPOLYM_40_rpstart(m, pc):
    """Colossus237.P11.NOPOLYM@rpstart"""
    while True:
        if pc == 35960:  # 584: STOVL  BOOSTEMP
            nxt = 35961
            try:
                m.write16(116, agcmem.cpu_of(35960))
                m.write_raw(2097151, 1084536)
                t_p = 1742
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

def AVGEND_40_1_5f_pipadt(m, pc):
    """Colossus237.SERVICER207.AVGEND@1_pipadt"""
    while True:
        if pc == 36413:  # 492: TS OLDBT1
            nxt = 36414
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(572), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 36415
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc
