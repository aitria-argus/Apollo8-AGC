"""M/D4（IR から書き出した。言語だけを変えた写し）。"""

from agcir_runtime import agcmem, nat, ones
from agcir_runtime.machine import Hole
from . import _generic


class _Out(Exception):
    pass


def INITVEL6(m, pc):
    """Colossus237.P34-P35,_P74-P75.INITVEL6"""
    while True:
        if pc == 13457:  # 1256: VLOAD
            nxt = 13458
            try:
                m.write16(116, agcmem.cpu_of(13458))
                m.write_raw(2097151, 0)
                t_p = 1460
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
        if pc == 13459:  # 1258: STORE  RTARG1
            nxt = 13460
            try:
                m.write16(116, agcmem.cpu_of(13459))
                m.write_raw(2097151, 0)
                t_p = 1923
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

def INITVEL7(m, pc):
    """Colossus237.P34-P35,_P74-P75.INITVEL7"""
    while True:
        if pc == 13460:  # 1259: VLOAD VSU
            nxt = 13461
            try:
                m.write16(116, agcmem.cpu_of(13461))
                m.write_raw(2097151, 1062036)
                t_p = 1929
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
        if pc == 13463:  # 1262: STOVL  DELVEET3
            nxt = 13464
            try:
                m.write16(116, agcmem.cpu_of(13463))
                m.write_raw(2097151, 1062039)
                t_p = 1957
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
        if pc == 13465:  # 1264: STORE  VTPRIME
            nxt = 13466
            try:
                m.write16(116, agcmem.cpu_of(13465))
                m.write_raw(2097151, 0)
                t_p = 1935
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
        if pc == 13466:  # 1265: SLOAD BHIZ
            nxt = 13467
            try:
                m.write16(116, agcmem.cpu_of(13467))
                m.write_raw(2097151, 1062042)
                t_p = 2022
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
        if pc == 13469:  # 1269: VLOAD VSR2
            nxt = 13470
            try:
                m.write16(116, agcmem.cpu_of(13470))
                m.write_raw(2097151, 1062045)
                t_p = 1935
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
        if pc == 13471:  # 1271: STOVL  VTPRIME
            nxt = 13472
            try:
                m.write16(116, agcmem.cpu_of(13471))
                m.write_raw(2097151, 1062047)
                t_p = 1935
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
        if pc == 13473:  # 1273: VSR2
            nxt = 13474
            try:
                m.write16(116, agcmem.cpu_of(13473))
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
        if pc == 13474:  # 1274: STOVL  VIPRIME
            nxt = 13475
            try:
                m.write16(116, agcmem.cpu_of(13474))
                m.write_raw(2097151, 1062050)
                t_p = 1929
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
        if pc == 13476:  # 1276: VSR2
            nxt = 13477
            try:
                m.write16(116, agcmem.cpu_of(13476))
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
        if pc == 13477:  # 1277: STOVL  RTARG1
            nxt = 13478
            try:
                m.write16(116, agcmem.cpu_of(13477))
                m.write_raw(2097151, 1062053)
                t_p = 1923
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
        if pc == 13479:  # 1279: VSR2
            nxt = 13480
            try:
                m.write16(116, agcmem.cpu_of(13479))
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
        if pc == 13480:  # 1280: STORE  DELVEET3
            nxt = 13481
            try:
                m.write16(116, agcmem.cpu_of(13480))
                m.write_raw(2097151, 0)
                t_p = 1957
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
        if pc == 1062036:  # 1259: (VSU)
            nxt = 1062037
            try:
                m.write16(116, agcmem.cpu_of(13462))
                m.write_raw(2097151, 0)
                t_p = 1917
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
        if pc == 1062039:  # 1262: (VLOAD)
            nxt = 1062040
            try:
                m.write16(116, agcmem.cpu_of(13464))
                m.write_raw(2097151, 0)
                t_p = 1476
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
        if pc == 1062042:  # 1265: (BHIZ)
            nxt = 1062043
            try:
                m.write16(116, agcmem.cpu_of(13468))
                m.write_raw(2097151, 0)
                if ones.is_zero16(m.read16(108)):
                    t_j = 13481
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 13469
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1062045:  # 1269: (VSR2)
            nxt = 1062046
            try:
                m.write16(116, agcmem.cpu_of(13470))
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
        if pc == 1062047:  # 1271: (VLOAD)
            nxt = 1062048
            try:
                m.write16(116, agcmem.cpu_of(13472))
                m.write_raw(2097151, 0)
                t_p = 1929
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
        if pc == 1062050:  # 1274: (VLOAD)
            nxt = 1062051
            try:
                m.write16(116, agcmem.cpu_of(13475))
                m.write_raw(2097151, 0)
                t_p = 1923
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
        if pc == 1062053:  # 1277: (VLOAD)
            nxt = 1062054
            try:
                m.write16(116, agcmem.cpu_of(13478))
                m.write_raw(2097151, 0)
                t_p = 1957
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

def S40_2e_8_40_rtig(m, pc):
    """Colossus237.P40-P47.S40·8@rtig"""
    while True:
        if pc == 18530:  # 1571: STORE  VGDISP
            nxt = 18531
            try:
                m.write16(116, agcmem.cpu_of(18530))
                m.write_raw(2097151, 0)
                t_p = 1963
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

def S40_2e_8(m, pc):
    """Colossus237.P40-P47.S40·8"""
    while True:
        if pc == 18520:  # 1560: SETPD STQ
            nxt = 18521
            try:
                m.write16(116, agcmem.cpu_of(18521))
                m.write_raw(2097151, 1067096)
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
        if pc == 18523:  # 1563: VLOAD BVSU
            nxt = 18524
            try:
                m.write16(116, agcmem.cpu_of(18524))
                m.write_raw(2097151, 1067099)
                t_p = 1818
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
        if pc == 18526:  # 1566: VAD
            nxt = 18527
            try:
                m.write16(116, agcmem.cpu_of(18527))
                m.write_raw(2097151, 0)
                t_p = 2000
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
        if pc == 18528:  # 1568: STORE  VG
            nxt = 18529
            try:
                m.write16(116, agcmem.cpu_of(18528))
                m.write_raw(2097151, 0)
                t_p = 1839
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
        if pc == 18529:  # 1570: ABVAL
            nxt = 18530
            try:
                m.write16(116, agcmem.cpu_of(18529))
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
        if pc == 18531:  # 1572: EXIT
            nxt = 18532
            try:
                m.write16(116, agcmem.cpu_of(18531))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 18532
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18532:  # 1573: TC PHASCHNG
            nxt = 18533
            try:
                m.charge(1)
                m.write16(2, 1125)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18534:  # 1576: TC INTPRET
            nxt = 18535
            try:
                m.charge(1)
                m.write16(2, 1127)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18535:  # 1577: VLOAD
            nxt = 18536
            try:
                m.write16(116, agcmem.cpu_of(18536))
                m.write_raw(2097151, 0)
                t_p = 1839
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
        if pc == 18538:  # 1581: BOFF VLOAD
            nxt = 18539
            try:
                m.write16(116, agcmem.cpu_of(18540))
                m.write_raw(2097151, 1067114)
                t_w = m.read16(62)
                t_on = ones.eq(ones.and16(t_w, 1024), 1024)
                if ones.eq(t_on, 0):
                    t_p = 1967
                    m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                    m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                    t_c = m.read16(agcmem.cpu_of(t_p))
                    t_cd = ones.corr15(t_c)
                    m.write16(4, agcmem.fbank_of_cadr(t_cd, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = m.jump(agcmem.window_of_cadr(t_cd))
                    raise _Out
                nxt = 1067114
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18542:  # 1585: ABVAL PUSH
            nxt = 18543
            try:
                m.write16(116, agcmem.cpu_of(18542))
                m.write_raw(2097151, 1067118)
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
        if pc == 18543:  # 1586: SLOAD DMP
            nxt = 18544
            try:
                m.write16(116, agcmem.cpu_of(18544))
                m.write_raw(2097151, 1067119)
                t_p = 778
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
        if pc == 18546:  # 1589: BDSU
            nxt = 18547
            try:
                m.write16(116, agcmem.cpu_of(18546))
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
        if pc == 18547:  # 1590: BMN EXIT
            nxt = 18548
            try:
                m.write16(116, agcmem.cpu_of(18548))
                m.write_raw(2097151, 1067123)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 20497
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1067123
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18549:  # 1592: CAE DAPDATR1
            nxt = 18550
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(822)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18550:  # 1593: MASK BIT14
            nxt = 18551
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2493))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18551:  # 1594: CCS A
            nxt = 18552
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18555
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18554
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18553
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18552:  # 1595: CAF BIT1
            nxt = 18553
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18553:  # 1596: INDEX A
            nxt = 18554
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18554:  # 1597: CAE EREPFRAC
            nxt = 18555
            try:
                t_r = m.reword(13075, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 18554)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(787)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18556:  # 1600: TC INTPRET
            nxt = 18557
            try:
                m.charge(1)
                m.write16(2, 1149)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1067096:  # 1560: (STQ)
            nxt = 1067097
            try:
                m.write16(116, agcmem.cpu_of(18522))
                m.write_raw(2097151, 0)
                t_p = 1967
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 18523
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1067099:  # 1563: (BVSU)
            nxt = 1067100
            try:
                m.write16(116, agcmem.cpu_of(18525))
                m.write_raw(2097151, 0)
                t_p = 1988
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
        if pc == 1067114:  # 1581: (VLOAD)
            nxt = 1067115
            try:
                m.write16(116, agcmem.cpu_of(18541))
                m.write_raw(2097151, 0)
                t_p = 1818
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
        if pc == 1067118:  # 1585: (PUSH)
            nxt = 1067119
            try:
                m.write16(116, agcmem.cpu_of(18542))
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
        if pc == 1067119:  # 1586: (DMP)
            nxt = 1067120
            try:
                m.write16(116, agcmem.cpu_of(18545))
                m.write_raw(2097151, 0)
                t_p = 19464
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
        if pc == 1067123:  # 1590: (EXIT)
            nxt = 1067124
            try:
                m.write16(116, agcmem.cpu_of(18548))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 18549
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def FIRSTTME(m, pc):
    """Colossus237.P40-P47.FIRSTTME"""
    while True:
        if pc == 18642:  # 1775: SLOAD DCOMP
            nxt = 18643
            try:
                m.write16(116, agcmem.cpu_of(18643))
                m.write_raw(2097151, 1067218)
                t_p = 2022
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
        if pc == 18644:  # 1777: BMN
            nxt = 18645
            try:
                m.write16(116, agcmem.cpu_of(18645))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 18658
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 18646
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18646:  # 1779: VLOAD UNIT
            nxt = 18647
            try:
                m.write16(116, agcmem.cpu_of(18647))
                m.write_raw(2097151, 1067222)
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
        if pc == 18648:  # 1781: DLOAD DSU
            nxt = 18649
            try:
                m.write16(116, agcmem.cpu_of(18649))
                m.write_raw(2097151, 1067224)
                t_p = 644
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
        if pc == 18651:  # 1784: DMP DDV
            nxt = 18652
            try:
                m.write16(116, agcmem.cpu_of(18652))
                m.write_raw(2097151, 1067227)
                t_p = 18686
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
        if pc == 18654:  # 1787: VXSC VAD
            nxt = 18655
            try:
                m.write16(116, agcmem.cpu_of(18655))
                m.write_raw(2097151, 1067230)
                t_p = 652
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
        if pc == 18657:  # 1790: STORE  VGTEMP
            nxt = 18658
            try:
                m.write16(116, agcmem.cpu_of(18657))
                m.write_raw(2097151, 0)
                t_p = 1957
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
        if pc == 1067218:  # 1775: (DCOMP)
            nxt = 1067219
            try:
                m.write16(116, agcmem.cpu_of(18643))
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
        if pc == 1067222:  # 1779: (UNIT)
            nxt = 1067223
            try:
                m.write16(116, agcmem.cpu_of(18647))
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
        if pc == 1067224:  # 1781: (DSU)
            nxt = 1067225
            try:
                m.write16(116, agcmem.cpu_of(18650))
                m.write_raw(2097151, 0)
                t_p = 1831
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
        if pc == 1067227:  # 1784: (DDV)
            nxt = 1067228
            try:
                m.write16(116, agcmem.cpu_of(18653))
                m.write_raw(2097151, 0)
                t_p = nat.work(34, m.read16(80), 45)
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
        if pc == 1067230:  # 1787: (VAD)
            nxt = 1067231
            try:
                m.write16(116, agcmem.cpu_of(18656))
                m.write_raw(2097151, 0)
                t_p = 1957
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

def LOG(m, pc):
    """Colossus237.CSM_GEOMETRY.LOG"""
    while True:
        if pc == 23661:  # 267: NORM BDSU
            nxt = 23662
            try:
                m.write16(116, agcmem.cpu_of(23662))
                m.write_raw(2097151, 1072237)
                t_p = 111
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
        if pc == 23664:  # 270: EXIT
            nxt = 23665
            try:
                m.write16(116, agcmem.cpu_of(23664))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 23665
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23665:  # 271: TC POLY
            nxt = 23666
            try:
                m.charge(1)
                m.write16(2, 1138)
                nxt = m.jump(m.addr(3705))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23675:  # 279: CAF ZERO
            nxt = 23676
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23676:  # 280: TS MPAC +2
            nxt = 23677
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(110), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 23678
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23677:  # 281: EXTEND
            nxt = 23678
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 23678:  # 282: DCA CLOG2/32
            nxt = 23679
            try:
                m.charge(3)
                t_h = m.read16(m.addr(1163))
                t_l = m.read16(nat.add(m.addr(1163), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23679:  # 283: DXCH MPAC
            nxt = 23680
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
        if pc == 23680:  # 284: DXCH MPAC +3
            nxt = 23681
            try:
                m.charge(3)
                t_h = m.read16(m.addr(111))
                t_l = m.read16(nat.add(m.addr(111), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(111), t_a)
                m.write16(nat.add(m.addr(111), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23681:  # 285: COM
            nxt = 23682
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23682:  # 286: TC SHORTMP
            nxt = 23683
            try:
                m.charge(1)
                m.write16(2, 1155)
                nxt = m.jump(m.addr(3758))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23683:  # 288: DXCH MPAC +1
            nxt = 23684
            try:
                m.charge(3)
                t_h = m.read16(m.addr(109))
                t_l = m.read16(nat.add(m.addr(109), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(109), t_a)
                m.write16(nat.add(m.addr(109), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23684:  # 289: DXCH MPAC
            nxt = 23685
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
        if pc == 23685:  # 290: DXCH MPAC +3
            nxt = 23686
            try:
                m.charge(3)
                t_h = m.read16(m.addr(111))
                t_l = m.read16(nat.add(m.addr(111), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(111), t_a)
                m.write16(nat.add(m.addr(111), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23686:  # 291: DAS MPAC
            nxt = 23687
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
        if pc == 23687:  # 292: TC INTPRET
            nxt = 23688
            try:
                m.charge(1)
                m.write16(2, 1160)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23688:  # 294: RVQ
            nxt = 23689
            try:
                m.write16(116, agcmem.cpu_of(23688))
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
        if pc == 1072237:  # 267: (BDSU)
            nxt = 1072238
            try:
                m.write16(116, agcmem.cpu_of(23663))
                m.write_raw(2097151, 0)
                t_p = 23689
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
        return pc

def EARROT1(m, pc):
    """Colossus237.CSM_GEOMETRY.EARROT1"""
    while True:
        if pc == 23693:  # 345: VLOAD VXV
            nxt = 23694
            try:
                m.write16(116, agcmem.cpu_of(23694))
                m.write_raw(2097151, 1072269)
                t_p = 971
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
        if pc == 23696:  # 348: STORE  RTEAST
            nxt = 23697
            try:
                m.write16(116, agcmem.cpu_of(23696))
                m.write_raw(2097151, 0)
                t_p = 1839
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
        if pc == 23697:  # 350: VXV
            nxt = 23698
            try:
                m.write16(116, agcmem.cpu_of(23698))
                m.write_raw(2097151, 0)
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
        if pc == 23699:  # 352: STODL  RTNORM
            nxt = 23700
            try:
                m.write16(116, agcmem.cpu_of(23699))
                m.write_raw(2097151, 1072275)
                t_p = 1845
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
        if pc == 1072269:  # 345: (VXV)
            nxt = 1072270
            try:
                m.write16(116, agcmem.cpu_of(23695))
                m.write_raw(2097151, 0)
                t_p = 1833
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
        if pc == 1072275:  # 352: (DLOAD)
            nxt = 1072276
            try:
                m.write16(116, agcmem.cpu_of(23700))
                m.write_raw(2097151, 0)
                t_p = 1925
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

def EARROT2(m, pc):
    """Colossus237.CSM_GEOMETRY.EARROT2"""
    while True:
        if pc == 23701:  # 355: BOVB DDV
            nxt = 23702
            try:
                m.write16(116, agcmem.cpu_of(23702))
                m.write_raw(2097151, 1072277)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 1072277
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(23702))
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
        if pc == 23704:  # 358: BOV PUSH
            nxt = 23705
            try:
                m.write16(116, agcmem.cpu_of(23705))
                m.write_raw(2097151, 1072280)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 1072280
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    t_j = 23717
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
        if pc == 23706:  # 360: COS DSU
            nxt = 23707
            try:
                m.write16(116, agcmem.cpu_of(23706))
                m.write_raw(2097151, 1072282)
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
        if pc == 23708:  # 362: VXSC PDDL
            nxt = 23709
            try:
                m.write16(116, agcmem.cpu_of(23709))
                m.write_raw(2097151, 1072284)
                t_p = 1845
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
        if pc == 23710:  # 364: SIN VXSC
            nxt = 23711
            try:
                m.write16(116, agcmem.cpu_of(23710))
                m.write_raw(2097151, 1072286)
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
        if pc == 23712:  # 366: VAD VSL1
            nxt = 23713
            try:
                m.write16(116, agcmem.cpu_of(23712))
                m.write_raw(2097151, 1072288)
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
        if pc == 23713:  # 367: VAD UNIT
            nxt = 23714
            try:
                m.write16(116, agcmem.cpu_of(23714))
                m.write_raw(2097151, 1072289)
                t_p = 1833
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
        if pc == 23715:  # 369: STORE  RT
            nxt = 23716
            try:
                m.write16(116, agcmem.cpu_of(23715))
                m.write_raw(2097151, 0)
                t_p = 1851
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
        if pc == 23716:  # 371: RVQ
            nxt = 23717
            try:
                m.write16(116, agcmem.cpu_of(23716))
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
        if pc == 1072277:  # 355: (DDV)
            nxt = 1072278
            try:
                m.write16(116, agcmem.cpu_of(23703))
                m.write_raw(2097151, 0)
                t_p = 23725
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
        if pc == 1072280:  # 358: (PUSH)
            nxt = 1072281
            try:
                m.write16(116, agcmem.cpu_of(23705))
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
        if pc == 1072282:  # 360: (DSU)
            nxt = 1072283
            try:
                m.write16(116, agcmem.cpu_of(23707))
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
        if pc == 1072284:  # 362: (PDDL)
            nxt = 1072285
            try:
                m.write16(116, agcmem.cpu_of(23709))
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
        if pc == 1072286:  # 364: (VXSC)
            nxt = 1072287
            try:
                m.write16(116, agcmem.cpu_of(23711))
                m.write_raw(2097151, 0)
                t_p = 1839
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
        if pc == 1072288:  # 366: (VSL1)
            nxt = 1072289
            try:
                m.write16(116, agcmem.cpu_of(23712))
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
        if pc == 1072289:  # 367: (UNIT)
            nxt = 1072290
            try:
                m.write16(116, agcmem.cpu_of(23714))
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

def OVERADAY(m, pc):
    """Colossus237.CSM_GEOMETRY.OVERADAY"""
    while True:
        if pc == 23717:  # 373: DLOAD SIGN
            nxt = 23718
            try:
                m.write16(116, agcmem.cpu_of(23718))
                m.write_raw(2097151, 1072293)
                t_p = 23725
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
        if pc == 23720:  # 376: BDSU
            nxt = 23721
            try:
                m.write16(116, agcmem.cpu_of(23721))
                m.write_raw(2097151, 0)
                t_p = 1925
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
        if pc == 23722:  # 378: STORE  DTEAROT
            nxt = 23723
            try:
                m.write16(116, agcmem.cpu_of(23722))
                m.write_raw(2097151, 0)
                t_p = 1925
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
        if pc == 23723:  # 380: GOTO
            nxt = 23724
            try:
                m.write16(116, agcmem.cpu_of(23724))
                m.write_raw(2097151, 0)
                t_j = 23701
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
        if pc == 1072293:  # 373: (SIGN)
            nxt = 1072294
            try:
                m.write16(116, agcmem.cpu_of(23719))
                m.write_raw(2097151, 0)
                t_p = 1925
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
        return pc

def P40CSM(m, pc):
    """Colossus237.P40-P47.P40CSM"""
    while True:
        if pc == 24578:  # 32: TC DOWNFLAG
            nxt = 24579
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
        if pc == 24580:  # 35: TC INTPRET
            nxt = 24581
            try:
                m.charge(1)
                m.write16(2, 1029)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24581:  # 36: SLOAD BOFF
            nxt = 24582
            try:
                m.write16(116, agcmem.cpu_of(24582))
                m.write_raw(2097151, 1073157)
                t_p = 1812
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
        if pc == 24585:  # 40: DLOAD
            nxt = 24586
            try:
                m.write16(116, agcmem.cpu_of(24586))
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
        if pc == 1073157:  # 36: (BOFF)
            nxt = 1073158
            try:
                m.write16(116, agcmem.cpu_of(24584))
                m.write_raw(2097151, 0)
                t_w = m.read16(62)
                t_on = ones.eq(ones.and16(t_w, 128), 128)
                if ones.eq(t_on, 0):
                    t_j = 24587
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 24585
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P40TTOG(m, pc):
    """Colossus237.P40-P47.P40TTOG"""
    while True:
        if pc == 24612:  # 71: CAF V06N40
            nxt = 24613
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1257)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24614:  # 75: TC INTPRET
            nxt = 24615
            try:
                m.charge(1)
                m.write16(2, 1063)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24615:  # 76: VLOAD ABVAL
            nxt = 24616
            try:
                m.write16(116, agcmem.cpu_of(24616))
                m.write_raw(2097151, 1073191)
                t_p = 2000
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
        if pc == 24620:  # 81: EXIT
            nxt = 24621
            try:
                m.write16(116, agcmem.cpu_of(24620))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 24621
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24621:  # 83: EXTEND
            nxt = 24622
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 24622:  # 84: DCA STEERADS
            nxt = 24623
            try:
                m.charge(3)
                t_h = m.read16(m.addr(1532))
                t_l = m.read16(nat.add(m.addr(1532), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24623:  # 85: DXCH AVEGEXIT
            nxt = 24624
            try:
                m.charge(3)
                t_h = m.read16(m.addr(658))
                t_l = m.read16(nat.add(m.addr(658), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(658), t_a)
                m.write16(nat.add(m.addr(658), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1073191:  # 76: (ABVAL)
            nxt = 1073192
            try:
                m.write16(116, agcmem.cpu_of(24616))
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
        if pc == 1073193:  # 78: (DLOAD)
            nxt = 1073194
            try:
                m.write16(116, agcmem.cpu_of(24618))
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
        return pc

def P40TTOG_40_rtig(m, pc):
    """Colossus237.P40-P47.P40TTOG@rtig"""
    while True:
        if pc == 24617:  # 78: STODL  VGDISP
            nxt = 24618
            try:
                m.write16(116, agcmem.cpu_of(24617))
                m.write_raw(2097151, 1073193)
                t_p = 1963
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

def P40GMB(m, pc):
    """Colossus237.P40-P47.P40GMB"""
    while True:
        if pc == 24624:  # 87: CAF P40CKLS2
            nxt = 24625
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1252)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24625:  # 88: TC BANKCALL
            nxt = 24626
            try:
                m.charge(1)
                m.write16(2, 1074)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24627:  # 90: TCF POST41
            nxt = 24628
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1156))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24628:  # 91: TCF TST,TRIM
            nxt = 24629
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1268))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PREPTVC(m, pc):
    """Colossus237.P40-P47.PREPTVC"""
    while True:
        if pc == 24958:  # 510: CS OCT60000
            nxt = 24959
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2117))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24959:  # 511: MASK FLAGWRD6
            nxt = 24960
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(66))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24961:  # 514: EXTEND
            nxt = 24962
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 24962:  # 515: DCA T5IDL24
            nxt = 24963
            try:
                m.charge(3)
                t_h = m.read16(m.addr(1263))
                t_l = m.read16(nat.add(m.addr(1263), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24964:  # 518: CS THREE
            nxt = 24965
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(3212))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24965:  # 519: TC NEWPHASE
            nxt = 24966
            try:
                m.charge(1)
                m.write16(2, 1414)
                nxt = m.jump(m.addr(2124))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24967:  # 522: TC FIXDELAY
            nxt = 24968
            try:
                m.charge(1)
                m.write16(2, 1416)
                nxt = m.jump(m.addr(2670))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def STARTEN1_40_rtinit(m, pc):
    """Colossus237.REENTRY_CONTROL.STARTEN1@rtinit"""
    while True:
        if pc == 25651:  # 111: STQ VLOAD
            nxt = 25652
            try:
                m.write16(116, agcmem.cpu_of(25652))
                m.write_raw(2097151, 1074227)
                t_p = 1957
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1074227
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25661:  # 124: STCALL  TIME/RTO
            nxt = 25662
            try:
                m.write16(116, agcmem.cpu_of(25661))
                m.write_raw(2097151, 1074237)
                t_p = 1875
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
        if pc == 25664:  # 127: STODL  RTINIT
            nxt = 25665
            try:
                m.write16(116, agcmem.cpu_of(25664))
                m.write_raw(2097151, 1074240)
                t_p = 1833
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
        if pc == 25666:  # 130: STCALL  DTEAROT
            nxt = 25667
            try:
                m.write16(116, agcmem.cpu_of(25666))
                m.write_raw(2097151, 1074242)
                t_p = 1925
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
        if pc == 25671:  # 135: STCALL  THETAH
            nxt = 25672
            try:
                m.write16(116, agcmem.cpu_of(25671))
                m.write_raw(2097151, 1074247)
                t_p = 1985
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

def P61_2e_2_40_rtinit(m, pc):
    """Colossus237.P61-P67.P61·2@rtinit"""
    while True:
        if pc == 26820:  # 128: STORE  TTE
            nxt = 26821
            try:
                m.write16(116, agcmem.cpu_of(26820))
                m.write_raw(2097151, 0)
                t_p = 2006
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

def FISHCALC(m, pc):
    """Colossus237.P61-P67.FISHCALC"""
    while True:
        if pc == 27159:  # 898: PDVL VXV
            nxt = 27160
            try:
                m.write16(116, agcmem.cpu_of(27160))
                m.write_raw(2097151, 1075735)
                t_p = 1250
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
        if pc == 27162:  # 901: VXSC VSL1
            nxt = 27163
            try:
                m.write16(116, agcmem.cpu_of(27162))
                m.write_raw(2097151, 1075738)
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
        if pc == 27163:  # 903: PDVL VXSC
            nxt = 27164
            try:
                m.write16(116, agcmem.cpu_of(27164))
                m.write_raw(2097151, 1075739)
                t_p = 1250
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
        if pc == 27166:  # 906: VAD STADR
            nxt = 27167
            try:
                m.write16(116, agcmem.cpu_of(27166))
                m.write_raw(2097151, 1075742)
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
        if pc == 27167:  # 907: STORE  URH
            nxt = 27168
            try:
                m.write16(116, agcmem.cpu_of(27167))
                m.write_raw(2097151, 0)
                t_p = 1889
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
        if pc == 27168:  # 908: DOT SL1
            nxt = 27169
            try:
                m.write16(116, agcmem.cpu_of(27169))
                m.write_raw(2097151, 1075744)
                t_p = 971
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
        if pc == 27170:  # 910: STORE  ALPHAV +4
            nxt = 27171
            try:
                m.write16(116, agcmem.cpu_of(27170))
                m.write_raw(2097151, 0)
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
        if pc == 1075735:  # 898: (VXV)
            nxt = 1075736
            try:
                m.write16(116, agcmem.cpu_of(27161))
                m.write_raw(2097151, 0)
                t_p = 1857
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
        if pc == 1075738:  # 901: (VSL1)
            nxt = 1075739
            try:
                m.write16(116, agcmem.cpu_of(27162))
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
        if pc == 1075739:  # 903: (VXSC)
            nxt = 1075740
            try:
                m.write16(116, agcmem.cpu_of(27165))
                m.write_raw(2097151, 0)
                t_p = nat.work(14, m.read16(80), 45)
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
        if pc == 1075742:  # 906: (STADR)
            nxt = 1075743
            try:
                m.write16(116, agcmem.cpu_of(27166))
                m.write_raw(2097151, 0)
                nxt = 27167
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1075744:  # 908: (SL1)
            nxt = 1075745
            try:
                m.write16(116, agcmem.cpu_of(27169))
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

def DUMPFISH(m, pc):
    """Colossus237.P61-P67.DUMPFISH"""
    while True:
        if pc == 27171:  # 911: GOTO
            nxt = 27172
            try:
                m.write16(116, agcmem.cpu_of(27172))
                m.write_raw(2097151, 0)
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
        return pc

def MOONMX(m, pc):
    """Colossus237.PLANETARY_INERTIAL_ORIENTATION.MOONMX"""
    while True:
        if pc == 27406:  # 148: STQ SETPD
            nxt = 27407
            try:
                m.write16(116, agcmem.cpu_of(27407))
                m.write_raw(2097151, 1075982)
                t_p = nat.work(41, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1075982
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27409:  # 151: AXT,1
            nxt = 27410
            try:
                m.write16(116, agcmem.cpu_of(27410))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(5))
                nxt = 27411
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27411:  # 153: DLOAD PDDL
            nxt = 27412
            try:
                m.write16(116, agcmem.cpu_of(27412))
                m.write_raw(2097151, 1075987)
                t_p = 27561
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
        if pc == 27414:  # 156: PUSH CALL
            nxt = 27415
            try:
                m.write16(116, agcmem.cpu_of(27414))
                m.write_raw(2097151, 1075990)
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
        if pc == 27416:  # 158: PUSH COS
            nxt = 27417
            try:
                m.write16(116, agcmem.cpu_of(27416))
                m.write_raw(2097151, 1075992)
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
        if pc == 27417:  # 159: STODL  COB
            nxt = 27418
            try:
                m.write16(116, agcmem.cpu_of(27417))
                m.write_raw(2097151, 1075993)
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
        if pc == 27418:  # 160: SIN
            nxt = 27419
            try:
                m.write16(116, agcmem.cpu_of(27418))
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
        if pc == 27419:  # 161: STODL  SOB
            nxt = 27420
            try:
                m.write16(116, agcmem.cpu_of(27419))
                m.write_raw(2097151, 1075995)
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
        if pc == 27421:  # 163: PDDL PUSH
            nxt = 27422
            try:
                m.write16(116, agcmem.cpu_of(27422))
                m.write_raw(2097151, 1075997)
                t_p = 27553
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
        if pc == 27423:  # 165: AXT,1 CALL
            nxt = 27424
            try:
                m.write16(116, agcmem.cpu_of(27424))
                m.write_raw(2097151, 1075999)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(4))
                nxt = 1075999
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27426:  # 168: STODL  AVECTR +2
            nxt = 27427
            try:
                m.write16(116, agcmem.cpu_of(27426))
                m.write_raw(2097151, 1076002)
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
        if pc == 27428:  # 170: PDDL PUSH
            nxt = 27429
            try:
                m.write16(116, agcmem.cpu_of(27429))
                m.write_raw(2097151, 1076004)
                t_p = 27551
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
        if pc == 27430:  # 172: AXT,1 CALL
            nxt = 27431
            try:
                m.write16(116, agcmem.cpu_of(27431))
                m.write_raw(2097151, 1076006)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(5))
                nxt = 1076006
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27433:  # 176: PUSH COS
            nxt = 27434
            try:
                m.write16(116, agcmem.cpu_of(27433))
                m.write_raw(2097151, 1076009)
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
        if pc == 27434:  # 177: PUSH
            nxt = 27435
            try:
                m.write16(116, agcmem.cpu_of(27434))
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
        if pc == 27435:  # 178: STORE  AVECTR
            nxt = 27436
            try:
                m.write16(116, agcmem.cpu_of(27435))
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
        if pc == 27436:  # 179: DMP SL1R
            nxt = 27437
            try:
                m.write16(116, agcmem.cpu_of(27437))
                m.write_raw(2097151, 1076012)
                t_p = nat.work(32, m.read16(80), 45)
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
        if pc == 27438:  # 181: STODL  BVECTR +2
            nxt = 27439
            try:
                m.write16(116, agcmem.cpu_of(27438))
                m.write_raw(2097151, 1076014)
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
        if pc == 27439:  # 182: DMP SL1R
            nxt = 27440
            try:
                m.write16(116, agcmem.cpu_of(27440))
                m.write_raw(2097151, 1076015)
                t_p = nat.work(34, m.read16(80), 45)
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
        if pc == 27441:  # 184: STODL  BVECTR +4
            nxt = 27442
            try:
                m.write16(116, agcmem.cpu_of(27441))
                m.write_raw(2097151, 1076017)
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
        if pc == 27442:  # 185: SIN PUSH
            nxt = 27443
            try:
                m.write16(116, agcmem.cpu_of(27442))
                m.write_raw(2097151, 1076018)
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
        if pc == 27443:  # 186: DCOMP
            nxt = 27444
            try:
                m.write16(116, agcmem.cpu_of(27443))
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
        if pc == 27444:  # 187: STODL  BVECTR
            nxt = 27445
            try:
                m.write16(116, agcmem.cpu_of(27444))
                m.write_raw(2097151, 1076020)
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
        if pc == 27446:  # 189: STODL  504F
            nxt = 27447
            try:
                m.write16(116, agcmem.cpu_of(27446))
                m.write_raw(2097151, 1076022)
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
        if pc == 27447:  # 190: DMP SL1R
            nxt = 27448
            try:
                m.write16(116, agcmem.cpu_of(27448))
                m.write_raw(2097151, 1076023)
                t_p = nat.work(32, m.read16(80), 45)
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
        if pc == 27449:  # 192: STODL  AVECTR +2
            nxt = 27450
            try:
                m.write16(116, agcmem.cpu_of(27449))
                m.write_raw(2097151, 1076025)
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
        if pc == 27451:  # 194: DMP SL1R
            nxt = 27452
            try:
                m.write16(116, agcmem.cpu_of(27452))
                m.write_raw(2097151, 1076027)
                t_p = nat.work(34, m.read16(80), 45)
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
        if pc == 27453:  # 196: STODL  AVECTR +4
            nxt = 27454
            try:
                m.write16(116, agcmem.cpu_of(27453))
                m.write_raw(2097151, 1076029)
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
        if pc == 27455:  # 198: PDDL DCOMP
            nxt = 27456
            try:
                m.write16(116, agcmem.cpu_of(27456))
                m.write_raw(2097151, 1076031)
                t_p = nat.work(34, m.read16(80), 45)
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
        if pc == 27457:  # 200: PDDL PDVL
            nxt = 27458
            try:
                m.write16(116, agcmem.cpu_of(27458))
                m.write_raw(2097151, 1076033)
                t_p = nat.work(32, m.read16(80), 45)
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
        if pc == 27460:  # 203: VXSC PDVL
            nxt = 27461
            try:
                m.write16(116, agcmem.cpu_of(27461))
                m.write_raw(2097151, 1076036)
                t_p = 27549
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
        if pc == 27463:  # 206: VXSC VAD
            nxt = 27464
            try:
                m.write16(116, agcmem.cpu_of(27464))
                m.write_raw(2097151, 1076039)
                t_p = 27547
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
        if pc == 27465:  # 208: VSL1
            nxt = 27466
            try:
                m.write16(116, agcmem.cpu_of(27465))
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
        if pc == 27466:  # 209: STOVL  MMATRIX +12D
            nxt = 27467
            try:
                m.write16(116, agcmem.cpu_of(27466))
                m.write_raw(2097151, 1076042)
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
        if pc == 27467:  # 210: VXSC PDVL
            nxt = 27468
            try:
                m.write16(116, agcmem.cpu_of(27468))
                m.write_raw(2097151, 1076043)
                t_p = 27549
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
        if pc == 27470:  # 213: VXSC VSU
            nxt = 27471
            try:
                m.write16(116, agcmem.cpu_of(27471))
                m.write_raw(2097151, 1076046)
                t_p = 27547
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
        if pc == 27472:  # 215: VSL1 PDDL
            nxt = 27473
            try:
                m.write16(116, agcmem.cpu_of(27472))
                m.write_raw(2097151, 1076048)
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
        if pc == 27474:  # 217: COS VXSC
            nxt = 27475
            try:
                m.write16(116, agcmem.cpu_of(27474))
                m.write_raw(2097151, 1076050)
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
        if pc == 27476:  # 219: PDDL SIN
            nxt = 27477
            try:
                m.write16(116, agcmem.cpu_of(27477))
                m.write_raw(2097151, 1076052)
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
        if pc == 27478:  # 221: VXSC VSU
            nxt = 27479
            try:
                m.write16(116, agcmem.cpu_of(27479))
                m.write_raw(2097151, 1076054)
                t_p = nat.work(20, m.read16(80), 45)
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
        if pc == 27480:  # 223: VSL1
            nxt = 27481
            try:
                m.write16(116, agcmem.cpu_of(27480))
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
        if pc == 27481:  # 224: STODL  MMATRIX +6
            nxt = 27482
            try:
                m.write16(116, agcmem.cpu_of(27481))
                m.write_raw(2097151, 1076057)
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
        if pc == 27483:  # 227: SIN VXSC
            nxt = 27484
            try:
                m.write16(116, agcmem.cpu_of(27483))
                m.write_raw(2097151, 1076059)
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
        if pc == 27484:  # 228: PDDL COS
            nxt = 27485
            try:
                m.write16(116, agcmem.cpu_of(27485))
                m.write_raw(2097151, 1076060)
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
        if pc == 27486:  # 230: VXSC VAD
            nxt = 27487
            try:
                m.write16(116, agcmem.cpu_of(27487))
                m.write_raw(2097151, 1076062)
                t_p = nat.work(20, m.read16(80), 45)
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
        if pc == 27488:  # 232: VSL1 VCOMP
            nxt = 27489
            try:
                m.write16(116, agcmem.cpu_of(27488))
                m.write_raw(2097151, 1076064)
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
        if pc == 27489:  # 233: STCALL  MMATRIX
            nxt = 27490
            try:
                m.write16(116, agcmem.cpu_of(27489))
                m.write_raw(2097151, 1076065)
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
        if pc == 1075982:  # 148: (SETPD)
            nxt = 1075983
            try:
                m.write16(116, agcmem.cpu_of(27408))
                m.write_raw(2097151, 0)
                t_p = nat.work(8, m.read16(80), 45)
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
        if pc == 1075987:  # 153: (PDDL)
            nxt = 1075988
            try:
                m.write16(116, agcmem.cpu_of(27413))
                m.write_raw(2097151, 0)
                t_p = 27555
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
        if pc == 1075990:  # 156: (CALL)
            nxt = 1075991
            try:
                m.write16(116, agcmem.cpu_of(27415))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(27416)))
                t_j = 27491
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
        if pc == 1075992:  # 158: (COS)
            nxt = 1075993
            try:
                m.write16(116, agcmem.cpu_of(27416))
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
        if pc == 1075993:  # 159: (DLOAD)
            nxt = 1075994
            try:
                m.write16(116, agcmem.cpu_of(27417))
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
        if pc == 1075995:  # 161: (DLOAD)
            nxt = 1075996
            try:
                m.write16(116, agcmem.cpu_of(27420))
                m.write_raw(2097151, 0)
                t_p = 27559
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
        if pc == 1075997:  # 163: (PUSH)
            nxt = 1075998
            try:
                m.write16(116, agcmem.cpu_of(27422))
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
        if pc == 1075999:  # 165: (CALL)
            nxt = 1076000
            try:
                m.write16(116, agcmem.cpu_of(27425))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(27426)))
                t_j = 27491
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
        if pc == 1076002:  # 168: (DLOAD)
            nxt = 1076003
            try:
                m.write16(116, agcmem.cpu_of(27427))
                m.write_raw(2097151, 0)
                t_p = 27557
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
        if pc == 1076004:  # 170: (PUSH)
            nxt = 1076005
            try:
                m.write16(116, agcmem.cpu_of(27429))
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
        if pc == 1076006:  # 172: (CALL)
            nxt = 1076007
            try:
                m.write16(116, agcmem.cpu_of(27432))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(27433)))
                t_j = 27491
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
        if pc == 1076009:  # 176: (COS)
            nxt = 1076010
            try:
                m.write16(116, agcmem.cpu_of(27433))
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
        if pc == 1076012:  # 179: (SL1R)
            nxt = 1076013
            try:
                m.write16(116, agcmem.cpu_of(27437))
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
        if pc == 1076014:  # 181: (DLOAD)
            nxt = 1076015
            try:
                m.write16(116, agcmem.cpu_of(27438))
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
        if pc == 1076015:  # 182: (SL1R)
            nxt = 1076016
            try:
                m.write16(116, agcmem.cpu_of(27440))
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
        if pc == 1076017:  # 184: (DLOAD)
            nxt = 1076018
            try:
                m.write16(116, agcmem.cpu_of(27441))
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
        if pc == 1076018:  # 185: (PUSH)
            nxt = 1076019
            try:
                m.write16(116, agcmem.cpu_of(27442))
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
        if pc == 1076020:  # 187: (DLOAD)
            nxt = 1076021
            try:
                m.write16(116, agcmem.cpu_of(27445))
                m.write_raw(2097151, 0)
                t_p = nat.work(22, m.read16(80), 45)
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
        if pc == 1076022:  # 189: (DLOAD)
            nxt = 1076023
            try:
                m.write16(116, agcmem.cpu_of(27446))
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
        if pc == 1076023:  # 190: (SL1R)
            nxt = 1076024
            try:
                m.write16(116, agcmem.cpu_of(27448))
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
        if pc == 1076025:  # 192: (DLOAD)
            nxt = 1076026
            try:
                m.write16(116, agcmem.cpu_of(27450))
                m.write_raw(2097151, 0)
                t_p = nat.work(8, m.read16(80), 45)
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
        if pc == 1076027:  # 194: (SL1R)
            nxt = 1076028
            try:
                m.write16(116, agcmem.cpu_of(27452))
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
        if pc == 1076029:  # 196: (DLOAD)
            nxt = 1076030
            try:
                m.write16(116, agcmem.cpu_of(27454))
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
        if pc == 1076031:  # 198: (DCOMP)
            nxt = 1076032
            try:
                m.write16(116, agcmem.cpu_of(27456))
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
        if pc == 1076033:  # 200: (PDVL)
            nxt = 1076034
            try:
                m.write16(116, agcmem.cpu_of(27459))
                m.write_raw(2097151, 0)
                t_p = nat.work(26, m.read16(80), 45)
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
        if pc == 1076036:  # 203: (PDVL)
            nxt = 1076037
            try:
                m.write16(116, agcmem.cpu_of(27462))
                m.write_raw(2097151, 0)
                t_p = nat.work(8, m.read16(80), 45)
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
        if pc == 1076039:  # 206: (VAD)
            nxt = 1076040
            try:
                m.write16(116, agcmem.cpu_of(27464))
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
        if pc == 1076042:  # 209: (VLOAD)
            nxt = 1076043
            try:
                m.write16(116, agcmem.cpu_of(27466))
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
        if pc == 1076043:  # 210: (PDVL)
            nxt = 1076044
            try:
                m.write16(116, agcmem.cpu_of(27469))
                m.write_raw(2097151, 0)
                t_p = nat.work(26, m.read16(80), 45)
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
        if pc == 1076046:  # 213: (VSU)
            nxt = 1076047
            try:
                m.write16(116, agcmem.cpu_of(27471))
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
        if pc == 1076048:  # 215: (PDDL)
            nxt = 1076049
            try:
                m.write16(116, agcmem.cpu_of(27473))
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
        if pc == 1076050:  # 217: (VXSC)
            nxt = 1076051
            try:
                m.write16(116, agcmem.cpu_of(27475))
                m.write_raw(2097151, 0)
                t_p = nat.work(8, m.read16(80), 45)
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
        if pc == 1076052:  # 219: (SIN)
            nxt = 1076053
            try:
                m.write16(116, agcmem.cpu_of(27477))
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
        if pc == 1076054:  # 221: (VSU)
            nxt = 1076055
            try:
                m.write16(116, agcmem.cpu_of(27479))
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
        if pc == 1076057:  # 224: (DLOAD)
            nxt = 1076058
            try:
                m.write16(116, agcmem.cpu_of(27482))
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
        if pc == 1076059:  # 227: (VXSC)
            nxt = 1076060
            try:
                m.write16(116, agcmem.cpu_of(27483))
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
        if pc == 1076060:  # 228: (COS)
            nxt = 1076061
            try:
                m.write16(116, agcmem.cpu_of(27485))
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
        if pc == 1076062:  # 230: (VAD)
            nxt = 1076063
            try:
                m.write16(116, agcmem.cpu_of(27487))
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
        if pc == 1076064:  # 232: (VCOMP)
            nxt = 1076065
            try:
                m.write16(116, agcmem.cpu_of(27488))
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
        if pc == 1076065:  # 233: (CALL)
            nxt = 1076066
            try:
                m.write16(116, agcmem.cpu_of(27490))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(27491)))
                t_p = nat.work(41, m.read16(80), 45)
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

def NEWANGLE(m, pc):
    """Colossus237.PLANETARY_INERTIAL_ORIENTATION.NEWANGLE"""
    while True:
        if pc == 27491:  # 243: DLOAD SR
            nxt = 27492
            try:
                m.write16(116, agcmem.cpu_of(27492))
                m.write_raw(2097151, 1076067)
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
        if pc == 27494:  # 246: TAD TLOAD
            nxt = 27495
            try:
                m.write16(116, agcmem.cpu_of(27495))
                m.write_raw(2097151, 1076070)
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
        if pc == 27497:  # 249: STODL  TIMSUBM
            nxt = 27498
            try:
                m.write16(116, agcmem.cpu_of(27497))
                m.write_raw(2097151, 1076073)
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
        if pc == 27499:  # 251: DMP
            nxt = 27500
            try:
                m.write16(116, agcmem.cpu_of(27499))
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
        if pc == 27500:  # 252: SL* DAD
            nxt = 27501
            try:
                m.write16(116, agcmem.cpu_of(27501))
                m.write_raw(2097151, 1076076)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8325, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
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
        if pc == 27502:  # 254: PUSH SLOAD
            nxt = 27503
            try:
                m.write16(116, agcmem.cpu_of(27502))
                m.write_raw(2097151, 1076078)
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
        if pc == 27504:  # 256: SL DMP
            nxt = 27505
            try:
                m.write16(116, agcmem.cpu_of(27505))
                m.write_raw(2097151, 1076080)
                m.write16(78, ones.ext16(1161))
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
        if pc == 27507:  # 259: SL* DAD
            nxt = 27508
            try:
                m.write16(116, agcmem.cpu_of(27508))
                m.write_raw(2097151, 1076083)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8330, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 38)))))), 1023), 1024))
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
        if pc == 27509:  # 261: BOV
            nxt = 27510
            try:
                m.write16(116, agcmem.cpu_of(27510))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 27511
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    t_j = 27511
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
        if pc == 27511:  # 263: RVQ
            nxt = 27512
            try:
                m.write16(116, agcmem.cpu_of(27511))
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
        if pc == 1076067:  # 243: (SR)
            nxt = 1076068
            try:
                m.write16(116, agcmem.cpu_of(27493))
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
        if pc == 1076070:  # 246: (TLOAD)
            nxt = 1076071
            try:
                m.write16(116, agcmem.cpu_of(27496))
                m.write_raw(2097151, 0)
                t_p = 108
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
        if pc == 1076073:  # 249: (DLOAD)
            nxt = 1076074
            try:
                m.write16(116, agcmem.cpu_of(27498))
                m.write_raw(2097151, 0)
                t_p = nat.work(15, m.read16(80), 45)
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
        if pc == 1076076:  # 252: (DAD)
            nxt = 1076077
            try:
                m.write16(116, agcmem.cpu_of(27501))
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
        if pc == 1076078:  # 254: (SLOAD)
            nxt = 1076079
            try:
                m.write16(116, agcmem.cpu_of(27503))
                m.write_raw(2097151, 0)
                t_p = nat.work(14, m.read16(80), 45)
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
        if pc == 1076080:  # 256: (DMP)
            nxt = 1076081
            try:
                m.write16(116, agcmem.cpu_of(27506))
                m.write_raw(2097151, 0)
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
        if pc == 1076083:  # 259: (DAD)
            nxt = 1076084
            try:
                m.write16(116, agcmem.cpu_of(27508))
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

def DISPTARG(m, pc):
    """Colossus237.P61-P67.DISPTARG"""
    while True:
        if pc == 28043:  # 1054: STQ
            nxt = 28044
            try:
                m.write16(116, agcmem.cpu_of(28044))
                m.write_raw(2097151, 0)
                t_p = 1787
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 28045
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 28045:  # 1056: DMP DSU
            nxt = 28046
            try:
                m.write16(116, agcmem.cpu_of(28046))
                m.write_raw(2097151, 1076621)
                t_p = 27137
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
        if pc == 28048:  # 1059: STCALL  DTEAROT
            nxt = 28049
            try:
                m.write16(116, agcmem.cpu_of(28048))
                m.write_raw(2097151, 1076624)
                t_p = 1925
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
        if pc == 28050:  # 1061: CALL
            nxt = 28051
            try:
                m.write16(116, agcmem.cpu_of(28051))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(28052)))
                t_j = 28054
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
        if pc == 28052:  # 1063: GOTO
            nxt = 28053
            try:
                m.write16(116, agcmem.cpu_of(28053))
                m.write_raw(2097151, 0)
                t_p = 1787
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
        if pc == 1076621:  # 1056: (DSU)
            nxt = 1076622
            try:
                m.write16(116, agcmem.cpu_of(28047))
                m.write_raw(2097151, 0)
                t_p = 2010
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
        if pc == 1076624:  # 1059: (CALL)
            nxt = 1076625
            try:
                m.write16(116, agcmem.cpu_of(28049))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(28050)))
                t_j = 23701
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

def RPTOLONG(m, pc):
    """Colossus237.LUNAR_LANDMARK_SELECTION_FOR_CM.RPTOLONG"""
    while True:
        if pc == 29682:  # 252: STQ CALL
            nxt = 29683
            try:
                m.write16(116, agcmem.cpu_of(29683))
                m.write_raw(2097151, 1078258)
                t_p = 1233
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1078258
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 29685:  # 255: BOFF VSR2
            nxt = 29686
            try:
                m.write16(116, agcmem.cpu_of(29687))
                m.write_raw(2097151, 1078261)
                t_w = m.read16(63)
                t_on = ones.eq(ones.and16(t_w, 2048), 2048)
                if ones.eq(t_on, 0):
                    t_j = 29688
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1078261
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 29688:  # 258: STODL  ALPHAV
            nxt = 29689
            try:
                m.write16(116, agcmem.cpu_of(29688))
                m.write_raw(2097151, 1078264)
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
        if pc == 29690:  # 260: CALL
            nxt = 29691
            try:
                m.write16(116, agcmem.cpu_of(29691))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(29692)))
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
        if pc == 29692:  # 262: GOTO
            nxt = 29693
            try:
                m.write16(116, agcmem.cpu_of(29693))
                m.write_raw(2097151, 0)
                t_p = 1233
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
        if pc == 1078258:  # 252: (CALL)
            nxt = 1078259
            try:
                m.write16(116, agcmem.cpu_of(29684))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(29685)))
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
        if pc == 1078261:  # 255: (VSR2)
            nxt = 1078262
            try:
                m.write16(116, agcmem.cpu_of(29687))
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
        if pc == 1078264:  # 258: (DLOAD)
            nxt = 1078265
            try:
                m.write16(116, agcmem.cpu_of(29689))
                m.write_raw(2097151, 0)
                t_p = 30555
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

def S30_2e_1_40_rtig(m, pc):
    """Colossus237.P30,P37.S30·1@rtig"""
    while True:
        if pc == 30297:  # 265: STOVL  VGDISP
            nxt = 30298
            try:
                m.write16(116, agcmem.cpu_of(30297))
                m.write_raw(2097151, 1078873)
                t_p = 1963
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

def S30_2e_1_40_hapo(m, pc):
    """Colossus237.P30,P37.S30·1@hapo"""
    while True:
        if pc == 30308:  # 276: STODL  HPER
            nxt = 30309
            try:
                m.write16(116, agcmem.cpu_of(30308))
                m.write_raw(2097151, 1078884)
                t_p = 1269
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
        if pc == 30314:  # 282: STCALL  HAPO
            nxt = 30315
            try:
                m.write16(116, agcmem.cpu_of(30314))
                m.write_raw(2097151, 1078890)
                t_p = 1267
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

def S31_2e_1(m, pc):
    """Colossus237.P30,P37.S31·1"""
    while True:
        if pc == 30316:  # 315: STQ DLOAD
            nxt = 30317
            try:
                m.write16(116, agcmem.cpu_of(30317))
                m.write_raw(2097151, 1078892)
                t_p = 1967
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1078892
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30319:  # 318: STCALL  TDEC1
            nxt = 30320
            try:
                m.write16(116, agcmem.cpu_of(30319))
                m.write_raw(2097151, 1078895)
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
        if pc == 30321:  # 320: VLOAD PDVL
            nxt = 30322
            try:
                m.write16(116, agcmem.cpu_of(30322))
                m.write_raw(2097151, 1078897)
                t_p = 1945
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
        if pc == 30324:  # 323: CALL
            nxt = 30325
            try:
                m.write16(116, agcmem.cpu_of(30325))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30326)))
                t_j = 23242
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
        if pc == 30326:  # 325: CALL
            nxt = 30327
            try:
                m.write16(116, agcmem.cpu_of(30327))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30328)))
                t_j = 23314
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
        if pc == 30328:  # 327: CALL
            nxt = 30329
            try:
                m.write16(116, agcmem.cpu_of(30329))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30330)))
                t_j = 24044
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
        if pc == 30330:  # 329: STODL  HPER
            nxt = 30331
            try:
                m.write16(116, agcmem.cpu_of(30330))
                m.write_raw(2097151, 1078906)
                t_p = 1269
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
        if pc == 30332:  # 331: CALL
            nxt = 30333
            try:
                m.write16(116, agcmem.cpu_of(30333))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30334)))
                t_j = 23314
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
        if pc == 30334:  # 333: CALL
            nxt = 30335
            try:
                m.write16(116, agcmem.cpu_of(30335))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30336)))
                t_j = 24044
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
        if pc == 30336:  # 335: STOVL  HAPO
            nxt = 30337
            try:
                m.write16(116, agcmem.cpu_of(30336))
                m.write_raw(2097151, 1078912)
                t_p = 1267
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
        if pc == 30338:  # 338: STORE  0
            nxt = 30339
            try:
                m.write16(116, agcmem.cpu_of(30338))
                m.write_raw(2097151, 0)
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
        if pc == 30339:  # 339: SET CALL
            nxt = 30340
            try:
                m.write16(116, agcmem.cpu_of(30340))
                m.write_raw(2097151, 1078915)
                t_w = m.read16(62)
                t_on = ones.eq(ones.and16(t_w, 16), 16)
                m.write16(62, ones.or16(t_w, 16))
                nxt = 1078915
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 30342:  # 342: ABVAL
            nxt = 30343
            try:
                m.write16(116, agcmem.cpu_of(30342))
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
        if pc == 30343:  # 343: STODL  VGDISP
            nxt = 30344
            try:
                m.write16(116, agcmem.cpu_of(30343))
                m.write_raw(2097151, 1078919)
                t_p = 1963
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
        if pc == 30345:  # 345: DAD
            nxt = 30346
            try:
                m.write16(116, agcmem.cpu_of(30346))
                m.write_raw(2097151, 0)
                t_p = 1802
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
        if pc == 30347:  # 347: STCALL  TPASS4
            nxt = 30348
            try:
                m.write16(116, agcmem.cpu_of(30347))
                m.write_raw(2097151, 1078923)
                t_p = 1965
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
        if pc == 1078892:  # 315: (DLOAD)
            nxt = 1078893
            try:
                m.write16(116, agcmem.cpu_of(30318))
                m.write_raw(2097151, 0)
                t_p = 1802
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
        if pc == 1078895:  # 318: (CALL)
            nxt = 1078896
            try:
                m.write16(116, agcmem.cpu_of(30320))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30321)))
                t_j = 29619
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
        if pc == 1078897:  # 320: (PDVL)
            nxt = 1078898
            try:
                m.write16(116, agcmem.cpu_of(30323))
                m.write_raw(2097151, 0)
                t_p = 1929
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
        if pc == 1078906:  # 329: (DLOAD)
            nxt = 1078907
            try:
                m.write16(116, agcmem.cpu_of(30331))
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
        if pc == 1078912:  # 335: (VLOAD)
            nxt = 1078913
            try:
                m.write16(116, agcmem.cpu_of(30337))
                m.write_raw(2097151, 0)
                t_p = 1957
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
        if pc == 1078915:  # 339: (CALL)
            nxt = 1078916
            try:
                m.write16(116, agcmem.cpu_of(30341))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30342)))
                t_j = 8619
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
        if pc == 1078919:  # 343: (DLOAD)
            nxt = 1078920
            try:
                m.write16(116, agcmem.cpu_of(30344))
                m.write_raw(2097151, 0)
                t_p = 1810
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
        if pc == 1078923:  # 347: (CALL)
            nxt = 1078924
            try:
                m.write16(116, agcmem.cpu_of(30348))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(30349)))
                t_p = 1967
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

def ELAPTIME_40_rtedvd(m, pc):
    """Colossus237.LUNAR_LANDMARK_SELECTION_FOR_CM.ELAPTIME@rtedvd"""
    while True:
        if pc == 30476:  # 156: STQ SXA,1
            nxt = 30477
            try:
                m.write16(116, agcmem.cpu_of(30477))
                m.write_raw(2097151, 1079052)
                t_p = 1233
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1079052
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P35_2f_P75B(m, pc):
    """Colossus237.P34-P35,_P74-P75.P35/P75B"""
    while True:
        if pc == 33911:  # 428: RTB
            nxt = 33912
            try:
                m.write16(116, agcmem.cpu_of(33912))
                m.write_raw(2097151, 0)
                m.write16(116, agcmem.cpu_of(33912))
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
        if pc == 33913:  # 430: STORE  TSTRT
            nxt = 33914
            try:
                m.write16(116, agcmem.cpu_of(33913))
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
        if pc == 33914:  # 431: DAD
            nxt = 33915
            try:
                m.write16(116, agcmem.cpu_of(33915))
                m.write_raw(2097151, 0)
                t_p = 1267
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
        if pc == 33916:  # 433: STORE  TIG
            nxt = 33917
            try:
                m.write16(116, agcmem.cpu_of(33916))
                m.write_raw(2097151, 0)
                t_p = 1802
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
        if pc == 33917:  # 434: STORE  INTIME
            nxt = 33918
            try:
                m.write16(116, agcmem.cpu_of(33917))
                m.write_raw(2097151, 0)
                t_p = 1858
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
        if pc == 33918:  # 435: STCALL  TDEC1
            nxt = 33919
            try:
                m.write16(116, agcmem.cpu_of(33918))
                m.write_raw(2097151, 1082494)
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
        if pc == 33920:  # 437: CALL
            nxt = 33921
            try:
                m.write16(116, agcmem.cpu_of(33921))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(33922)))
                t_j = 34130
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
        if pc == 33922:  # 439: CALL
            nxt = 33923
            try:
                m.write16(116, agcmem.cpu_of(33923))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(33924)))
                t_j = 34140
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
        if pc == 33924:  # 441: CALL
            nxt = 33925
            try:
                m.write16(116, agcmem.cpu_of(33925))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(33926)))
                t_j = 34274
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
        if pc == 33926:  # 443: CALL
            nxt = 33927
            try:
                m.write16(116, agcmem.cpu_of(33927))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(33928)))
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
        if pc == 33928:  # 445: GOTO
            nxt = 33929
            try:
                m.write16(116, agcmem.cpu_of(33929))
                m.write_raw(2097151, 0)
                t_j = 33911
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
        if pc == 1082494:  # 435: (CALL)
            nxt = 1082495
            try:
                m.write16(116, agcmem.cpu_of(33919))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(33920)))
                t_j = 23276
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

def S34_2f_35_2e_3(m, pc):
    """Colossus237.P34-P35,_P74-P75.S34/35·3"""
    while True:
        if pc == 34191:  # 734: STQ CALL
            nxt = 34192
            try:
                m.write16(116, agcmem.cpu_of(34192))
                m.write_raw(2097151, 1082767)
                t_p = 736
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1082767
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 34194:  # 737: VLOAD VXM
            nxt = 34195
            try:
                m.write16(116, agcmem.cpu_of(34195))
                m.write_raw(2097151, 1082770)
                t_p = 1796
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
        if pc == 34197:  # 740: VSL1
            nxt = 34198
            try:
                m.write16(116, agcmem.cpu_of(34197))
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
        if pc == 34198:  # 741: STORE  DELVEET3
            nxt = 34199
            try:
                m.write16(116, agcmem.cpu_of(34198))
                m.write_raw(2097151, 0)
                t_p = 1957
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
        if pc == 34199:  # 742: VAD PDVL
            nxt = 34200
            try:
                m.write16(116, agcmem.cpu_of(34200))
                m.write_raw(2097151, 1082775)
                t_p = 1893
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
        if pc == 34202:  # 745: PDDL PDDL
            nxt = 34203
            try:
                m.write16(116, agcmem.cpu_of(34203))
                m.write_raw(2097151, 1082778)
                t_p = 1802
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
        if pc == 34205:  # 748: PDDL PUSH
            nxt = 34206
            try:
                m.write16(116, agcmem.cpu_of(34206))
                m.write_raw(2097151, 1082781)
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
        if pc == 34207:  # 750: CALL
            nxt = 34208
            try:
                m.write16(116, agcmem.cpu_of(34208))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(34209)))
                t_j = 34246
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
        if pc == 34209:  # 752: VLOAD
            nxt = 34210
            try:
                m.write16(116, agcmem.cpu_of(34210))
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
        if pc == 34211:  # 754: STORE  RTARG
            nxt = 34212
            try:
                m.write16(116, agcmem.cpu_of(34211))
                m.write_raw(2097151, 0)
                t_p = 1804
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
        if pc == 1082767:  # 734: (CALL)
            nxt = 1082768
            try:
                m.write16(116, agcmem.cpu_of(34193))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(34194)))
                t_j = 34231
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
        if pc == 1082770:  # 737: (VXM)
            nxt = 1082771
            try:
                m.write16(116, agcmem.cpu_of(34196))
                m.write_raw(2097151, 0)
                t_p = nat.work(0, m.read16(80), 45)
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
        if pc == 1082775:  # 742: (PDVL)
            nxt = 1082776
            try:
                m.write16(116, agcmem.cpu_of(34201))
                m.write_raw(2097151, 0)
                t_p = 1887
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
        if pc == 1082778:  # 745: (PDDL)
            nxt = 1082779
            try:
                m.write16(116, agcmem.cpu_of(34204))
                m.write_raw(2097151, 0)
                t_p = 1965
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
        if pc == 1082781:  # 748: (PUSH)
            nxt = 1082782
            try:
                m.write16(116, agcmem.cpu_of(34206))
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

def P30_2f_P31(m, pc):
    """Colossus237.P30,P37.P30/P31"""
    while True:
        if pc == 34718:  # 138: XCH Q
            nxt = 34719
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
        if pc == 34719:  # 139: TS P30/31RT
            nxt = 34720
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(948), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 34721
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 34720:  # 140: TC UPFLAG
            nxt = 34721
            try:
                m.charge(1)
                m.write16(2, 1953)
                nxt = m.jump(m.addr(2845))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 34722:  # 142: TC UPFLAG
            nxt = 34723
            try:
                m.charge(1)
                m.write16(2, 1955)
                nxt = m.jump(m.addr(2845))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 34724:  # 144: CAF V06N33
            nxt = 34725
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2002)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 34725:  # 145: TC BANKCALL
            nxt = 34726
            try:
                m.charge(1)
                m.write16(2, 1958)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 34727:  # 147: TCF GOTOPOOH
            nxt = 34728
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
        if pc == 34728:  # 148: TC P30/31RT
            nxt = 34729
            try:
                m.charge(1)
                m.write16(2, 1961)
                nxt = m.jump(m.addr(948))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 34729:  # 149: TCF P30/P31 +4
            nxt = 34730
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1954))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 34730:  # 150: TC PHASCHNG
            nxt = 34731
            try:
                m.charge(1)
                m.write16(2, 1963)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 34732:  # 152: TC ENDOFJOB
            nxt = 34733
            try:
                m.charge(1)
                m.write16(2, 1965)
                nxt = m.jump(m.addr(2634))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PARAM30_40_p30_5f_31rt(m, pc):
    """Colossus237.P30,P37.PARAM30@p30_31rt"""
    while True:
        if pc == 34742:  # 164: TS P30/31RT
            nxt = 34743
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(948), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 34744
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NEXUS(m, pc):
    """Colossus237.TPI_SEARCH.NEXUS"""
    while True:
        if pc == 35134:  # 377: STODL  NN1
            nxt = 35135
            try:
                m.write16(116, agcmem.cpu_of(35134))
                m.write_raw(2097151, 1083710)
                t_p = 1957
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
        if pc == 35136:  # 379: STCALL  POSTTPI
            nxt = 35137
            try:
                m.write16(116, agcmem.cpu_of(35136))
                m.write_raw(2097151, 1083712)
                t_p = 1440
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
        if pc == 1083710:  # 377: (DLOAD)
            nxt = 1083711
            try:
                m.write16(116, agcmem.cpu_of(35135))
                m.write_raw(2097151, 0)
                t_p = 1428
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
        if pc == 1083712:  # 379: (CALL)
            nxt = 1083713
            try:
                m.write16(116, agcmem.cpu_of(35137))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(35138)))
                t_p = 1967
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

def CALCGRAV(m, pc):
    """Colossus237.SERVICER207.CALCGRAV"""
    while True:
        if pc == 36528:  # 722: UNIT PUSH
            nxt = 36529
            try:
                m.write16(116, agcmem.cpu_of(36528))
                m.write_raw(2097151, 1085104)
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
        if pc == 36529:  # 723: STORE  UNITR
            nxt = 36530
            try:
                m.write16(116, agcmem.cpu_of(36529))
                m.write_raw(2097151, 0)
                t_p = 1007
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
        if pc == 36530:  # 724: LXC,1 SLOAD
            nxt = 36531
            try:
                m.write16(116, agcmem.cpu_of(36531))
                m.write_raw(2097151, 1085106)
                t_p = 2022
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(ones.corr15(m.read16(agcmem.cpu_of(t_p))))))
                nxt = 1085106
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 36533:  # 727: BMN VLOAD
            nxt = 36534
            try:
                m.write16(116, agcmem.cpu_of(36534))
                m.write_raw(2097151, 1085109)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 36556
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1085109
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 36535:  # 729: DOT PUSH
            nxt = 36536
            try:
                m.write16(116, agcmem.cpu_of(36536))
                m.write_raw(2097151, 1085111)
                t_p = 971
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
        if pc == 36537:  # 731: DSQ BDSU
            nxt = 36538
            try:
                m.write16(116, agcmem.cpu_of(36537))
                m.write_raw(2097151, 1085113)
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
        if pc == 36539:  # 733: PDDL DDV
            nxt = 36540
            try:
                m.write16(116, agcmem.cpu_of(36540))
                m.write_raw(2097151, 1085115)
                t_p = 36599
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
        if pc == 36542:  # 736: STORE  32D
            nxt = 36543
            try:
                m.write16(116, agcmem.cpu_of(36542))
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
        if pc == 36543:  # 737: DMP DMP
            nxt = 36544
            try:
                m.write16(116, agcmem.cpu_of(36544))
                m.write_raw(2097151, 1085119)
                t_p = 36601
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
        if pc == 36545:  # 739: VXSC PDDL
            nxt = 36546
            try:
                m.write16(116, agcmem.cpu_of(36546))
                m.write_raw(2097151, 1085121)
                t_p = 1007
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
        if pc == 36547:  # 741: DMP DMP
            nxt = 36548
            try:
                m.write16(116, agcmem.cpu_of(36548))
                m.write_raw(2097151, 1085123)
                t_p = 36603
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
        if pc == 36550:  # 744: VXSC VAD
            nxt = 36551
            try:
                m.write16(116, agcmem.cpu_of(36551))
                m.write_raw(2097151, 1085126)
                t_p = 971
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
        if pc == 36552:  # 746: STADR
            nxt = 36553
            try:
                m.write16(116, agcmem.cpu_of(36552))
                m.write_raw(2097151, 0)
                nxt = 36553
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 36553:  # 747: STORE  GOBL1/2
            nxt = 36554
            try:
                m.write16(116, agcmem.cpu_of(36553))
                m.write_raw(2097151, 0)
                t_p = 685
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
        if pc == 36554:  # 748: VAD PUSH
            nxt = 36555
            try:
                m.write16(116, agcmem.cpu_of(36555))
                m.write_raw(2097151, 1085130)
                t_p = 1007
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
        if pc == 1085104:  # 722: (PUSH)
            nxt = 1085105
            try:
                m.write16(116, agcmem.cpu_of(36528))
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
        if pc == 1085106:  # 724: (SLOAD)
            nxt = 1085107
            try:
                m.write16(116, agcmem.cpu_of(36532))
                m.write_raw(2097151, 0)
                t_p = nat.work(38, m.read16(80), 45)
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
        if pc == 1085109:  # 727: (VLOAD)
            nxt = 1085110
            try:
                m.write16(116, agcmem.cpu_of(36534))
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
        if pc == 1085111:  # 729: (PUSH)
            nxt = 1085112
            try:
                m.write16(116, agcmem.cpu_of(36536))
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
        if pc == 1085113:  # 731: (BDSU)
            nxt = 1085114
            try:
                m.write16(116, agcmem.cpu_of(36538))
                m.write_raw(2097151, 0)
                t_p = 36597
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
        if pc == 1085115:  # 733: (DDV)
            nxt = 1085116
            try:
                m.write16(116, agcmem.cpu_of(36541))
                m.write_raw(2097151, 0)
                t_p = nat.work(34, m.read16(80), 45)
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
        if pc == 1085119:  # 737: (DMP)
            nxt = 1085120
            try:
                m.write16(116, agcmem.cpu_of(36544))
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
        if pc == 1085121:  # 739: (PDDL)
            nxt = 1085122
            try:
                m.write16(116, agcmem.cpu_of(36546))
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
        if pc == 1085123:  # 741: (DMP)
            nxt = 1085124
            try:
                m.write16(116, agcmem.cpu_of(36549))
                m.write_raw(2097151, 0)
                t_p = nat.work(32, m.read16(80), 45)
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
        if pc == 1085126:  # 744: (VAD)
            nxt = 1085127
            try:
                m.write16(116, agcmem.cpu_of(36551))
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
        if pc == 1085130:  # 748: (PUSH)
            nxt = 1085131
            try:
                m.write16(116, agcmem.cpu_of(36555))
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

def ITISMOON(m, pc):
    """Colossus237.SERVICER207.ITISMOON"""
    while True:
        if pc == 36556:  # 750: DLOAD NORM
            nxt = 36557
            try:
                m.write16(116, agcmem.cpu_of(36557))
                m.write_raw(2097151, 1085132)
                t_p = nat.work(34, m.read16(80), 45)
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
        if pc == 36559:  # 753: BDDV* SLR*
            nxt = 36560
            try:
                m.write16(116, agcmem.cpu_of(36560))
                m.write_raw(2097151, 1085135)
                t_p = nat.work(nat.sub(36591, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 36562:  # 757: VXSC STADR
            nxt = 36563
            try:
                m.write16(116, agcmem.cpu_of(36562))
                m.write_raw(2097151, 1085138)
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
        if pc == 36563:  # 758: STORE  GDT1/2
            nxt = 36564
            try:
                m.write16(116, agcmem.cpu_of(36563))
                m.write_raw(2097151, 0)
                t_p = 679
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
        if pc == 36564:  # 759: RVQ
            nxt = 36565
            try:
                m.write16(116, agcmem.cpu_of(36564))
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
        if pc == 1085132:  # 750: (NORM)
            nxt = 1085133
            try:
                m.write16(116, agcmem.cpu_of(36558))
                m.write_raw(2097151, 0)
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
        if pc == 1085135:  # 753: (SLR)
            nxt = 1085136
            try:
                m.write16(116, agcmem.cpu_of(36561))
                m.write_raw(2097151, 0)
                m.write16(78, ones.or16(ones.and16(ones.ext16(ones.add15(8832, ones.neg15(ones.corr15(m.read16(nat.add(m.read16(80), 39)))))), 1023), 1024))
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
        if pc == 1085138:  # 757: (STADR)
            nxt = 1085139
            try:
                m.write16(116, agcmem.cpu_of(36562))
                m.write_raw(2097151, 0)
                nxt = 36563
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CALCRVG(m, pc):
    """Colossus237.SERVICER207.CALCRVG"""
    while True:
        if pc == 36565:  # 761: VLOAD VXSC
            nxt = 36566
            try:
                m.write16(116, agcmem.cpu_of(36566))
                m.write_raw(2097151, 1085141)
                t_p = 626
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
        if pc == 36568:  # 764: VXM VSL1
            nxt = 36569
            try:
                m.write16(116, agcmem.cpu_of(36569))
                m.write_raw(2097151, 1085144)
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
        if pc == 36570:  # 766: STORE  DELVREF
            nxt = 36571
            try:
                m.write16(116, agcmem.cpu_of(36570))
                m.write_raw(2097151, 0)
                t_p = 1818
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
        if pc == 36571:  # 767: VSR1 PUSH
            nxt = 36572
            try:
                m.write16(116, agcmem.cpu_of(36571))
                m.write_raw(2097151, 1085147)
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
        if pc == 36572:  # 768: VAD PUSH
            nxt = 36573
            try:
                m.write16(116, agcmem.cpu_of(36573))
                m.write_raw(2097151, 1085148)
                t_p = 646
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
        if pc == 36574:  # 770: VAD VXSC
            nxt = 36575
            try:
                m.write16(116, agcmem.cpu_of(36575))
                m.write_raw(2097151, 1085150)
                t_p = 638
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
        if pc == 36577:  # 773: VAD STQ
            nxt = 36578
            try:
                m.write16(116, agcmem.cpu_of(36578))
                m.write_raw(2097151, 1085153)
                t_p = 632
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
        if pc == 36580:  # 776: STCALL  RN1
            nxt = 36581
            try:
                m.write16(116, agcmem.cpu_of(36580))
                m.write_raw(2097151, 1085156)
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
        if pc == 36582:  # 779: VAD VAD
            nxt = 36583
            try:
                m.write16(116, agcmem.cpu_of(36582))
                m.write_raw(2097151, 1085158)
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
        if pc == 36583:  # 780: VAD
            nxt = 36584
            try:
                m.write16(116, agcmem.cpu_of(36584))
                m.write_raw(2097151, 0)
                t_p = 638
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
        if pc == 36585:  # 782: STCALL  VN1
            nxt = 36586
            try:
                m.write16(116, agcmem.cpu_of(36585))
                m.write_raw(2097151, 1085161)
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
        if pc == 1085141:  # 761: (VXSC)
            nxt = 1085142
            try:
                m.write16(116, agcmem.cpu_of(36567))
                m.write_raw(2097151, 0)
                t_p = 36589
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
        if pc == 1085144:  # 764: (VSL1)
            nxt = 1085145
            try:
                m.write16(116, agcmem.cpu_of(36569))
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
        if pc == 1085147:  # 767: (PUSH)
            nxt = 1085148
            try:
                m.write16(116, agcmem.cpu_of(36571))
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
        if pc == 1085148:  # 768: (PUSH)
            nxt = 1085149
            try:
                m.write16(116, agcmem.cpu_of(36573))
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
        if pc == 1085150:  # 770: (VXSC)
            nxt = 1085151
            try:
                m.write16(116, agcmem.cpu_of(36576))
                m.write_raw(2097151, 0)
                t_p = 36595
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
        if pc == 1085153:  # 773: (STQ)
            nxt = 1085154
            try:
                m.write16(116, agcmem.cpu_of(36579))
                m.write_raw(2097151, 0)
                t_p = nat.work(31, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 36580
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1085156:  # 776: (CALL)
            nxt = 1085157
            try:
                m.write16(116, agcmem.cpu_of(36581))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(36582)))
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
        if pc == 1085158:  # 779: (VAD)
            nxt = 1085159
            try:
                m.write16(116, agcmem.cpu_of(36582))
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
        if pc == 1085161:  # 782: (CALL)
            nxt = 1085162
            try:
                m.write16(116, agcmem.cpu_of(36586))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(36587)))
                t_p = nat.work(31, m.read16(80), 45)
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
