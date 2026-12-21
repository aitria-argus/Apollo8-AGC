"""@split（IR から書き出した。言語だけを変えた写し）。"""

from agcir_runtime import agcmem, nat, ones
from agcir_runtime.machine import Hole
from . import _generic


class _Out(Exception):
    pass


def STARTENT(m, pc):
    """Colossus237.REENTRY_CONTROL.STARTENT"""
    while True:
        if pc == 25600:  # 36: EXIT
            nxt = 25601
            try:
                m.write16(116, agcmem.cpu_of(25600))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 25601
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25601:  # 39: CS ENTMASK
            nxt = 25602
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(1099))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25602:  # 42: INHINT
            nxt = 25603
            try:
                m.charge(1)
                m.effect('interrupts', 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25603:  # 43: MASK CM/FLAGS
            nxt = 25604
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(66))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25604:  # 50: AD ENTRYSW
            nxt = 25605
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1100))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25605:  # 51: TS CM/FLAGS
            nxt = 25606
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(66), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 25607
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25606:  # 53: RELINT
            nxt = 25607
            try:
                m.charge(1)
                m.effect('interrupts', 1)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25607:  # 55: TC INTPRET
            nxt = 25608
            try:
                m.charge(1)
                m.write16(2, 1032)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25608:  # 57: SLOAD
            nxt = 25609
            try:
                m.write16(116, agcmem.cpu_of(25609))
                m.write_raw(2097151, 0)
                t_p = 1544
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
        if pc == 25610:  # 59: STORE  LOD
            nxt = 25611
            try:
                m.write16(116, agcmem.cpu_of(25610))
                m.write_raw(2097151, 0)
                t_p = 1941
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
        if pc == 25611:  # 61: SLOAD
            nxt = 25612
            try:
                m.write16(116, agcmem.cpu_of(25612))
                m.write_raw(2097151, 0)
                t_p = 1543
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
        if pc == 25613:  # 63: STORE  LAD
            nxt = 25614
            try:
                m.write16(116, agcmem.cpu_of(25613))
                m.write_raw(2097151, 0)
                t_p = 1939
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
        if pc == 25614:  # 65: DMP
            nxt = 25615
            try:
                m.write16(116, agcmem.cpu_of(25615))
                m.write_raw(2097151, 0)
                t_p = 27343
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
        if pc == 25616:  # 67: STODL  L/DCMINR
            nxt = 25617
            try:
                m.write16(116, agcmem.cpu_of(25616))
                m.write_raw(2097151, 1074192)
                t_p = 1943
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
        if pc == 25618:  # 69: DMP SR1
            nxt = 25619
            try:
                m.write16(116, agcmem.cpu_of(25619))
                m.write_raw(2097151, 1074194)
                t_p = 1939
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
        if pc == 25620:  # 72: STODL  KLAT
            nxt = 25621
            try:
                m.write16(116, agcmem.cpu_of(25620))
                m.write_raw(2097151, 1074196)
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
        if pc == 25622:  # 74: STODL  Q7
            nxt = 25623
            try:
                m.write16(116, agcmem.cpu_of(25622))
                m.write_raw(2097151, 1074198)
                t_p = 1660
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
        if pc == 25624:  # 76: STODL  FACTOR
            nxt = 25625
            try:
                m.write16(116, agcmem.cpu_of(25624))
                m.write_raw(2097151, 1074200)
                t_p = 1931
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
        if pc == 25626:  # 78: SIGN DCOMP
            nxt = 25627
            try:
                m.write16(116, agcmem.cpu_of(25627))
                m.write_raw(2097151, 1074202)
                t_p = 1750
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
        if pc == 25628:  # 80: STCALL  L/D
            nxt = 25629
            try:
                m.write16(116, agcmem.cpu_of(25628))
                m.write_raw(2097151, 1074204)
                t_p = 1947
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
        if pc == 25630:  # 83: VLOAD VXV
            nxt = 25631
            try:
                m.write16(116, agcmem.cpu_of(25631))
                m.write_raw(2097151, 1074206)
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
        if pc == 25633:  # 86: UNIT DOT
            nxt = 25634
            try:
                m.write16(116, agcmem.cpu_of(25633))
                m.write_raw(2097151, 1074209)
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
        if pc == 25635:  # 88: STORE  LATANG
            nxt = 25636
            try:
                m.write16(116, agcmem.cpu_of(25635))
                m.write_raw(2097151, 0)
                t_p = 1981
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
        if pc == 25636:  # 89: DCOMP RTB
            nxt = 25637
            try:
                m.write16(116, agcmem.cpu_of(25636))
                m.write_raw(2097151, 1074212)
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
        if pc == 25638:  # 91: STODL  K2ROLL
            nxt = 25639
            try:
                m.write16(116, agcmem.cpu_of(25638))
                m.write_raw(2097151, 1074214)
                t_p = 1955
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
        if pc == 25640:  # 94: DMP DAD
            nxt = 25641
            try:
                m.write16(116, agcmem.cpu_of(25641))
                m.write_raw(2097151, 1074216)
                t_p = 27263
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
        if pc == 25643:  # 97: STORE  Q2
            nxt = 25644
            try:
                m.write16(116, agcmem.cpu_of(25643))
                m.write_raw(2097151, 0)
                t_p = 1993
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
        if pc == 25644:  # 99: SSP SSP
            nxt = 25645
            try:
                m.write16(116, agcmem.cpu_of(25646))
                m.write_raw(2097151, 1074220)
                t_p = 1957
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(21680))
                nxt = 1074220
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25649:  # 105: RTB
            nxt = 25650
            try:
                m.write16(116, agcmem.cpu_of(25650))
                m.write_raw(2097151, 0)
                m.write16(116, agcmem.cpu_of(25650))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 26499
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074192:  # 67: (DLOAD)
            nxt = 1074193
            try:
                m.write16(116, agcmem.cpu_of(25617))
                m.write_raw(2097151, 0)
                t_p = 27236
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
        if pc == 1074194:  # 69: (SR1)
            nxt = 1074195
            try:
                m.write16(116, agcmem.cpu_of(25619))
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
        if pc == 1074196:  # 72: (DLOAD)
            nxt = 1074197
            try:
                m.write16(116, agcmem.cpu_of(25621))
                m.write_raw(2097151, 0)
                t_p = 27261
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
        if pc == 1074198:  # 74: (DLOAD)
            nxt = 1074199
            try:
                m.write16(116, agcmem.cpu_of(25623))
                m.write_raw(2097151, 0)
                t_p = 28379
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
        if pc == 1074200:  # 76: (DLOAD)
            nxt = 1074201
            try:
                m.write16(116, agcmem.cpu_of(25625))
                m.write_raw(2097151, 0)
                t_p = 1939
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
        if pc == 1074202:  # 78: (DCOMP)
            nxt = 1074203
            try:
                m.write16(116, agcmem.cpu_of(25627))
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
        if pc == 1074204:  # 80: (CALL)
            nxt = 1074205
            try:
                m.write16(116, agcmem.cpu_of(25629))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(25630)))
                t_j = 25651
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
        if pc == 1074206:  # 83: (VXV)
            nxt = 1074207
            try:
                m.write16(116, agcmem.cpu_of(25632))
                m.write_raw(2097151, 0)
                t_p = 1007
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
        if pc == 1074209:  # 86: (DOT)
            nxt = 1074210
            try:
                m.write16(116, agcmem.cpu_of(25634))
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
        if pc == 1074212:  # 89: (RTB)
            nxt = 1074213
            try:
                m.write16(116, agcmem.cpu_of(25637))
                m.write_raw(2097151, 0)
                m.write16(116, agcmem.cpu_of(25637))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 23495
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074214:  # 91: (DLOAD)
            nxt = 1074215
            try:
                m.write16(116, agcmem.cpu_of(25639))
                m.write_raw(2097151, 0)
                t_p = 1939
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
        if pc == 1074216:  # 94: (DAD)
            nxt = 1074217
            try:
                m.write16(116, agcmem.cpu_of(25642))
                m.write_raw(2097151, 0)
                t_p = 27265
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
        if pc == 1074220:  # 99: (SSP)
            nxt = 1074221
            try:
                m.write16(116, agcmem.cpu_of(25648))
                m.write_raw(2097151, 0)
                t_p = 1748
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(21581))
                nxt = 25649
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SCALEPOP(m, pc):
    """Colossus237.REENTRY_CONTROL.SCALEPOP"""
    while True:
        if pc == 25677:  # 144: CALL
            nxt = 25678
            try:
                m.write16(116, agcmem.cpu_of(25678))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(25679)))
                t_j = 25685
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
        if pc == 25679:  # 147: EXIT
            nxt = 25680
            try:
                m.write16(116, agcmem.cpu_of(25679))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 25680
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def REFAZE10(m, pc):
    """Colossus237.REENTRY_CONTROL.REFAZE10"""
    while True:
        if pc == 25680:  # 149: TC PHASCHNG
            nxt = 25681
            try:
                m.charge(1)
                m.write16(2, 1105)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25682:  # 152: TC INTPRET
            nxt = 25683
            try:
                m.charge(1)
                m.write16(2, 1107)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25683:  # 157: GOTO
            nxt = 25684
            try:
                m.write16(116, agcmem.cpu_of(25684))
                m.write_raw(2097151, 0)
                t_p = 1957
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

def TARGETNG(m, pc):
    """Colossus237.REENTRY_CONTROL.TARGETNG"""
    while True:
        if pc == 25685:  # 204: BOFF VLOAD
            nxt = 25686
            try:
                m.write16(116, agcmem.cpu_of(25687))
                m.write_raw(2097151, 1074261)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 256), 256)
                if ones.eq(t_on, 0):
                    t_j = 25691
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074261
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25689:  # 209: VCOMP GOTO
            nxt = 25690
            try:
                m.write16(116, agcmem.cpu_of(25689))
                m.write_raw(2097151, 1074265)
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
        if pc == 1074261:  # 204: (VLOAD)
            nxt = 1074262
            try:
                m.write16(116, agcmem.cpu_of(25688))
                m.write_raw(2097151, 0)
                t_p = 1877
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
        if pc == 1074265:  # 209: (GOTO)
            nxt = 1074266
            try:
                m.write16(116, agcmem.cpu_of(25690))
                m.write_raw(2097151, 0)
                t_j = 25694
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

def GETVEL(m, pc):
    """Colossus237.REENTRY_CONTROL.GETVEL"""
    while True:
        if pc == 25691:  # 212: VLOAD VXSC
            nxt = 25692
            try:
                m.write16(116, agcmem.cpu_of(25692))
                m.write_raw(2097151, 1074267)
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
        if pc == 25694:  # 215: STORE  VEL
            nxt = 25695
            try:
                m.write16(116, agcmem.cpu_of(25694))
                m.write_raw(2097151, 0)
                t_p = 1869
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
        if pc == 1074267:  # 212: (VXSC)
            nxt = 1074268
            try:
                m.write16(116, agcmem.cpu_of(25693))
                m.write_raw(2097151, 0)
                t_p = 27287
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

def GETUNITV(m, pc):
    """Colossus237.REENTRY_CONTROL.GETUNITV"""
    while True:
        if pc == 25695:  # 217: UNIT STQ
            nxt = 25696
            try:
                m.write16(116, agcmem.cpu_of(25695))
                m.write_raw(2097151, 1074271)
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
        if pc == 25697:  # 219: STODL  UNITV
            nxt = 25698
            try:
                m.write16(116, agcmem.cpu_of(25697))
                m.write_raw(2097151, 1074273)
                t_p = 1863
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
        if pc == 25699:  # 221: STORE  VSQUARE
            nxt = 25700
            try:
                m.write16(116, agcmem.cpu_of(25699))
                m.write_raw(2097151, 0)
                t_p = 1937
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
        if pc == 25700:  # 223: DSU
            nxt = 25701
            try:
                m.write16(116, agcmem.cpu_of(25701))
                m.write_raw(2097151, 0)
                t_p = 27345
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
        if pc == 25702:  # 225: STODL  LEQ
            nxt = 25703
            try:
                m.write16(116, agcmem.cpu_of(25702))
                m.write_raw(2097151, 1074278)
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
        if pc == 25704:  # 228: STOVL  V
            nxt = 25705
            try:
                m.write16(116, agcmem.cpu_of(25704))
                m.write_raw(2097151, 1074280)
                t_p = 1979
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
        if pc == 25706:  # 231: DOT SL1
            nxt = 25707
            try:
                m.write16(116, agcmem.cpu_of(25707))
                m.write_raw(2097151, 1074282)
                t_p = 1007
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
        if pc == 25708:  # 233: STOVL  RDOT
            nxt = 25709
            try:
                m.write16(116, agcmem.cpu_of(25708))
                m.write_raw(2097151, 1074284)
                t_p = 1983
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
        if pc == 25710:  # 236: ABVAL DMP
            nxt = 25711
            try:
                m.write16(116, agcmem.cpu_of(25710))
                m.write_raw(2097151, 1074286)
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
        if pc == 25712:  # 238: SL1 BZE
            nxt = 25713
            try:
                m.write16(116, agcmem.cpu_of(25712))
                m.write_raw(2097151, 1074288)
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
        if pc == 1074271:  # 217: (STQ)
            nxt = 1074272
            try:
                m.write16(116, agcmem.cpu_of(25696))
                m.write_raw(2097151, 0)
                t_p = 1787
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 25697
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074273:  # 219: (DLOAD)
            nxt = 1074274
            try:
                m.write16(116, agcmem.cpu_of(25698))
                m.write_raw(2097151, 0)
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
        if pc == 1074278:  # 225: (DLOAD)
            nxt = 1074279
            try:
                m.write16(116, agcmem.cpu_of(25703))
                m.write_raw(2097151, 0)
                t_p = nat.work(36, m.read16(80), 45)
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
        if pc == 1074280:  # 228: (VLOAD)
            nxt = 1074281
            try:
                m.write16(116, agcmem.cpu_of(25705))
                m.write_raw(2097151, 0)
                t_p = 1869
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
        if pc == 1074282:  # 231: (SL1)
            nxt = 1074283
            try:
                m.write16(116, agcmem.cpu_of(25707))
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
        if pc == 1074284:  # 233: (VLOAD)
            nxt = 1074285
            try:
                m.write16(116, agcmem.cpu_of(25709))
                m.write_raw(2097151, 0)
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
        if pc == 1074286:  # 236: (DMP)
            nxt = 1074287
            try:
                m.write16(116, agcmem.cpu_of(25711))
                m.write_raw(2097151, 0)
                t_p = 27289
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
        if pc == 1074288:  # 238: (BZE)
            nxt = 1074289
            try:
                m.write16(116, agcmem.cpu_of(25713))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), 0):
                    t_j = 27226
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 25714
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DSTORE(m, pc):
    """Colossus237.REENTRY_CONTROL.DSTORE"""
    while True:
        if pc == 25714:  # 240: STOVL  D
            nxt = 25715
            try:
                m.write16(116, agcmem.cpu_of(25714))
                m.write_raw(2097151, 1074290)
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
        if pc == 25716:  # 242: VXV UNIT
            nxt = 25717
            try:
                m.write16(116, agcmem.cpu_of(25717))
                m.write_raw(2097151, 1074292)
                t_p = 1007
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
        if pc == 25718:  # 245: STORE  UNI
            nxt = 25719
            try:
                m.write16(116, agcmem.cpu_of(25718))
                m.write_raw(2097151, 0)
                t_p = 1857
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
        if pc == 25719:  # 247: BOFF DLOAD
            nxt = 25720
            try:
                m.write16(116, agcmem.cpu_of(25721))
                m.write_raw(2097151, 1074295)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 256), 256)
                if ones.eq(t_on, 0):
                    t_j = 27195
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074295
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074290:  # 240: (VLOAD)
            nxt = 1074291
            try:
                m.write16(116, agcmem.cpu_of(25715))
                m.write_raw(2097151, 0)
                t_p = 1869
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
        if pc == 1074292:  # 242: (UNIT)
            nxt = 1074293
            try:
                m.write16(116, agcmem.cpu_of(25717))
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
        if pc == 1074295:  # 247: (DLOAD)
            nxt = 1074296
            try:
                m.write16(116, agcmem.cpu_of(25722))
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

def UPDATERT(m, pc):
    """Colossus237.REENTRY_CONTROL.UPDATERT"""
    while True:
        if pc == 25723:  # 251: DSU DAD
            nxt = 25724
            try:
                m.write16(116, agcmem.cpu_of(25724))
                m.write_raw(2097151, 1074299)
                t_p = 1875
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
        if pc == 25726:  # 255: STCALL  DTEAROT
            nxt = 25727
            try:
                m.write16(116, agcmem.cpu_of(25726))
                m.write_raw(2097151, 1074302)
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
        if pc == 25728:  # 258: DOT SETPD
            nxt = 25729
            try:
                m.write16(116, agcmem.cpu_of(25729))
                m.write_raw(2097151, 1074304)
                t_p = 1857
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
        if pc == 25731:  # 261: STOVL  LATANG
            nxt = 25732
            try:
                m.write16(116, agcmem.cpu_of(25731))
                m.write_raw(2097151, 1074307)
                t_p = 1981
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
        if pc == 25733:  # 264: CLEAR
            nxt = 25734
            try:
                m.write16(116, agcmem.cpu_of(25734))
                m.write_raw(2097151, 0)
                t_w = m.read16(67)
                t_on = ones.eq(ones.and16(t_w, 128), 128)
                m.write16(67, ones.and16(t_w, 65407))
                nxt = 25735
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25735:  # 266: VXV DOT
            nxt = 25736
            try:
                m.write16(116, agcmem.cpu_of(25736))
                m.write_raw(2097151, 1074311)
                t_p = 1007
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
        if pc == 25738:  # 269: BPL SET
            nxt = 25739
            try:
                m.write16(116, agcmem.cpu_of(25739))
                m.write_raw(2097151, 1074314)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 25741
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074314
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25741:  # 273: VLOAD
            nxt = 25742
            try:
                m.write16(116, agcmem.cpu_of(25742))
                m.write_raw(2097151, 0)
                t_p = 1851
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
        if pc == 1074299:  # 251: (DAD)
            nxt = 1074300
            try:
                m.write16(116, agcmem.cpu_of(25725))
                m.write_raw(2097151, 0)
                t_p = 644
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
        if pc == 1074302:  # 255: (CALL)
            nxt = 1074303
            try:
                m.write16(116, agcmem.cpu_of(25727))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(25728)))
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
        if pc == 1074304:  # 258: (SETPD)
            nxt = 1074305
            try:
                m.write16(116, agcmem.cpu_of(25730))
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
        if pc == 1074307:  # 261: (VLOAD)
            nxt = 1074308
            try:
                m.write16(116, agcmem.cpu_of(25732))
                m.write_raw(2097151, 0)
                t_p = 1851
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
        if pc == 1074311:  # 266: (DOT)
            nxt = 1074312
            try:
                m.write16(116, agcmem.cpu_of(25737))
                m.write_raw(2097151, 0)
                t_p = 1857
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
        if pc == 1074314:  # 269: (SET)
            nxt = 1074315
            try:
                m.write16(116, agcmem.cpu_of(25740))
                m.write_raw(2097151, 0)
                t_w = m.read16(67)
                t_on = ones.eq(ones.and16(t_w, 128), 128)
                m.write16(67, ones.or16(t_w, 128))
                nxt = 25741
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def GETANGLE(m, pc):
    """Colossus237.REENTRY_CONTROL.GETANGLE"""
    while True:
        if pc == 25743:  # 275: DOT DSU
            nxt = 25744
            try:
                m.write16(116, agcmem.cpu_of(25744))
                m.write_raw(2097151, 1074319)
                t_p = 1007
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
        if pc == 25746:  # 278: BPL DAD
            nxt = 25747
            try:
                m.write16(116, agcmem.cpu_of(25747))
                m.write_raw(2097151, 1074322)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 27229
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074322
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25749:  # 281: SL1 ACOS
            nxt = 25750
            try:
                m.write16(116, agcmem.cpu_of(25749))
                m.write_raw(2097151, 1074325)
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
        if pc == 1074319:  # 275: (DSU)
            nxt = 1074320
            try:
                m.write16(116, agcmem.cpu_of(25745))
                m.write_raw(2097151, 0)
                t_p = 27249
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
        if pc == 1074322:  # 278: (DAD)
            nxt = 1074323
            try:
                m.write16(116, agcmem.cpu_of(25748))
                m.write_raw(2097151, 0)
                t_p = 27249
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
        if pc == 1074325:  # 281: (ACOS)
            nxt = 1074326
            try:
                m.write16(116, agcmem.cpu_of(25749))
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

def THETDONE(m, pc):
    """Colossus237.REENTRY_CONTROL.THETDONE"""
    while True:
        if pc == 25750:  # 282: STORE  THETAH
            nxt = 25751
            try:
                m.write16(116, agcmem.cpu_of(25750))
                m.write_raw(2097151, 0)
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
        if pc == 25751:  # 285: BON DCOMP
            nxt = 25752
            try:
                m.write16(116, agcmem.cpu_of(25753))
                m.write_raw(2097151, 1074327)
                t_w = m.read16(67)
                t_on = ones.eq(ones.and16(t_w, 128), 128)
                if t_on:
                    t_j = 25754
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074327
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25754:  # 290: STODL  RTGON67
            nxt = 25755
            try:
                m.write16(116, agcmem.cpu_of(25754))
                m.write_raw(2097151, 1074330)
                t_p = 1995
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
        if pc == 25756:  # 293: DSU BMN
            nxt = 25757
            try:
                m.write16(116, agcmem.cpu_of(25757))
                m.write_raw(2097151, 1074332)
                t_p = 27295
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
        if pc == 25759:  # 297: SET VLOAD
            nxt = 25760
            try:
                m.write16(116, agcmem.cpu_of(25760))
                m.write_raw(2097151, 1074335)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 4), 4)
                m.write16(66, ones.or16(t_w, 4))
                nxt = 1074335
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25762:  # 300: PUSH DOT
            nxt = 25763
            try:
                m.write16(116, agcmem.cpu_of(25762))
                m.write_raw(2097151, 1074338)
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
        if pc == 25764:  # 302: SL1 DSQ
            nxt = 25765
            try:
                m.write16(116, agcmem.cpu_of(25764))
                m.write_raw(2097151, 1074340)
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
        if pc == 25765:  # 303: PDVL VSQ
            nxt = 25766
            try:
                m.write16(116, agcmem.cpu_of(25765))
                m.write_raw(2097151, 1074341)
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
        if pc == 25766:  # 304: DSU DDV
            nxt = 25767
            try:
                m.write16(116, agcmem.cpu_of(25767))
                m.write_raw(2097151, 1074342)
                t_p = nat.work(0, m.read16(80), 45)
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
        if pc == 25768:  # 306: BOV SQRT
            nxt = 25769
            try:
                m.write16(116, agcmem.cpu_of(25769))
                m.write_raw(2097151, 1074344)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 1074344
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    t_j = 25771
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
        if pc == 25770:  # 308: STORE  L/DCALC
            nxt = 25771
            try:
                m.write16(116, agcmem.cpu_of(25770))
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
        if pc == 1074327:  # 285: (DCOMP)
            nxt = 1074328
            try:
                m.write16(116, agcmem.cpu_of(25753))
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
        if pc == 1074330:  # 290: (DLOAD)
            nxt = 1074331
            try:
                m.write16(116, agcmem.cpu_of(25755))
                m.write_raw(2097151, 0)
                t_p = 1951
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
        if pc == 1074332:  # 293: (BMN)
            nxt = 1074333
            try:
                m.write16(116, agcmem.cpu_of(25758))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 25773
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 25759
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074335:  # 297: (VLOAD)
            nxt = 1074336
            try:
                m.write16(116, agcmem.cpu_of(25761))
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
        if pc == 1074338:  # 300: (DOT)
            nxt = 1074339
            try:
                m.write16(116, agcmem.cpu_of(25763))
                m.write_raw(2097151, 0)
                t_p = 1889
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
        if pc == 1074340:  # 302: (DSQ)
            nxt = 1074341
            try:
                m.write16(116, agcmem.cpu_of(25764))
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
        if pc == 1074341:  # 303: (VSQ)
            nxt = 1074342
            try:
                m.write16(116, agcmem.cpu_of(25765))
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
        if pc == 1074342:  # 304: (DDV)
            nxt = 1074343
            try:
                m.write16(116, agcmem.cpu_of(25767))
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
        if pc == 1074344:  # 306: (SQRT)
            nxt = 1074345
            try:
                m.write16(116, agcmem.cpu_of(25769))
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
        return pc

def NOLDCALC(m, pc):
    """Colossus237.REENTRY_CONTROL.NOLDCALC"""
    while True:
        if pc == 25771:  # 310: GOTO
            nxt = 25772
            try:
                m.write16(116, agcmem.cpu_of(25772))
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
        return pc

def NO_2e_05G(m, pc):
    """Colossus237.REENTRY_CONTROL.NO·05G"""
    while True:
        if pc == 25773:  # 313: CLEAR GOTO
            nxt = 25774
            try:
                m.write16(116, agcmem.cpu_of(25774))
                m.write_raw(2097151, 1074349)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 4), 4)
                m.write16(66, ones.and16(t_w, 65531))
                nxt = 1074349
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074349:  # 313: (GOTO)
            nxt = 1074350
            try:
                m.write16(116, agcmem.cpu_of(25775))
                m.write_raw(2097151, 0)
                t_j = 25771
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

def INITROLL(m, pc):
    """Colossus237.REENTRY_CONTROL.INITROLL"""
    while True:
        if pc == 25776:  # 387: BON BOFF
            nxt = 25777
            try:
                m.write16(116, agcmem.cpu_of(25778))
                m.write_raw(2097151, 1074352)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 16), 16)
                if t_on:
                    t_j = 25836
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074352
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25781:  # 397: DLOAD DSQ
            nxt = 25782
            try:
                m.write16(116, agcmem.cpu_of(25782))
                m.write_raw(2097151, 1074357)
                t_p = 1963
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
        if pc == 25783:  # 399: DMP DDV
            nxt = 25784
            try:
                m.write16(116, agcmem.cpu_of(25784))
                m.write_raw(2097151, 1074359)
                t_p = 1963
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
        if pc == 25786:  # 402: DAD RTB
            nxt = 25787
            try:
                m.write16(116, agcmem.cpu_of(25787))
                m.write_raw(2097151, 1074362)
                t_p = 27333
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
        if pc == 25789:  # 406: STORE  KAT
            nxt = 25790
            try:
                m.write16(116, agcmem.cpu_of(25789))
                m.write_raw(2097151, 0)
                t_p = 1999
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
        if pc == 25790:  # 408: DLOAD DSU
            nxt = 25791
            try:
                m.write16(116, agcmem.cpu_of(25791))
                m.write_raw(2097151, 1074366)
                t_p = 1979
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
        if pc == 25793:  # 411: CLEAR BPL
            nxt = 25794
            try:
                m.write16(116, agcmem.cpu_of(25794))
                m.write_raw(2097151, 1074369)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 512), 512)
                m.write16(66, ones.and16(t_w, 65023))
                nxt = 1074369
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25796:  # 416: SSP GOTO
            nxt = 25797
            try:
                m.write16(116, agcmem.cpu_of(25798))
                m.write_raw(2097151, 1074372)
                t_p = 1957
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(22217))
                nxt = 1074372
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074352:  # 387: (BOFF)
            nxt = 1074353
            try:
                m.write16(116, agcmem.cpu_of(25780))
                m.write_raw(2097151, 0)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 4), 4)
                if ones.eq(t_on, 0):
                    t_j = 26449
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 25781
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074357:  # 397: (DSQ)
            nxt = 1074358
            try:
                m.write16(116, agcmem.cpu_of(25782))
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
        if pc == 1074359:  # 399: (DDV)
            nxt = 1074360
            try:
                m.write16(116, agcmem.cpu_of(25785))
                m.write_raw(2097151, 0)
                t_p = 27331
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
        if pc == 1074362:  # 402: (RTB)
            nxt = 1074363
            try:
                m.write16(116, agcmem.cpu_of(25788))
                m.write_raw(2097151, 0)
                m.write16(116, agcmem.cpu_of(25788))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 26906
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074366:  # 408: (DSU)
            nxt = 1074367
            try:
                m.write16(116, agcmem.cpu_of(25792))
                m.write_raw(2097151, 0)
                t_p = 27329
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
        if pc == 1074369:  # 411: (BPL)
            nxt = 1074370
            try:
                m.write16(116, agcmem.cpu_of(25795))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 25800
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 25796
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074372:  # 416: (GOTO)
            nxt = 1074373
            try:
                m.write16(116, agcmem.cpu_of(25799))
                m.write_raw(2097151, 0)
                t_j = 25827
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

def D0EQ(m, pc):
    """Colossus237.REENTRY_CONTROL.D0EQ"""
    while True:
        if pc == 25800:  # 421: DLOAD DMP
            nxt = 25801
            try:
                m.write16(116, agcmem.cpu_of(25801))
                m.write_raw(2097151, 1074376)
                t_p = 1963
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
        if pc == 25803:  # 424: DAD
            nxt = 25804
            try:
                m.write16(116, agcmem.cpu_of(25804))
                m.write_raw(2097151, 0)
                t_p = 27337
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
        if pc == 25805:  # 426: STORE  D0
            nxt = 25806
            try:
                m.write16(116, agcmem.cpu_of(25805))
                m.write_raw(2097151, 0)
                t_p = 1991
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
        if pc == 25806:  # 427: BDDV BOV
            nxt = 25807
            try:
                m.write16(116, agcmem.cpu_of(25807))
                m.write_raw(2097151, 1074382)
                t_p = 27317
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
        if pc == 25809:  # 431: STODL  C/D0
            nxt = 25810
            try:
                m.write16(116, agcmem.cpu_of(25809))
                m.write_raw(2097151, 1074385)
                t_p = 1989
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
        if pc == 25811:  # 433: STODL  L/D
            nxt = 25812
            try:
                m.write16(116, agcmem.cpu_of(25811))
                m.write_raw(2097151, 1074387)
                t_p = 1947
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
        if pc == 25813:  # 435: DDV PUSH
            nxt = 25814
            try:
                m.write16(116, agcmem.cpu_of(25814))
                m.write_raw(2097151, 1074389)
                t_p = 1979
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
        if pc == 25815:  # 437: DSQ DMP
            nxt = 25816
            try:
                m.write16(116, agcmem.cpu_of(25815))
                m.write_raw(2097151, 1074391)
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
        if pc == 25816:  # 438: DDV DSU
            nxt = 25817
            try:
                m.write16(116, agcmem.cpu_of(25817))
                m.write_raw(2097151, 1074392)
                t_p = 27325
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
        if pc == 25819:  # 444: DAD BOV
            nxt = 25820
            try:
                m.write16(116, agcmem.cpu_of(25820))
                m.write_raw(2097151, 1074395)
                t_p = 1979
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
        if pc == 25822:  # 447: BMN DLOAD
            nxt = 25823
            try:
                m.write16(116, agcmem.cpu_of(25823))
                m.write_raw(2097151, 1074398)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 25827
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074398
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25825:  # 450: DCOMP
            nxt = 25826
            try:
                m.write16(116, agcmem.cpu_of(25825))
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
        if pc == 25826:  # 451: STORE  L/D
            nxt = 25827
            try:
                m.write16(116, agcmem.cpu_of(25826))
                m.write_raw(2097151, 0)
                t_p = 1947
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
        if pc == 1074376:  # 421: (DMP)
            nxt = 1074377
            try:
                m.write16(116, agcmem.cpu_of(25802))
                m.write_raw(2097151, 0)
                t_p = 27335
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
        if pc == 1074382:  # 427: (BOV)
            nxt = 1074383
            try:
                m.write16(116, agcmem.cpu_of(25808))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 25809
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    t_j = 25809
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
        if pc == 1074385:  # 431: (DLOAD)
            nxt = 1074386
            try:
                m.write16(116, agcmem.cpu_of(25810))
                m.write_raw(2097151, 0)
                t_p = 1939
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
        if pc == 1074387:  # 433: (DLOAD)
            nxt = 1074388
            try:
                m.write16(116, agcmem.cpu_of(25812))
                m.write_raw(2097151, 0)
                t_p = 1983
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
        if pc == 1074389:  # 435: (PUSH)
            nxt = 1074390
            try:
                m.write16(116, agcmem.cpu_of(25814))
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
        if pc == 1074391:  # 437: (DMP)
            nxt = 1074392
            try:
                m.write16(116, agcmem.cpu_of(25815))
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
        if pc == 1074392:  # 438: (DSU)
            nxt = 1074393
            try:
                m.write16(116, agcmem.cpu_of(25818))
                m.write_raw(2097151, 0)
                t_p = 27327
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
        if pc == 1074395:  # 444: (BOV)
            nxt = 1074396
            try:
                m.write16(116, agcmem.cpu_of(25821))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 25822
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    t_j = 25827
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
        if pc == 1074398:  # 447: (DLOAD)
            nxt = 1074399
            try:
                m.write16(116, agcmem.cpu_of(25824))
                m.write_raw(2097151, 0)
                t_p = 1939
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

def INROLOUT(m, pc):
    """Colossus237.REENTRY_CONTROL.INROLOUT"""
    while True:
        if pc == 25827:  # 454: BOFSET
            nxt = 25828
            try:
                m.write16(116, agcmem.cpu_of(25829))
                m.write_raw(2097151, 0)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 16), 16)
                m.write16(66, ones.or16(t_w, 16))
                if ones.eq(t_on, 0):
                    t_j = 26449
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 25830
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def KATEST(m, pc):
    """Colossus237.REENTRY_CONTROL.KATEST"""
    while True:
        if pc == 25830:  # 458: DLOAD DSU
            nxt = 25831
            try:
                m.write16(116, agcmem.cpu_of(25831))
                m.write_raw(2097151, 1074406)
                t_p = 1999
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
        if pc == 25833:  # 461: BPL GOTO
            nxt = 25834
            try:
                m.write16(116, agcmem.cpu_of(25834))
                m.write_raw(2097151, 1074409)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 26449
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074409
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074406:  # 458: (DSU)
            nxt = 1074407
            try:
                m.write16(116, agcmem.cpu_of(25832))
                m.write_raw(2097151, 0)
                t_p = 1951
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
        if pc == 1074409:  # 461: (GOTO)
            nxt = 1074410
            try:
                m.write16(116, agcmem.cpu_of(25835))
                m.write_raw(2097151, 0)
                t_j = 26260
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

def INITRL1(m, pc):
    """Colossus237.REENTRY_CONTROL.INITRL1"""
    while True:
        if pc == 25836:  # 465: DLOAD DAD
            nxt = 25837
            try:
                m.write16(116, agcmem.cpu_of(25837))
                m.write_raw(2097151, 1074412)
                t_p = 1983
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
        if pc == 25839:  # 468: BMN CALL
            nxt = 25840
            try:
                m.write16(116, agcmem.cpu_of(25840))
                m.write_raw(2097151, 1074415)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 25830
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074415
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25842:  # 477: SSP
            nxt = 25843
            try:
                m.write16(116, agcmem.cpu_of(25844))
                m.write_raw(2097151, 0)
                t_p = 1957
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(21749))
                nxt = 25845
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074412:  # 465: (DAD)
            nxt = 1074413
            try:
                m.write16(116, agcmem.cpu_of(25838))
                m.write_raw(2097151, 0)
                t_p = 27311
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
        if pc == 1074415:  # 468: (CALL)
            nxt = 1074416
            try:
                m.write16(116, agcmem.cpu_of(25841))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(25842)))
                t_j = 26124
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

def HUNTEST(m, pc):
    """Colossus237.REENTRY_CONTROL.HUNTEST"""
    while True:
        if pc == 25845:  # 481: DLOAD
            nxt = 25846
            try:
                m.write16(116, agcmem.cpu_of(25846))
                m.write_raw(2097151, 0)
                t_p = 1951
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
        if pc == 25847:  # 483: STODL  A1
            nxt = 25848
            try:
                m.write16(116, agcmem.cpu_of(25847))
                m.write_raw(2097151, 1074423)
                t_p = 1971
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
        if pc == 25849:  # 486: STODL  TEM1B
            nxt = 25850
            try:
                m.write16(116, agcmem.cpu_of(25849))
                m.write_raw(2097151, 1074425)
                t_p = 1958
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
        if pc == 25851:  # 488: BMN DLOAD
            nxt = 25852
            try:
                m.write16(116, agcmem.cpu_of(25852))
                m.write_raw(2097151, 1074427)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 25856
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074427
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25854:  # 491: STODL  TEM1B
            nxt = 25855
            try:
                m.write16(116, agcmem.cpu_of(25854))
                m.write_raw(2097151, 1074430)
                t_p = 1958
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
        if pc == 1074423:  # 483: (DLOAD)
            nxt = 1074424
            try:
                m.write16(116, agcmem.cpu_of(25848))
                m.write_raw(2097151, 0)
                t_p = 1939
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
        if pc == 1074425:  # 486: (DLOAD)
            nxt = 1074426
            try:
                m.write16(116, agcmem.cpu_of(25850))
                m.write_raw(2097151, 0)
                t_p = 1983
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
        if pc == 1074427:  # 488: (DLOAD)
            nxt = 1074428
            try:
                m.write16(116, agcmem.cpu_of(25853))
                m.write_raw(2097151, 0)
                t_p = 2004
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
        if pc == 1074430:  # 491: (DLOAD)
            nxt = 1074431
            try:
                m.write16(116, agcmem.cpu_of(25855))
                m.write_raw(2097151, 0)
                t_p = 1983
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

def A0CALC(m, pc):
    """Colossus237.REENTRY_CONTROL.A0CALC"""
    while True:
        if pc == 25856:  # 494: DDV DAD
            nxt = 25857
            try:
                m.write16(116, agcmem.cpu_of(25857))
                m.write_raw(2097151, 1074432)
                t_p = 1958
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
        if pc == 25859:  # 497: STODL  V1
            nxt = 25860
            try:
                m.write16(116, agcmem.cpu_of(25859))
                m.write_raw(2097151, 1074435)
                t_p = 213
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
        if pc == 25861:  # 500: DSQ DDV
            nxt = 25862
            try:
                m.write16(116, agcmem.cpu_of(25861))
                m.write_raw(2097151, 1074437)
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
        if pc == 25863:  # 502: DDV DAD
            nxt = 25864
            try:
                m.write16(116, agcmem.cpu_of(25864))
                m.write_raw(2097151, 1074439)
                t_p = 27321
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
        if pc == 25866:  # 505: DMP DMP
            nxt = 25867
            try:
                m.write16(116, agcmem.cpu_of(25867))
                m.write_raw(2097151, 1074442)
                t_p = 213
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
        if pc == 25869:  # 508: DDV
            nxt = 25870
            try:
                m.write16(116, agcmem.cpu_of(25870))
                m.write_raw(2097151, 0)
                t_p = 1937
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
        if pc == 25871:  # 510: STODL  A0
            nxt = 25872
            try:
                m.write16(116, agcmem.cpu_of(25871))
                m.write_raw(2097151, 1074447)
                t_p = 215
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
        if pc == 25873:  # 513: BPL DLOAD
            nxt = 25874
            try:
                m.write16(116, agcmem.cpu_of(25874))
                m.write_raw(2097151, 1074449)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 25877
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074449
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25876:  # 516: STORE  A1
            nxt = 25877
            try:
                m.write16(116, agcmem.cpu_of(25876))
                m.write_raw(2097151, 0)
                t_p = 1971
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
        if pc == 1074432:  # 494: (DAD)
            nxt = 1074433
            try:
                m.write16(116, agcmem.cpu_of(25858))
                m.write_raw(2097151, 0)
                t_p = 1979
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
        if pc == 1074435:  # 497: (DLOAD)
            nxt = 1074436
            try:
                m.write16(116, agcmem.cpu_of(25860))
                m.write_raw(2097151, 0)
                t_p = 1983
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
        if pc == 1074437:  # 500: (DDV)
            nxt = 1074438
            try:
                m.write16(116, agcmem.cpu_of(25862))
                m.write_raw(2097151, 0)
                t_p = 1958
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
        if pc == 1074439:  # 502: (DAD)
            nxt = 1074440
            try:
                m.write16(116, agcmem.cpu_of(25865))
                m.write_raw(2097151, 0)
                t_p = 1951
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
        if pc == 1074442:  # 505: (DMP)
            nxt = 1074443
            try:
                m.write16(116, agcmem.cpu_of(25868))
                m.write_raw(2097151, 0)
                t_p = 213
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
        if pc == 1074447:  # 510: (DLOAD)
            nxt = 1074448
            try:
                m.write16(116, agcmem.cpu_of(25872))
                m.write_raw(2097151, 0)
                t_p = 1983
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
        if pc == 1074449:  # 513: (DLOAD)
            nxt = 1074450
            try:
                m.write16(116, agcmem.cpu_of(25875))
                m.write_raw(2097151, 0)
                t_p = 215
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

def V1LEAD(m, pc):
    """Colossus237.REENTRY_CONTROL.V1LEAD"""
    while True:
        if pc == 25877:  # 518: DLOAD BPL
            nxt = 25878
            try:
                m.write16(116, agcmem.cpu_of(25878))
                m.write_raw(2097151, 1074453)
                t_p = 1947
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
        if pc == 25880:  # 522: DLOAD DSU
            nxt = 25881
            try:
                m.write16(116, agcmem.cpu_of(25881))
                m.write_raw(2097151, 1074456)
                t_p = 213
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
        if pc == 25883:  # 526: STORE  V1
            nxt = 25884
            try:
                m.write16(116, agcmem.cpu_of(25883))
                m.write_raw(2097151, 0)
                t_p = 213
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
        if pc == 1074453:  # 518: (BPL)
            nxt = 1074454
            try:
                m.write16(116, agcmem.cpu_of(25879))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 25884
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 25880
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074456:  # 522: (DSU)
            nxt = 1074457
            try:
                m.write16(116, agcmem.cpu_of(25882))
                m.write_raw(2097151, 0)
                t_p = 27275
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

def HUNTEST1(m, pc):
    """Colossus237.REENTRY_CONTROL.HUNTEST1"""
    while True:
        if pc == 25884:  # 528: DLOAD DMP
            nxt = 25885
            try:
                m.write16(116, agcmem.cpu_of(25885))
                m.write_raw(2097151, 1074460)
                t_p = 215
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
        if pc == 25887:  # 531: DDV SETPD
            nxt = 25888
            try:
                m.write16(116, agcmem.cpu_of(25888))
                m.write_raw(2097151, 1074463)
                t_p = 213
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
        if pc == 25890:  # 534: DDV DDV
            nxt = 25891
            try:
                m.write16(116, agcmem.cpu_of(25891))
                m.write_raw(2097151, 1074466)
                t_p = 213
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
        if pc == 25893:  # 537: STORE  ALP
            nxt = 25894
            try:
                m.write16(116, agcmem.cpu_of(25893))
                m.write_raw(2097151, 0)
                t_p = 1987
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
        if pc == 25894:  # 539: BDSU BDDV
            nxt = 25895
            try:
                m.write16(116, agcmem.cpu_of(25895))
                m.write_raw(2097151, 1074470)
                t_p = 28379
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
        if pc == 25897:  # 542: STODL  FACT1
            nxt = 25898
            try:
                m.write16(116, agcmem.cpu_of(25897))
                m.write_raw(2097151, 1074473)
                t_p = 1933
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
        if pc == 25899:  # 545: DSU DMP
            nxt = 25900
            try:
                m.write16(116, agcmem.cpu_of(25900))
                m.write_raw(2097151, 1074475)
                t_p = 28379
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
        if pc == 25902:  # 548: DDV
            nxt = 25903
            try:
                m.write16(116, agcmem.cpu_of(25903))
                m.write_raw(2097151, 0)
                t_p = 215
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
        if pc == 25904:  # 550: STORE  FACT2
            nxt = 25905
            try:
                m.write16(116, agcmem.cpu_of(25904))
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
        if pc == 25905:  # 552: DMP DAD
            nxt = 25906
            try:
                m.write16(116, agcmem.cpu_of(25906))
                m.write_raw(2097151, 1074481)
                t_p = 1660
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
        if pc == 25908:  # 555: SQRT BDSU
            nxt = 25909
            try:
                m.write16(116, agcmem.cpu_of(25908))
                m.write_raw(2097151, 1074484)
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
        if pc == 25910:  # 557: DMP
            nxt = 25911
            try:
                m.write16(116, agcmem.cpu_of(25911))
                m.write_raw(2097151, 0)
                t_p = 1933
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
        if pc == 25912:  # 559: STORE  VL
            nxt = 25913
            try:
                m.write16(116, agcmem.cpu_of(25912))
                m.write_raw(2097151, 0)
                t_p = 2038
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
        if pc == 25913:  # 561: BDSU DMP
            nxt = 25914
            try:
                m.write16(116, agcmem.cpu_of(25914))
                m.write_raw(2097151, 1074489)
                t_p = 213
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
        if pc == 25916:  # 564: DDV
            nxt = 25917
            try:
                m.write16(116, agcmem.cpu_of(25917))
                m.write_raw(2097151, 0)
                t_p = 2038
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
        if pc == 25918:  # 566: STODL  GAMMAL1
            nxt = 25919
            try:
                m.write16(116, agcmem.cpu_of(25918))
                m.write_raw(2097151, 1074494)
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
        if pc == 25920:  # 570: DSU BMN
            nxt = 25921
            try:
                m.write16(116, agcmem.cpu_of(25921))
                m.write_raw(2097151, 1074496)
                t_p = 27267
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
        if pc == 25923:  # 574: DLOAD DSQ
            nxt = 25924
            try:
                m.write16(116, agcmem.cpu_of(25924))
                m.write_raw(2097151, 1074499)
                t_p = 2038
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
        if pc == 25925:  # 577: STODL  VBARS
            nxt = 25926
            try:
                m.write16(116, agcmem.cpu_of(25925))
                m.write_raw(2097151, 1074501)
                t_p = 1973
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
        if pc == 25927:  # 580: DSU BMN
            nxt = 25928
            try:
                m.write16(116, agcmem.cpu_of(25928))
                m.write_raw(2097151, 1074503)
                t_p = 2038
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
        if pc == 25930:  # 583: STODL  DVL
            nxt = 25931
            try:
                m.write16(116, agcmem.cpu_of(25930))
                m.write_raw(2097151, 1074506)
                t_p = 1969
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
        if pc == 25932:  # 586: STORE  VS1
            nxt = 25933
            try:
                m.write16(116, agcmem.cpu_of(25932))
                m.write_raw(2097151, 0)
                t_p = 1977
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
        if pc == 25933:  # 588: DSU BMN
            nxt = 25934
            try:
                m.write16(116, agcmem.cpu_of(25934))
                m.write_raw(2097151, 1074509)
                t_p = 213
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
        if pc == 25936:  # 591: BDSU
            nxt = 25937
            try:
                m.write16(116, agcmem.cpu_of(25937))
                m.write_raw(2097151, 0)
                t_p = 1969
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
        if pc == 25938:  # 593: STODL  DVL
            nxt = 25939
            try:
                m.write16(116, agcmem.cpu_of(25938))
                m.write_raw(2097151, 1074514)
                t_p = 1969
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
        if pc == 25940:  # 595: STORE  VS1
            nxt = 25941
            try:
                m.write16(116, agcmem.cpu_of(25940))
                m.write_raw(2097151, 0)
                t_p = 1977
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
        if pc == 1074460:  # 528: (DMP)
            nxt = 1074461
            try:
                m.write16(116, agcmem.cpu_of(25886))
                m.write_raw(2097151, 0)
                t_p = 27321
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
        if pc == 1074463:  # 531: (SETPD)
            nxt = 1074464
            try:
                m.write16(116, agcmem.cpu_of(25889))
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
        if pc == 1074466:  # 534: (DDV)
            nxt = 1074467
            try:
                m.write16(116, agcmem.cpu_of(25892))
                m.write_raw(2097151, 0)
                t_p = 2004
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
        if pc == 1074470:  # 539: (BDDV)
            nxt = 1074471
            try:
                m.write16(116, agcmem.cpu_of(25896))
                m.write_raw(2097151, 0)
                t_p = 213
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
        if pc == 1074473:  # 542: (DLOAD)
            nxt = 1074474
            try:
                m.write16(116, agcmem.cpu_of(25898))
                m.write_raw(2097151, 0)
                t_p = 1987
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
        if pc == 1074475:  # 545: (DMP)
            nxt = 1074476
            try:
                m.write16(116, agcmem.cpu_of(25901))
                m.write_raw(2097151, 0)
                t_p = 1987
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
        if pc == 1074481:  # 552: (DAD)
            nxt = 1074482
            try:
                m.write16(116, agcmem.cpu_of(25907))
                m.write_raw(2097151, 0)
                t_p = 1987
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
        if pc == 1074484:  # 555: (BDSU)
            nxt = 1074485
            try:
                m.write16(116, agcmem.cpu_of(25909))
                m.write_raw(2097151, 0)
                t_p = 28379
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
        if pc == 1074489:  # 561: (DMP)
            nxt = 1074490
            try:
                m.write16(116, agcmem.cpu_of(25915))
                m.write_raw(2097151, 0)
                t_p = 2004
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
        if pc == 1074494:  # 566: (DLOAD)
            nxt = 1074495
            try:
                m.write16(116, agcmem.cpu_of(25919))
                m.write_raw(2097151, 0)
                t_p = 2038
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
        if pc == 1074496:  # 570: (BMN)
            nxt = 1074497
            try:
                m.write16(116, agcmem.cpu_of(25922))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26326
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 25923
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074499:  # 574: (DSQ)
            nxt = 1074500
            try:
                m.write16(116, agcmem.cpu_of(25924))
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
        if pc == 1074501:  # 577: (DLOAD)
            nxt = 1074502
            try:
                m.write16(116, agcmem.cpu_of(25926))
                m.write_raw(2097151, 0)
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
        if pc == 1074503:  # 580: (BMN)
            nxt = 1074504
            try:
                m.write16(116, agcmem.cpu_of(25929))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26256
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 25930
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074506:  # 583: (DLOAD)
            nxt = 1074507
            try:
                m.write16(116, agcmem.cpu_of(25931))
                m.write_raw(2097151, 0)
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
        if pc == 1074509:  # 588: (BMN)
            nxt = 1074510
            try:
                m.write16(116, agcmem.cpu_of(25935))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 25941
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 25936
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074514:  # 593: (DLOAD)
            nxt = 1074515
            try:
                m.write16(116, agcmem.cpu_of(25939))
                m.write_raw(2097151, 0)
                t_p = 213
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

def GETDHOOK(m, pc):
    """Colossus237.REENTRY_CONTROL.GETDHOOK"""
    while True:
        if pc == 25941:  # 597: DLOAD CALL
            nxt = 25942
            try:
                m.write16(116, agcmem.cpu_of(25942))
                m.write_raw(2097151, 1074517)
                t_p = 1977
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
        if pc == 25944:  # 600: STORE  DHOOK
            nxt = 25945
            try:
                m.write16(116, agcmem.cpu_of(25944))
                m.write_raw(2097151, 0)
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
        if pc == 25945:  # 602: SR DDV
            nxt = 25946
            try:
                m.write16(116, agcmem.cpu_of(25946))
                m.write_raw(2097151, 1074521)
                m.write16(78, ones.ext16(1413))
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
        if pc == 25948:  # 605: DSU
            nxt = 25949
            try:
                m.write16(116, agcmem.cpu_of(25949))
                m.write_raw(2097151, 0)
                t_p = 27303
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
        if pc == 25950:  # 607: STORE  AHOOKDV
            nxt = 25951
            try:
                m.write16(116, agcmem.cpu_of(25950))
                m.write_raw(2097151, 0)
                t_p = 1967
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
        if pc == 25951:  # 609: DAD DMP
            nxt = 25952
            try:
                m.write16(116, agcmem.cpu_of(25952))
                m.write_raw(2097151, 1074527)
                t_p = 27305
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
        if pc == 25954:  # 612: DMP DMP
            nxt = 25955
            try:
                m.write16(116, agcmem.cpu_of(25955))
                m.write_raw(2097151, 1074530)
                t_p = 1969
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
        if pc == 25957:  # 615: DDV DDV
            nxt = 25958
            try:
                m.write16(116, agcmem.cpu_of(25958))
                m.write_raw(2097151, 1074533)
                t_p = 1965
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
        if pc == 25960:  # 618: BDSU BMN
            nxt = 25961
            try:
                m.write16(116, agcmem.cpu_of(25961))
                m.write_raw(2097151, 1074536)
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
        if pc == 1074517:  # 597: (CALL)
            nxt = 1074518
            try:
                m.write16(116, agcmem.cpu_of(25943))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(25944)))
                t_j = 26110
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
        if pc == 1074521:  # 602: (DDV)
            nxt = 1074522
            try:
                m.write16(116, agcmem.cpu_of(25947))
                m.write_raw(2097151, 0)
                t_p = 1660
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
        if pc == 1074527:  # 609: (DMP)
            nxt = 1074528
            try:
                m.write16(116, agcmem.cpu_of(25953))
                m.write_raw(2097151, 0)
                t_p = 27307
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
        if pc == 1074530:  # 612: (DMP)
            nxt = 1074531
            try:
                m.write16(116, agcmem.cpu_of(25956))
                m.write_raw(2097151, 0)
                t_p = 1969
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
        if pc == 1074533:  # 615: (DDV)
            nxt = 1074534
            try:
                m.write16(116, agcmem.cpu_of(25959))
                m.write_raw(2097151, 0)
                t_p = 1973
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
        if pc == 1074536:  # 618: (BMN)
            nxt = 1074537
            try:
                m.write16(116, agcmem.cpu_of(25962))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26083
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 25963
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def HUNTEST3(m, pc):
    """Colossus237.REENTRY_CONTROL.HUNTEST3"""
    while True:
        if pc == 25963:  # 621: STORE  GAMMAL
            nxt = 25964
            try:
                m.write16(116, agcmem.cpu_of(25963))
                m.write_raw(2097151, 0)
                t_p = 2040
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
        if pc == 25964:  # 623: DSU
            nxt = 25965
            try:
                m.write16(116, agcmem.cpu_of(25965))
                m.write_raw(2097151, 0)
                t_p = nat.work(22, m.read16(80), 45)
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
        if pc == 25966:  # 625: DMP DAD
            nxt = 25967
            try:
                m.write16(116, agcmem.cpu_of(25967))
                m.write_raw(2097151, 1074542)
                t_p = 27351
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
        if pc == 25969:  # 629: STODL  GAMMAL1
            nxt = 25970
            try:
                m.write16(116, agcmem.cpu_of(25969))
                m.write_raw(2097151, 1074545)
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
        if pc == 1074542:  # 625: (DAD)
            nxt = 1074543
            try:
                m.write16(116, agcmem.cpu_of(25968))
                m.write_raw(2097151, 0)
                t_p = nat.work(22, m.read16(80), 45)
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
        if pc == 1074545:  # 629: (DLOAD)
            nxt = 1074546
            try:
                m.write16(116, agcmem.cpu_of(25970))
                m.write_raw(2097151, 0)
                t_p = 2040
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

def RANGER(m, pc):
    """Colossus237.REENTRY_CONTROL.RANGER"""
    while True:
        if pc == 25971:  # 636: DSQ SR2
            nxt = 25972
            try:
                m.write16(116, agcmem.cpu_of(25971))
                m.write_raw(2097151, 1074547)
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
        if pc == 25972:  # 637: BDSU
            nxt = 25973
            try:
                m.write16(116, agcmem.cpu_of(25973))
                m.write_raw(2097151, 0)
                t_p = 27351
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
        if pc == 25974:  # 639: STODL  COSG/2
            nxt = 25975
            try:
                m.write16(116, agcmem.cpu_of(25974))
                m.write_raw(2097151, 1074550)
                t_p = 1975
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
        if pc == 25976:  # 642: DSU DMP
            nxt = 25977
            try:
                m.write16(116, agcmem.cpu_of(25977))
                m.write_raw(2097151, 1074552)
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
        if pc == 25979:  # 645: DMP DMP
            nxt = 25980
            try:
                m.write16(116, agcmem.cpu_of(25980))
                m.write_raw(2097151, 1074555)
                t_p = 1975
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
        if pc == 25982:  # 648: SL2 DAD
            nxt = 25983
            try:
                m.write16(116, agcmem.cpu_of(25982))
                m.write_raw(2097151, 1074558)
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
        if pc == 25984:  # 650: SQRT PDDL
            nxt = 25985
            try:
                m.write16(116, agcmem.cpu_of(25984))
                m.write_raw(2097151, 1074560)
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
        if pc == 25986:  # 653: DMP DMP
            nxt = 25987
            try:
                m.write16(116, agcmem.cpu_of(25987))
                m.write_raw(2097151, 1074562)
                t_p = 1975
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
        if pc == 25989:  # 656: DDV ASIN
            nxt = 25990
            try:
                m.write16(116, agcmem.cpu_of(25989))
                m.write_raw(2097151, 1074565)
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
        if pc == 25990:  # 657: SL1 PUSH
            nxt = 25991
            try:
                m.write16(116, agcmem.cpu_of(25990))
                m.write_raw(2097151, 1074566)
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
        if pc == 25991:  # 658: STODL  ASKEP
            nxt = 25992
            try:
                m.write16(116, agcmem.cpu_of(25991))
                m.write_raw(2097151, 1074567)
                t_p = 2008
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
        if pc == 25993:  # 662: DMP DAD
            nxt = 25994
            try:
                m.write16(116, agcmem.cpu_of(25994))
                m.write_raw(2097151, 1074569)
                t_p = 27255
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
        if pc == 25996:  # 665: STORE  ASP1
            nxt = 25997
            try:
                m.write16(116, agcmem.cpu_of(25996))
                m.write_raw(2097151, 0)
                t_p = 2009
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
        if pc == 25997:  # 667: PDDL DSQ
            nxt = 25998
            try:
                m.write16(116, agcmem.cpu_of(25998))
                m.write_raw(2097151, 1074573)
                t_p = 213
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
        if pc == 25999:  # 671: DMP DDV
            nxt = 26000
            try:
                m.write16(116, agcmem.cpu_of(26000))
                m.write_raw(2097151, 1074575)
                t_p = 1660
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
        if pc == 26002:  # 674: DDV CALL
            nxt = 26003
            try:
                m.write16(116, agcmem.cpu_of(26003))
                m.write_raw(2097151, 1074578)
                t_p = 215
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
        if pc == 26005:  # 678: DMP DDV
            nxt = 26006
            try:
                m.write16(116, agcmem.cpu_of(26006))
                m.write_raw(2097151, 1074581)
                t_p = 27269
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
        if pc == 26008:  # 681: STORE  ASPUP
            nxt = 26009
            try:
                m.write16(116, agcmem.cpu_of(26008))
                m.write_raw(2097151, 0)
                t_p = 2010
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
        if pc == 26009:  # 683: PDDL DMP
            nxt = 26010
            try:
                m.write16(116, agcmem.cpu_of(26010))
                m.write_raw(2097151, 1074585)
                t_p = 27309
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
        if pc == 26012:  # 687: DMP DDV
            nxt = 26013
            try:
                m.write16(116, agcmem.cpu_of(26013))
                m.write_raw(2097151, 1074588)
                t_p = 1979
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
        if pc == 26015:  # 690: DDV PUSH
            nxt = 26016
            try:
                m.write16(116, agcmem.cpu_of(26016))
                m.write_raw(2097151, 1074591)
                t_p = 1939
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
        if pc == 26017:  # 692: STODL  ASPDWN
            nxt = 26018
            try:
                m.write16(116, agcmem.cpu_of(26017))
                m.write_raw(2097151, 1074593)
                t_p = 2011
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
        if pc == 26019:  # 695: DSU DMP
            nxt = 26020
            try:
                m.write16(116, agcmem.cpu_of(26020))
                m.write_raw(2097151, 1074595)
                t_p = 2040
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
        if pc == 26022:  # 698: STOVL  ASP3
            nxt = 26023
            try:
                m.write16(116, agcmem.cpu_of(26022))
                m.write_raw(2097151, 1074598)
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
        if pc == 26024:  # 701: STODL  ASPS(TM)
            nxt = 26025
            try:
                m.write16(116, agcmem.cpu_of(26024))
                m.write_raw(2097151, 1074600)
                t_p = 1621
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
        if pc == 26026:  # 704: DAD DAD
            nxt = 26027
            try:
                m.write16(116, agcmem.cpu_of(26026))
                m.write_raw(2097151, 1074602)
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
        if pc == 26027:  # 707: DAD DAD
            nxt = 26028
            try:
                m.write16(116, agcmem.cpu_of(26027))
                m.write_raw(2097151, 1074603)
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
        if pc == 26028:  # 710: DSU BOVB
            nxt = 26029
            try:
                m.write16(116, agcmem.cpu_of(26029))
                m.write_raw(2097151, 1074604)
                t_p = 1985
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
        if pc == 26031:  # 713: STORE  DIFF
            nxt = 26032
            try:
                m.write16(116, agcmem.cpu_of(26031))
                m.write_raw(2097151, 0)
                t_p = 1927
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
        if pc == 26032:  # 716: ABS DSU
            nxt = 26033
            try:
                m.write16(116, agcmem.cpu_of(26032))
                m.write_raw(2097151, 1074608)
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
        if pc == 26034:  # 718: BMN BON
            nxt = 26035
            try:
                m.write16(116, agcmem.cpu_of(26035))
                m.write_raw(2097151, 1074610)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26133
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074610
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26038:  # 723: DLOAD BPL
            nxt = 26039
            try:
                m.write16(116, agcmem.cpu_of(26039))
                m.write_raw(2097151, 1074614)
                t_p = 1927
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
        if pc == 1074547:  # 636: (SR2)
            nxt = 1074548
            try:
                m.write16(116, agcmem.cpu_of(25971))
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
        if pc == 1074550:  # 639: (DLOAD)
            nxt = 1074551
            try:
                m.write16(116, agcmem.cpu_of(25975))
                m.write_raw(2097151, 0)
                t_p = 1973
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
        if pc == 1074552:  # 642: (DMP)
            nxt = 1074553
            try:
                m.write16(116, agcmem.cpu_of(25978))
                m.write_raw(2097151, 0)
                t_p = 1973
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
        if pc == 1074555:  # 645: (DMP)
            nxt = 1074556
            try:
                m.write16(116, agcmem.cpu_of(25981))
                m.write_raw(2097151, 0)
                t_p = 1975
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
        if pc == 1074558:  # 648: (DAD)
            nxt = 1074559
            try:
                m.write16(116, agcmem.cpu_of(25983))
                m.write_raw(2097151, 0)
                t_p = 28375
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
        if pc == 1074560:  # 650: (PDDL)
            nxt = 1074561
            try:
                m.write16(116, agcmem.cpu_of(25985))
                m.write_raw(2097151, 0)
                t_p = 1973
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
        if pc == 1074562:  # 653: (DMP)
            nxt = 1074563
            try:
                m.write16(116, agcmem.cpu_of(25988))
                m.write_raw(2097151, 0)
                t_p = 2040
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
        if pc == 1074565:  # 656: (ASIN)
            nxt = 1074566
            try:
                m.write16(116, agcmem.cpu_of(25989))
                m.write_raw(2097151, 0)
                t_j = 4999
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074566:  # 657: (PUSH)
            nxt = 1074567
            try:
                m.write16(116, agcmem.cpu_of(25990))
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
        if pc == 1074567:  # 658: (DLOAD)
            nxt = 1074568
            try:
                m.write16(116, agcmem.cpu_of(25992))
                m.write_raw(2097151, 0)
                t_p = 2038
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
        if pc == 1074569:  # 662: (DAD)
            nxt = 1074570
            try:
                m.write16(116, agcmem.cpu_of(25995))
                m.write_raw(2097151, 0)
                t_p = 1993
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
        if pc == 1074573:  # 667: (DSQ)
            nxt = 1074574
            try:
                m.write16(116, agcmem.cpu_of(25998))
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
        if pc == 1074575:  # 671: (DDV)
            nxt = 1074576
            try:
                m.write16(116, agcmem.cpu_of(26001))
                m.write_raw(2097151, 0)
                t_p = 1973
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
        if pc == 1074578:  # 674: (CALL)
            nxt = 1074579
            try:
                m.write16(116, agcmem.cpu_of(26004))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(26005)))
                t_j = 23661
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
        if pc == 1074581:  # 678: (DDV)
            nxt = 1074582
            try:
                m.write16(116, agcmem.cpu_of(26007))
                m.write_raw(2097151, 0)
                t_p = nat.work(22, m.read16(80), 45)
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
        if pc == 1074585:  # 683: (DMP)
            nxt = 1074586
            try:
                m.write16(116, agcmem.cpu_of(26011))
                m.write_raw(2097151, 0)
                t_p = 1983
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
        if pc == 1074588:  # 687: (DDV)
            nxt = 1074589
            try:
                m.write16(116, agcmem.cpu_of(26014))
                m.write_raw(2097151, 0)
                t_p = 215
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
        if pc == 1074591:  # 690: (PUSH)
            nxt = 1074592
            try:
                m.write16(116, agcmem.cpu_of(26016))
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
        if pc == 1074593:  # 692: (DLOAD)
            nxt = 1074594
            try:
                m.write16(116, agcmem.cpu_of(26018))
                m.write_raw(2097151, 0)
                t_p = 27259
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
        if pc == 1074595:  # 695: (DMP)
            nxt = 1074596
            try:
                m.write16(116, agcmem.cpu_of(26021))
                m.write_raw(2097151, 0)
                t_p = 27257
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
        if pc == 1074598:  # 698: (VLOAD)
            nxt = 1074599
            try:
                m.write16(116, agcmem.cpu_of(26023))
                m.write_raw(2097151, 0)
                t_p = 2008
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
        if pc == 1074600:  # 701: (DLOAD)
            nxt = 1074601
            try:
                m.write16(116, agcmem.cpu_of(26025))
                m.write_raw(2097151, 0)
                t_p = 2012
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
        if pc == 1074602:  # 704: (DAD)
            nxt = 1074603
            try:
                m.write16(116, agcmem.cpu_of(26026))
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
        if pc == 1074603:  # 707: (DAD)
            nxt = 1074604
            try:
                m.write16(116, agcmem.cpu_of(26027))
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
        if pc == 1074604:  # 710: (BOVB)
            nxt = 1074605
            try:
                m.write16(116, agcmem.cpu_of(26030))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 26031
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(26030))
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
        if pc == 1074608:  # 716: (DSU)
            nxt = 1074609
            try:
                m.write16(116, agcmem.cpu_of(26033))
                m.write_raw(2097151, 0)
                t_p = 27281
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
        if pc == 1074610:  # 718: (BON)
            nxt = 1074611
            try:
                m.write16(116, agcmem.cpu_of(26037))
                m.write_raw(2097151, 0)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 32), 32)
                if t_on:
                    t_j = 26041
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 26038
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074614:  # 723: (BPL)
            nxt = 1074615
            try:
                m.write16(116, agcmem.cpu_of(26040))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 26251
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 26041
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def GETLEWD(m, pc):
    """Colossus237.REENTRY_CONTROL.GETLEWD"""
    while True:
        if pc == 26041:  # 726: DLOAD DMP
            nxt = 26042
            try:
                m.write16(116, agcmem.cpu_of(26042))
                m.write_raw(2097151, 1074617)
                t_p = 1953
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
        if pc == 26044:  # 730: PDDL DSU
            nxt = 26045
            try:
                m.write16(116, agcmem.cpu_of(26045))
                m.write_raw(2097151, 1074620)
                t_p = 1929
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
        if pc == 26047:  # 734: BDDV
            nxt = 26048
            try:
                m.write16(116, agcmem.cpu_of(26047))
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
        if pc == 1074617:  # 726: (DMP)
            nxt = 1074618
            try:
                m.write16(116, agcmem.cpu_of(26043))
                m.write_raw(2097151, 0)
                t_p = 1927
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
        if pc == 1074620:  # 730: (DSU)
            nxt = 1074621
            try:
                m.write16(116, agcmem.cpu_of(26046))
                m.write_raw(2097151, 0)
                t_p = 1927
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

def LWDSTORE(m, pc):
    """Colossus237.REENTRY_CONTROL.LWDSTORE"""
    while True:
        if pc == 26048:  # 735: STADR
            nxt = 26049
            try:
                m.write16(116, agcmem.cpu_of(26048))
                m.write_raw(2097151, 0)
                nxt = 26049
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26049:  # 736: STORE  DLEWD
            nxt = 26050
            try:
                m.write16(116, agcmem.cpu_of(26049))
                m.write_raw(2097151, 0)
                t_p = 1953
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
        if pc == 26050:  # 737: DAD BMN
            nxt = 26051
            try:
                m.write16(116, agcmem.cpu_of(26051))
                m.write_raw(2097151, 1074626)
                t_p = 2004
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
        if pc == 26053:  # 740: BOV
            nxt = 26054
            try:
                m.write16(116, agcmem.cpu_of(26054))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 26055
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    t_j = 26075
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
        if pc == 26055:  # 742: STORE  LEWD
            nxt = 26056
            try:
                m.write16(116, agcmem.cpu_of(26055))
                m.write_raw(2097151, 0)
                t_p = 2004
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
        if pc == 1074626:  # 737: (BMN)
            nxt = 1074627
            try:
                m.write16(116, agcmem.cpu_of(26052))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26079
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 26053
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SIDETRAK(m, pc):
    """Colossus237.REENTRY_CONTROL.SIDETRAK"""
    while True:
        if pc == 26056:  # 744: EXIT
            nxt = 26057
            try:
                m.write16(116, agcmem.cpu_of(26056))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 26057
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26057:  # 746: CA EBENTRY
            nxt = 26058
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2539)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26058:  # 747: TS EBANK
            nxt = 26059
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(3), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26060
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26059:  # 749: CA PRIO16
            nxt = 26060
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2547)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26060:  # 750: TS PHSPRDT5
            nxt = 26061
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(564), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26062
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26061:  # 752: TC PHASCHNG
            nxt = 26062
            try:
                m.charge(1)
                m.write16(2, 1486)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26063:  # 756: CA PRIO16
            nxt = 26064
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2547)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26064:  # 758: TC PRIOCHNG
            nxt = 26065
            try:
                m.charge(1)
                m.write16(2, 1489)
                nxt = m.jump(m.addr(2627))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26065:  # 760: CAF ADENDEXT
            nxt = 26066
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1556)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26066:  # 761: TS GOTOADDR
            nxt = 26067
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(933), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26068
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26067:  # 763: TC INTPRET
            nxt = 26068
            try:
                m.charge(1)
                m.write16(2, 1492)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26068:  # 765: DLOAD SET
            nxt = 26069
            try:
                m.write16(116, agcmem.cpu_of(26069))
                m.write_raw(2097151, 1074644)
                t_p = 1927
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
        if pc == 26071:  # 768: STODL  DIFFOLD
            nxt = 26072
            try:
                m.write16(116, agcmem.cpu_of(26071))
                m.write_raw(2097151, 1074647)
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
        if pc == 26073:  # 771: STCALL  Q7
            nxt = 26074
            try:
                m.write16(116, agcmem.cpu_of(26073))
                m.write_raw(2097151, 1074649)
                t_p = 1660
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
        if pc == 1074644:  # 765: (SET)
            nxt = 1074645
            try:
                m.write16(116, agcmem.cpu_of(26070))
                m.write_raw(2097151, 0)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 32), 32)
                m.write16(66, ones.or16(t_w, 32))
                nxt = 26071
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074647:  # 768: (DLOAD)
            nxt = 1074648
            try:
                m.write16(116, agcmem.cpu_of(26072))
                m.write_raw(2097151, 0)
                t_p = 27261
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
        if pc == 1074649:  # 771: (CALL)
            nxt = 1074650
            try:
                m.write16(116, agcmem.cpu_of(26074))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(26075)))
                t_j = 25845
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

def LEWDOVFL(m, pc):
    """Colossus237.REENTRY_CONTROL.LEWDOVFL"""
    while True:
        if pc == 26075:  # 774: DLOAD
            nxt = 26076
            try:
                m.write16(116, agcmem.cpu_of(26076))
                m.write_raw(2097151, 0)
                t_p = 28379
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
        if pc == 26077:  # 776: STCALL  LEWD
            nxt = 26078
            try:
                m.write16(116, agcmem.cpu_of(26077))
                m.write_raw(2097151, 1074653)
                t_p = 2004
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
        if pc == 1074653:  # 776: (CALL)
            nxt = 1074654
            try:
                m.write16(116, agcmem.cpu_of(26078))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(26079)))
                t_j = 26251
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

def LEWDPTR(m, pc):
    """Colossus237.REENTRY_CONTROL.LEWDPTR"""
    while True:
        if pc == 26079:  # 779: DLOAD SR1
            nxt = 26080
            try:
                m.write16(116, agcmem.cpu_of(26080))
                m.write_raw(2097151, 1074655)
                t_p = 2004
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
        if pc == 26081:  # 781: DCOMP GOTO
            nxt = 26082
            try:
                m.write16(116, agcmem.cpu_of(26081))
                m.write_raw(2097151, 1074657)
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
        if pc == 1074655:  # 779: (SR1)
            nxt = 1074656
            try:
                m.write16(116, agcmem.cpu_of(26080))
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
        if pc == 1074657:  # 781: (GOTO)
            nxt = 1074658
            try:
                m.write16(116, agcmem.cpu_of(26082))
                m.write_raw(2097151, 0)
                t_j = 26048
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

def NEGAMA(m, pc):
    """Colossus237.REENTRY_CONTROL.NEGAMA"""
    while True:
        if pc == 26083:  # 787: DMP DMP
            nxt = 26084
            try:
                m.write16(116, agcmem.cpu_of(26084))
                m.write_raw(2097151, 1074659)
                t_p = 2038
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
        if pc == 26086:  # 790: PDDL DMP
            nxt = 26087
            try:
                m.write16(116, agcmem.cpu_of(26087))
                m.write_raw(2097151, 1074662)
                t_p = 2004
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
        if pc == 26089:  # 793: PDDL DAD
            nxt = 26090
            try:
                m.write16(116, agcmem.cpu_of(26090))
                m.write_raw(2097151, 1074665)
                t_p = 1967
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
        if pc == 26092:  # 796: DMP DMP
            nxt = 26093
            try:
                m.write16(116, agcmem.cpu_of(26093))
                m.write_raw(2097151, 1074668)
                t_p = 1969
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
        if pc == 26095:  # 799: DDV DDV
            nxt = 26096
            try:
                m.write16(116, agcmem.cpu_of(26096))
                m.write_raw(2097151, 1074671)
                t_p = 1965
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
        if pc == 26098:  # 802: BDSU BDDV
            nxt = 26099
            try:
                m.write16(116, agcmem.cpu_of(26098))
                m.write_raw(2097151, 1074674)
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
        if pc == 26099:  # 805: DAD
            nxt = 26100
            try:
                m.write16(116, agcmem.cpu_of(26100))
                m.write_raw(2097151, 0)
                t_p = 2038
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
        if pc == 26101:  # 807: STCALL  VL
            nxt = 26102
            try:
                m.write16(116, agcmem.cpu_of(26101))
                m.write_raw(2097151, 1074677)
                t_p = 2038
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
        if pc == 26103:  # 811: STODL  Q7
            nxt = 26104
            try:
                m.write16(116, agcmem.cpu_of(26103))
                m.write_raw(2097151, 1074679)
                t_p = 1660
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
        if pc == 26105:  # 814: DSQ
            nxt = 26106
            try:
                m.write16(116, agcmem.cpu_of(26105))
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
        if pc == 26106:  # 815: STODL  VBARS
            nxt = 26107
            try:
                m.write16(116, agcmem.cpu_of(26106))
                m.write_raw(2097151, 1074682)
                t_p = 1973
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
        if pc == 26108:  # 818: GOTO
            nxt = 26109
            try:
                m.write16(116, agcmem.cpu_of(26109))
                m.write_raw(2097151, 0)
                t_j = 25963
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
        if pc == 1074659:  # 787: (DMP)
            nxt = 1074660
            try:
                m.write16(116, agcmem.cpu_of(26085))
                m.write_raw(2097151, 0)
                t_p = 27237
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
        if pc == 1074662:  # 790: (DMP)
            nxt = 1074663
            try:
                m.write16(116, agcmem.cpu_of(26088))
                m.write_raw(2097151, 0)
                t_p = 27237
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
        if pc == 1074665:  # 793: (DAD)
            nxt = 1074666
            try:
                m.write16(116, agcmem.cpu_of(26091))
                m.write_raw(2097151, 0)
                t_p = 27236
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
        if pc == 1074668:  # 796: (DMP)
            nxt = 1074669
            try:
                m.write16(116, agcmem.cpu_of(26094))
                m.write_raw(2097151, 0)
                t_p = 27307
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
        if pc == 1074671:  # 799: (DDV)
            nxt = 1074672
            try:
                m.write16(116, agcmem.cpu_of(26097))
                m.write_raw(2097151, 0)
                t_p = 2038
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
        if pc == 1074674:  # 802: (BDDV)
            nxt = 1074675
            try:
                m.write16(116, agcmem.cpu_of(26098))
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
        if pc == 1074677:  # 807: (CALL)
            nxt = 1074678
            try:
                m.write16(116, agcmem.cpu_of(26102))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(26103)))
                t_j = 26110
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
        if pc == 1074679:  # 811: (DLOAD)
            nxt = 1074680
            try:
                m.write16(116, agcmem.cpu_of(26104))
                m.write_raw(2097151, 0)
                t_p = 2038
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
        if pc == 1074682:  # 815: (DLOAD)
            nxt = 1074683
            try:
                m.write16(116, agcmem.cpu_of(26107))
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

def DHOOKYQ7(m, pc):
    """Colossus237.REENTRY_CONTROL.DHOOKYQ7"""
    while True:
        if pc == 26110:  # 821: SR1 DDV
            nxt = 26111
            try:
                m.write16(116, agcmem.cpu_of(26110))
                m.write_raw(2097151, 1074686)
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
        if pc == 26112:  # 823: BDSU SL1
            nxt = 26113
            try:
                m.write16(116, agcmem.cpu_of(26113))
                m.write_raw(2097151, 1074688)
                t_p = 27351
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
        if pc == 26114:  # 825: DSQ DSU
            nxt = 26115
            try:
                m.write16(116, agcmem.cpu_of(26114))
                m.write_raw(2097151, 1074690)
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
        if pc == 26116:  # 827: DDV RVQ
            nxt = 26117
            try:
                m.write16(116, agcmem.cpu_of(26117))
                m.write_raw(2097151, 1074692)
                t_p = 1935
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
        if pc == 1074686:  # 821: (DDV)
            nxt = 1074687
            try:
                m.write16(116, agcmem.cpu_of(26111))
                m.write_raw(2097151, 0)
                t_p = 1933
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
        if pc == 1074688:  # 823: (SL1)
            nxt = 1074689
            try:
                m.write16(116, agcmem.cpu_of(26113))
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
        if pc == 1074690:  # 825: (DSU)
            nxt = 1074691
            try:
                m.write16(116, agcmem.cpu_of(26115))
                m.write_raw(2097151, 0)
                t_p = 1987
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
        if pc == 1074692:  # 827: (RVQ)
            nxt = 1074693
            try:
                m.write16(116, agcmem.cpu_of(26117))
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

def PRE_2d_HUNT(m, pc):
    """Colossus237.REENTRY_CONTROL.PRE-HUNT"""
    while True:
        if pc == 26118:  # 838: TC INTPRET
            nxt = 26119
            try:
                m.charge(1)
                m.write16(2, 1543)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26119:  # 839: CLEAR CALL
            nxt = 26120
            try:
                m.write16(116, agcmem.cpu_of(26120))
                m.write_raw(2097151, 1074695)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 32), 32)
                m.write16(66, ones.and16(t_w, 65503))
                nxt = 1074695
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26122:  # 842: GOTO
            nxt = 26123
            try:
                m.write16(116, agcmem.cpu_of(26123))
                m.write_raw(2097151, 0)
                t_j = 25845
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
        if pc == 1074695:  # 839: (CALL)
            nxt = 1074696
            try:
                m.write16(116, agcmem.cpu_of(26121))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(26122)))
                t_j = 26124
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

def FOREHUNT(m, pc):
    """Colossus237.REENTRY_CONTROL.FOREHUNT"""
    while True:
        if pc == 26124:  # 846: DLOAD
            nxt = 26125
            try:
                m.write16(116, agcmem.cpu_of(26125))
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
        if pc == 26126:  # 848: STODL  DIFFOLD
            nxt = 26127
            try:
                m.write16(116, agcmem.cpu_of(26126))
                m.write_raw(2097151, 1074702)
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
        if pc == 26128:  # 850: STODL  DLEWD
            nxt = 26129
            try:
                m.write16(116, agcmem.cpu_of(26128))
                m.write_raw(2097151, 1074704)
                t_p = 1953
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
        if pc == 26130:  # 852: STORE  LEWD
            nxt = 26131
            try:
                m.write16(116, agcmem.cpu_of(26130))
                m.write_raw(2097151, 0)
                t_p = 2004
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
        if pc == 26131:  # 853: RVQ
            nxt = 26132
            try:
                m.write16(116, agcmem.cpu_of(26131))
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
        if pc == 1074702:  # 848: (DLOAD)
            nxt = 1074703
            try:
                m.write16(116, agcmem.cpu_of(26127))
                m.write_raw(2097151, 0)
                t_p = 27245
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
        if pc == 1074704:  # 850: (DLOAD)
            nxt = 1074705
            try:
                m.write16(116, agcmem.cpu_of(26129))
                m.write_raw(2097151, 0)
                t_p = 27239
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

def GOTOUPSY(m, pc):
    """Colossus237.REENTRY_CONTROL.GOTOUPSY"""
    while True:
        if pc == 26133:  # 863: RTB
            nxt = 26134
            try:
                m.write16(116, agcmem.cpu_of(26134))
                m.write_raw(2097151, 0)
                m.write16(116, agcmem.cpu_of(26134))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 26912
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

def UPCONTRL(m, pc):
    """Colossus237.REENTRY_CONTROL.UPCONTRL"""
    while True:
        if pc == 26135:  # 870: DLOAD DSU
            nxt = 26136
            try:
                m.write16(116, agcmem.cpu_of(26136))
                m.write_raw(2097151, 1074711)
                t_p = 1951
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
        if pc == 26138:  # 873: BMN SET
            nxt = 26139
            try:
                m.write16(116, agcmem.cpu_of(26139))
                m.write_raw(2097151, 1074714)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26141
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074714
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26141:  # 877: DLOAD DSU
            nxt = 26142
            try:
                m.write16(116, agcmem.cpu_of(26142))
                m.write_raw(2097151, 1074717)
                t_p = 1979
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
        if pc == 26144:  # 880: BPL DLOAD
            nxt = 26145
            try:
                m.write16(116, agcmem.cpu_of(26145))
                m.write_raw(2097151, 1074720)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 26282
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074720
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26147:  # 883: DSU BMN
            nxt = 26148
            try:
                m.write16(116, agcmem.cpu_of(26148))
                m.write_raw(2097151, 1074723)
                t_p = 1660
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
        if pc == 26150:  # 886: DLOAD BPL
            nxt = 26151
            try:
                m.write16(116, agcmem.cpu_of(26151))
                m.write_raw(2097151, 1074726)
                t_p = 1983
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
        if pc == 1074711:  # 870: (DSU)
            nxt = 1074712
            try:
                m.write16(116, agcmem.cpu_of(26137))
                m.write_raw(2097151, 0)
                t_p = 27279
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
        if pc == 1074714:  # 873: (SET)
            nxt = 1074715
            try:
                m.write16(116, agcmem.cpu_of(26140))
                m.write_raw(2097151, 0)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 64), 64)
                m.write16(66, ones.or16(t_w, 64))
                nxt = 26141
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074717:  # 877: (DSU)
            nxt = 1074718
            try:
                m.write16(116, agcmem.cpu_of(26143))
                m.write_raw(2097151, 0)
                t_p = 213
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
        if pc == 1074720:  # 880: (DLOAD)
            nxt = 1074721
            try:
                m.write16(116, agcmem.cpu_of(26146))
                m.write_raw(2097151, 0)
                t_p = 1951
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
        if pc == 1074723:  # 883: (BMN)
            nxt = 1074724
            try:
                m.write16(116, agcmem.cpu_of(26149))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26309
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 26150
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074726:  # 886: (BPL)
            nxt = 1074727
            try:
                m.write16(116, agcmem.cpu_of(26152))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 26159
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 26153
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def VLTEST(m, pc):
    """Colossus237.REENTRY_CONTROL.VLTEST"""
    while True:
        if pc == 26153:  # 890: DLOAD DSU
            nxt = 26154
            try:
                m.write16(116, agcmem.cpu_of(26154))
                m.write_raw(2097151, 1074729)
                t_p = 1979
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
        if pc == 26156:  # 893: DSU BMN
            nxt = 26157
            try:
                m.write16(116, agcmem.cpu_of(26157))
                m.write_raw(2097151, 1074732)
                t_p = 27251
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
        if pc == 1074729:  # 890: (DSU)
            nxt = 1074730
            try:
                m.write16(116, agcmem.cpu_of(26155))
                m.write_raw(2097151, 0)
                t_p = 2038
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
        if pc == 1074732:  # 893: (BMN)
            nxt = 1074733
            try:
                m.write16(116, agcmem.cpu_of(26158))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26326
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 26159
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CONT1(m, pc):
    """Colossus237.REENTRY_CONTROL.CONT1"""
    while True:
        if pc == 26159:  # 897: DLOAD
            nxt = 26160
            try:
                m.write16(116, agcmem.cpu_of(26160))
                m.write_raw(2097151, 0)
                t_p = 1951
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
        if pc == 26161:  # 899: DSU BMN
            nxt = 26162
            try:
                m.write16(116, agcmem.cpu_of(26162))
                m.write_raw(2097151, 1074737)
                t_p = 215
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
        if pc == 26164:  # 902: DLOAD GOTO
            nxt = 26165
            try:
                m.write16(116, agcmem.cpu_of(26165))
                m.write_raw(2097151, 1074740)
                t_p = 1939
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
        if pc == 1074737:  # 899: (BMN)
            nxt = 1074738
            try:
                m.write16(116, agcmem.cpu_of(26163))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26167
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 26164
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074740:  # 902: (GOTO)
            nxt = 1074741
            try:
                m.write16(116, agcmem.cpu_of(26166))
                m.write_raw(2097151, 0)
                t_j = 26448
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

def CONT3(m, pc):
    """Colossus237.REENTRY_CONTROL.CONT3"""
    while True:
        if pc == 26167:  # 906: DLOAD DMP
            nxt = 26168
            try:
                m.write16(116, agcmem.cpu_of(26168))
                m.write_raw(2097151, 1074743)
                t_p = 1951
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
        if pc == 26170:  # 910: DAD SQRT
            nxt = 26171
            try:
                m.write16(116, agcmem.cpu_of(26171))
                m.write_raw(2097151, 1074746)
                t_p = 1987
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
        if pc == 26172:  # 912: BDSU DMP
            nxt = 26173
            try:
                m.write16(116, agcmem.cpu_of(26173))
                m.write_raw(2097151, 1074748)
                t_p = 28379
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
        if pc == 26175:  # 915: STORE  VREF
            nxt = 26176
            try:
                m.write16(116, agcmem.cpu_of(26175))
                m.write_raw(2097151, 0)
                t_p = 623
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
        if pc == 26176:  # 917: BDSU DMP
            nxt = 26177
            try:
                m.write16(116, agcmem.cpu_of(26177))
                m.write_raw(2097151, 1074752)
                t_p = 213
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
        if pc == 26179:  # 920: STODL  RDOTREF
            nxt = 26180
            try:
                m.write16(116, agcmem.cpu_of(26179))
                m.write_raw(2097151, 1074755)
                t_p = 621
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
        if pc == 26181:  # 923: DSU BMN
            nxt = 26182
            try:
                m.write16(116, agcmem.cpu_of(26182))
                m.write_raw(2097151, 1074757)
                t_p = 623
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
        if pc == 26184:  # 927: PUSH PUSH
            nxt = 26185
            try:
                m.write16(116, agcmem.cpu_of(26184))
                m.write_raw(2097151, 1074760)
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
        if pc == 26185:  # 928: DMP DDV
            nxt = 26186
            try:
                m.write16(116, agcmem.cpu_of(26186))
                m.write_raw(2097151, 1074761)
                t_p = 1967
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
        if pc == 26188:  # 931: DAD DMP
            nxt = 26189
            try:
                m.write16(116, agcmem.cpu_of(26189))
                m.write_raw(2097151, 1074764)
                t_p = 27305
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
        if pc == 26191:  # 934: DMP DMP
            nxt = 26192
            try:
                m.write16(116, agcmem.cpu_of(26191))
                m.write_raw(2097151, 1074767)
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
        if pc == 26192:  # 936: DDV
            nxt = 26193
            try:
                m.write16(116, agcmem.cpu_of(26193))
                m.write_raw(2097151, 0)
                t_p = 1965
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
        if pc == 26194:  # 938: DDV BDSU
            nxt = 26195
            try:
                m.write16(116, agcmem.cpu_of(26195))
                m.write_raw(2097151, 1074770)
                t_p = 623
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
        if pc == 26197:  # 941: STORE  RDOTREF
            nxt = 26198
            try:
                m.write16(116, agcmem.cpu_of(26197))
                m.write_raw(2097151, 0)
                t_p = 621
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
        if pc == 1074743:  # 906: (DMP)
            nxt = 1074744
            try:
                m.write16(116, agcmem.cpu_of(26169))
                m.write_raw(2097151, 0)
                t_p = 1935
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
        if pc == 1074746:  # 910: (SQRT)
            nxt = 1074747
            try:
                m.write16(116, agcmem.cpu_of(26171))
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
        if pc == 1074748:  # 912: (DMP)
            nxt = 1074749
            try:
                m.write16(116, agcmem.cpu_of(26174))
                m.write_raw(2097151, 0)
                t_p = 1933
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
        if pc == 1074752:  # 917: (DMP)
            nxt = 1074753
            try:
                m.write16(116, agcmem.cpu_of(26178))
                m.write_raw(2097151, 0)
                t_p = 2004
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
        if pc == 1074755:  # 920: (DLOAD)
            nxt = 1074756
            try:
                m.write16(116, agcmem.cpu_of(26180))
                m.write_raw(2097151, 0)
                t_p = 1977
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
        if pc == 1074757:  # 923: (BMN)
            nxt = 1074758
            try:
                m.write16(116, agcmem.cpu_of(26183))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26198
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 26184
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074760:  # 927: (PUSH)
            nxt = 1074761
            try:
                m.write16(116, agcmem.cpu_of(26184))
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
        if pc == 1074761:  # 928: (DDV)
            nxt = 1074762
            try:
                m.write16(116, agcmem.cpu_of(26187))
                m.write_raw(2097151, 0)
                t_p = 1969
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
        if pc == 1074764:  # 931: (DMP)
            nxt = 1074765
            try:
                m.write16(116, agcmem.cpu_of(26190))
                m.write_raw(2097151, 0)
                t_p = 27307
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
        if pc == 1074767:  # 934: (DMP)
            nxt = 1074768
            try:
                m.write16(116, agcmem.cpu_of(26191))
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
        if pc == 1074770:  # 938: (BDSU)
            nxt = 1074771
            try:
                m.write16(116, agcmem.cpu_of(26196))
                m.write_raw(2097151, 0)
                t_p = 621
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

def CONTINU2(m, pc):
    """Colossus237.REENTRY_CONTROL.CONTINU2"""
    while True:
        if pc == 26198:  # 943: DLOAD DSU
            nxt = 26199
            try:
                m.write16(116, agcmem.cpu_of(26199))
                m.write_raw(2097151, 1074774)
                t_p = 1951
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
        if pc == 26201:  # 946: BOVB BMN
            nxt = 26202
            try:
                m.write16(116, agcmem.cpu_of(26202))
                m.write_raw(2097151, 1074777)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 1074777
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(26202))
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
        if pc == 26204:  # 949: DLOAD DSU
            nxt = 26205
            try:
                m.write16(116, agcmem.cpu_of(26205))
                m.write_raw(2097151, 1074780)
                t_p = 1971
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
        if pc == 26207:  # 952: PDDL DSU
            nxt = 26208
            try:
                m.write16(116, agcmem.cpu_of(26208))
                m.write_raw(2097151, 1074783)
                t_p = 1951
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
        if pc == 26210:  # 955: DDV STADR
            nxt = 26211
            try:
                m.write16(116, agcmem.cpu_of(26210))
                m.write_raw(2097151, 1074786)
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
        if pc == 26211:  # 956: STORE  FACTOR
            nxt = 26212
            try:
                m.write16(116, agcmem.cpu_of(26211))
                m.write_raw(2097151, 0)
                t_p = 1931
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
        if pc == 1074774:  # 943: (DSU)
            nxt = 1074775
            try:
                m.write16(116, agcmem.cpu_of(26200))
                m.write_raw(2097151, 0)
                t_p = 27337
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
        if pc == 1074777:  # 946: (BMN)
            nxt = 1074778
            try:
                m.write16(116, agcmem.cpu_of(26203))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26212
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 26204
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074780:  # 949: (DSU)
            nxt = 1074781
            try:
                m.write16(116, agcmem.cpu_of(26206))
                m.write_raw(2097151, 0)
                t_p = 1660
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
        if pc == 1074783:  # 952: (DSU)
            nxt = 1074784
            try:
                m.write16(116, agcmem.cpu_of(26209))
                m.write_raw(2097151, 0)
                t_p = 1660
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
        if pc == 1074786:  # 955: (STADR)
            nxt = 1074787
            try:
                m.write16(116, agcmem.cpu_of(26210))
                m.write_raw(2097151, 0)
                nxt = 26211
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def UPCNTRL3(m, pc):
    """Colossus237.REENTRY_CONTROL.UPCNTRL3"""
    while True:
        if pc == 26212:  # 964: DLOAD
            nxt = 26213
            try:
                m.write16(116, agcmem.cpu_of(26213))
                m.write_raw(2097151, 0)
                t_p = 1983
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
        if pc == 26214:  # 966: DSU DMP
            nxt = 26215
            try:
                m.write16(116, agcmem.cpu_of(26215))
                m.write_raw(2097151, 1074790)
                t_p = 621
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
        if pc == 26217:  # 969: DDV DAD
            nxt = 26218
            try:
                m.write16(116, agcmem.cpu_of(26218))
                m.write_raw(2097151, 1074793)
                t_p = 27271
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
        if pc == 26220:  # 972: DSU DMP
            nxt = 26221
            try:
                m.write16(116, agcmem.cpu_of(26221))
                m.write_raw(2097151, 1074796)
                t_p = 623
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
        if pc == 26223:  # 975: DDV PUSH
            nxt = 26224
            try:
                m.write16(116, agcmem.cpu_of(26224))
                m.write_raw(2097151, 1074799)
                t_p = 27273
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
        if pc == 26225:  # 978: BOV ABS
            nxt = 26226
            try:
                m.write16(116, agcmem.cpu_of(26226))
                m.write_raw(2097151, 1074801)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 1074801
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    t_j = 26421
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
        if pc == 26227:  # 980: DSU BMN
            nxt = 26228
            try:
                m.write16(116, agcmem.cpu_of(26228))
                m.write_raw(2097151, 1074803)
                t_p = 27323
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
        if pc == 26230:  # 983: DMP DAD
            nxt = 26231
            try:
                m.write16(116, agcmem.cpu_of(26231))
                m.write_raw(2097151, 1074806)
                t_p = 27241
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
        if pc == 26233:  # 986: SIGN PUSH
            nxt = 26234
            try:
                m.write16(116, agcmem.cpu_of(26233))
                m.write_raw(2097151, 1074809)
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
        if pc == 1074790:  # 966: (DMP)
            nxt = 1074791
            try:
                m.write16(116, agcmem.cpu_of(26216))
                m.write_raw(2097151, 0)
                t_p = 1931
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
        if pc == 1074793:  # 969: (DAD)
            nxt = 1074794
            try:
                m.write16(116, agcmem.cpu_of(26219))
                m.write_raw(2097151, 0)
                t_p = 1979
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
        if pc == 1074796:  # 972: (DMP)
            nxt = 1074797
            try:
                m.write16(116, agcmem.cpu_of(26222))
                m.write_raw(2097151, 0)
                t_p = 1931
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
        if pc == 1074799:  # 975: (PUSH)
            nxt = 1074800
            try:
                m.write16(116, agcmem.cpu_of(26224))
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
        if pc == 1074801:  # 978: (ABS)
            nxt = 1074802
            try:
                m.write16(116, agcmem.cpu_of(26226))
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
        if pc == 1074803:  # 980: (BMN)
            nxt = 1074804
            try:
                m.write16(116, agcmem.cpu_of(26229))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26234
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 26230
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074806:  # 983: (DAD)
            nxt = 1074807
            try:
                m.write16(116, agcmem.cpu_of(26232))
                m.write_raw(2097151, 0)
                t_p = 27323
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
        if pc == 1074809:  # 986: (PUSH)
            nxt = 1074810
            try:
                m.write16(116, agcmem.cpu_of(26233))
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

def NEXT1(m, pc):
    """Colossus237.REENTRY_CONTROL.NEXT1"""
    while True:
        if pc == 26234:  # 988: DLOAD SL4
            nxt = 26235
            try:
                m.write16(116, agcmem.cpu_of(26234))
                m.write_raw(2097151, 1074810)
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
        if pc == 26235:  # 991: DAD
            nxt = 26236
            try:
                m.write16(116, agcmem.cpu_of(26236))
                m.write_raw(2097151, 0)
                t_p = 2004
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
        if pc == 1074810:  # 988: (SL4)
            nxt = 1074811
            try:
                m.write16(116, agcmem.cpu_of(26234))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(100))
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

def NEGTESTS(m, pc):
    """Colossus237.REENTRY_CONTROL.NEGTESTS"""
    while True:
        if pc == 26237:  # 993: BOV PUSH
            nxt = 26238
            try:
                m.write16(116, agcmem.cpu_of(26238))
                m.write_raw(2097151, 1074813)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 1074813
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    t_j = 26421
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
        if pc == 26239:  # 995: STODL  L/D
            nxt = 26240
            try:
                m.write16(116, agcmem.cpu_of(26239))
                m.write_raw(2097151, 1074815)
                t_p = 1947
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
        if pc == 26241:  # 999: DSU BMN
            nxt = 26242
            try:
                m.write16(116, agcmem.cpu_of(26242))
                m.write_raw(2097151, 1074817)
                t_p = 27277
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
        if pc == 26244:  # 1002: CLEAR DLOAD
            nxt = 26245
            try:
                m.write16(116, agcmem.cpu_of(26245))
                m.write_raw(2097151, 1074820)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 8), 8)
                m.write16(66, ones.and16(t_w, 65527))
                nxt = 1074820
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26246:  # 1005: BPL DLOAD
            nxt = 26247
            try:
                m.write16(116, agcmem.cpu_of(26247))
                m.write_raw(2097151, 1074822)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 26449
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074822
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26249:  # 1008: STCALL  L/D
            nxt = 26250
            try:
                m.write16(116, agcmem.cpu_of(26249))
                m.write_raw(2097151, 1074825)
                t_p = 1947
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
        if pc == 1074813:  # 993: (PUSH)
            nxt = 1074814
            try:
                m.write16(116, agcmem.cpu_of(26238))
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
        if pc == 1074815:  # 995: (DLOAD)
            nxt = 1074816
            try:
                m.write16(116, agcmem.cpu_of(26240))
                m.write_raw(2097151, 0)
                t_p = 1951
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
        if pc == 1074817:  # 999: (BMN)
            nxt = 1074818
            try:
                m.write16(116, agcmem.cpu_of(26243))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26449
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 26244
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074820:  # 1002: (DLOAD)
            nxt = 1074821
            try:
                m.write16(116, agcmem.cpu_of(26245))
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
        if pc == 1074822:  # 1005: (DLOAD)
            nxt = 1074823
            try:
                m.write16(116, agcmem.cpu_of(26248))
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
        if pc == 1074825:  # 1008: (CALL)
            nxt = 1074826
            try:
                m.write16(116, agcmem.cpu_of(26250))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(26251)))
                t_j = 26449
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

def DCONSTD(m, pc):
    """Colossus237.REENTRY_CONTROL.DCONSTD"""
    while True:
        if pc == 26251:  # 1011: DLOAD
            nxt = 26252
            try:
                m.write16(116, agcmem.cpu_of(26252))
                m.write_raw(2097151, 0)
                t_p = 1927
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
        if pc == 26253:  # 1014: STODL  DIFFOLD
            nxt = 26254
            try:
                m.write16(116, agcmem.cpu_of(26253))
                m.write_raw(2097151, 1074829)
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
        if pc == 26255:  # 1017: STORE  Q7
            nxt = 26256
            try:
                m.write16(116, agcmem.cpu_of(26255))
                m.write_raw(2097151, 0)
                t_p = 1660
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
        if pc == 1074829:  # 1014: (DLOAD)
            nxt = 1074830
            try:
                m.write16(116, agcmem.cpu_of(26254))
                m.write_raw(2097151, 0)
                t_p = 27261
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

def BECONSTD(m, pc):
    """Colossus237.REENTRY_CONTROL.BECONSTD"""
    while True:
        if pc == 26256:  # 1019: SSP RTB
            nxt = 26257
            try:
                m.write16(116, agcmem.cpu_of(26258))
                m.write_raw(2097151, 1074832)
                t_p = 1957
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(21749))
                nxt = 1074832
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074832:  # 1019: (RTB)
            nxt = 1074833
            try:
                m.write16(116, agcmem.cpu_of(26259))
                m.write_raw(2097151, 0)
                m.write16(116, agcmem.cpu_of(26259))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 26949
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

def CONSTD(m, pc):
    """Colossus237.REENTRY_CONTROL.CONSTD"""
    while True:
        if pc == 26260:  # 1024: BOVB
            nxt = 26261
            try:
                m.write16(116, agcmem.cpu_of(26261))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 26262
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(26261))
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
        if pc == 26262:  # 1027: DLOAD DMP
            nxt = 26263
            try:
                m.write16(116, agcmem.cpu_of(26263))
                m.write_raw(2097151, 1074838)
                t_p = 1963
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
        if pc == 26265:  # 1030: PDDL DMP
            nxt = 26266
            try:
                m.write16(116, agcmem.cpu_of(26266))
                m.write_raw(2097151, 1074841)
                t_p = 27313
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
        if pc == 26268:  # 1033: DDV DAD
            nxt = 26269
            try:
                m.write16(116, agcmem.cpu_of(26269))
                m.write_raw(2097151, 1074844)
                t_p = 1979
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
        if pc == 26271:  # 1036: DMP DAD
            nxt = 26272
            try:
                m.write16(116, agcmem.cpu_of(26272))
                m.write_raw(2097151, 1074847)
                t_p = 27285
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
        if pc == 26273:  # 1038: PDDL
            nxt = 26274
            try:
                m.write16(116, agcmem.cpu_of(26274))
                m.write_raw(2097151, 0)
                t_p = 1991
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
        if pc == 1074838:  # 1027: (DMP)
            nxt = 1074839
            try:
                m.write16(116, agcmem.cpu_of(26264))
                m.write_raw(2097151, 0)
                t_p = 1989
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
        if pc == 1074841:  # 1030: (DMP)
            nxt = 1074842
            try:
                m.write16(116, agcmem.cpu_of(26267))
                m.write_raw(2097151, 0)
                t_p = 1991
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
        if pc == 1074844:  # 1033: (DAD)
            nxt = 1074845
            try:
                m.write16(116, agcmem.cpu_of(26270))
                m.write_raw(2097151, 0)
                t_p = 1983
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
        if pc == 1074847:  # 1036: (DAD)
            nxt = 1074848
            try:
                m.write16(116, agcmem.cpu_of(26272))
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

def CONSTD1(m, pc):
    """Colossus237.REENTRY_CONTROL.CONSTD1"""
    while True:
        if pc == 26275:  # 1041: BDSU
            nxt = 26276
            try:
                m.write16(116, agcmem.cpu_of(26276))
                m.write_raw(2097151, 0)
                t_p = 1951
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
        if pc == 26277:  # 1043: DMP DAD
            nxt = 26278
            try:
                m.write16(116, agcmem.cpu_of(26278))
                m.write_raw(2097151, 1074853)
                t_p = 27283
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
        if pc == 26279:  # 1045: SL GOTO
            nxt = 26280
            try:
                m.write16(116, agcmem.cpu_of(26280))
                m.write_raw(2097151, 1074855)
                m.write16(78, ones.ext16(1160))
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
        if pc == 1074853:  # 1043: (DAD)
            nxt = 1074854
            try:
                m.write16(116, agcmem.cpu_of(26278))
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
        if pc == 1074855:  # 1045: (GOTO)
            nxt = 1074856
            try:
                m.write16(116, agcmem.cpu_of(26281))
                m.write_raw(2097151, 0)
                t_j = 26237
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

def DOWNCNTL(m, pc):
    """Colossus237.REENTRY_CONTROL.DOWNCNTL"""
    while True:
        if pc == 26282:  # 1050: BOVB
            nxt = 26283
            try:
                m.write16(116, agcmem.cpu_of(26283))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 26284
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(26283))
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
        if pc == 26284:  # 1053: DLOAD SR
            nxt = 26285
            try:
                m.write16(116, agcmem.cpu_of(26285))
                m.write_raw(2097151, 1074860)
                t_p = 1939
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
        if pc == 26287:  # 1056: PDDL DSU
            nxt = 26288
            try:
                m.write16(116, agcmem.cpu_of(26288))
                m.write_raw(2097151, 1074863)
                t_p = 1979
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
        if pc == 26290:  # 1059: DMP DAD
            nxt = 26291
            try:
                m.write16(116, agcmem.cpu_of(26291))
                m.write_raw(2097151, 1074866)
                t_p = 1939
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
        if pc == 26293:  # 1063: DMP DAD
            nxt = 26294
            try:
                m.write16(116, agcmem.cpu_of(26294))
                m.write_raw(2097151, 1074869)
                t_p = 27285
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
        if pc == 26295:  # 1066: PDDL DSU
            nxt = 26296
            try:
                m.write16(116, agcmem.cpu_of(26296))
                m.write_raw(2097151, 1074871)
                t_p = 213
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
        if pc == 26298:  # 1069: DSQ DMP
            nxt = 26299
            try:
                m.write16(116, agcmem.cpu_of(26298))
                m.write_raw(2097151, 1074874)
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
        if pc == 26300:  # 1071: DDV PDDL
            nxt = 26301
            try:
                m.write16(116, agcmem.cpu_of(26301))
                m.write_raw(2097151, 1074876)
                t_p = 27321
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
        if pc == 26303:  # 1074: DSQ DDV
            nxt = 26304
            try:
                m.write16(116, agcmem.cpu_of(26303))
                m.write_raw(2097151, 1074879)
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
        if pc == 26305:  # 1076: BDDV DSU
            nxt = 26306
            try:
                m.write16(116, agcmem.cpu_of(26306))
                m.write_raw(2097151, 1074881)
                t_p = 215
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
        if pc == 26307:  # 1079: GOTO
            nxt = 26308
            try:
                m.write16(116, agcmem.cpu_of(26308))
                m.write_raw(2097151, 0)
                t_j = 26275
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
        if pc == 1074860:  # 1053: (SR)
            nxt = 1074861
            try:
                m.write16(116, agcmem.cpu_of(26286))
                m.write_raw(2097151, 0)
                m.write16(78, ones.ext16(1416))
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
        if pc == 1074863:  # 1056: (DSU)
            nxt = 1074864
            try:
                m.write16(116, agcmem.cpu_of(26289))
                m.write_raw(2097151, 0)
                t_p = 213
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
        if pc == 1074866:  # 1059: (DAD)
            nxt = 1074867
            try:
                m.write16(116, agcmem.cpu_of(26292))
                m.write_raw(2097151, 0)
                t_p = 1983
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
        if pc == 1074869:  # 1063: (DAD)
            nxt = 1074870
            try:
                m.write16(116, agcmem.cpu_of(26294))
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
        if pc == 1074871:  # 1066: (DSU)
            nxt = 1074872
            try:
                m.write16(116, agcmem.cpu_of(26297))
                m.write_raw(2097151, 0)
                t_p = 1979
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
        if pc == 1074874:  # 1069: (DMP)
            nxt = 1074875
            try:
                m.write16(116, agcmem.cpu_of(26299))
                m.write_raw(2097151, 0)
                t_p = 1939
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
        if pc == 1074876:  # 1071: (PDDL)
            nxt = 1074877
            try:
                m.write16(116, agcmem.cpu_of(26302))
                m.write_raw(2097151, 0)
                t_p = 213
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
        if pc == 1074879:  # 1074: (DDV)
            nxt = 1074880
            try:
                m.write16(116, agcmem.cpu_of(26304))
                m.write_raw(2097151, 0)
                t_p = 1937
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
        if pc == 1074881:  # 1076: (DSU)
            nxt = 1074882
            try:
                m.write16(116, agcmem.cpu_of(26306))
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

def KEP(m, pc):
    """Colossus237.REENTRY_CONTROL.KEP"""
    while True:
        if pc == 26309:  # 1089: RTB SSP
            nxt = 26310
            try:
                m.write16(116, agcmem.cpu_of(26310))
                m.write_raw(2097151, 1074885)
                m.write16(116, agcmem.cpu_of(26310))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 26939
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074885:  # 1089: (SSP)
            nxt = 1074886
            try:
                m.write16(116, agcmem.cpu_of(26312))
                m.write_raw(2097151, 0)
                t_p = 1957
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(22217))
                nxt = 26313
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def KEP2(m, pc):
    """Colossus237.REENTRY_CONTROL.KEP2"""
    while True:
        if pc == 26313:  # 1098: DLOAD DSU
            nxt = 26314
            try:
                m.write16(116, agcmem.cpu_of(26314))
                m.write_raw(2097151, 1074889)
                t_p = 27253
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
        if pc == 26316:  # 1101: BMN TLOAD
            nxt = 26317
            try:
                m.write16(116, agcmem.cpu_of(26317))
                m.write_raw(2097151, 1074892)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26326
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074892
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26319:  # 1107: STORE  MPAC +2
            nxt = 26320
            try:
                m.write16(116, agcmem.cpu_of(26319))
                m.write_raw(2097151, 0)
                t_p = 110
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
        if pc == 26320:  # 1109: BON TLOAD
            nxt = 26321
            try:
                m.write16(116, agcmem.cpu_of(26322))
                m.write_raw(2097151, 1074896)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 4), 4)
                if t_on:
                    t_j = 26324
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074896
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26324:  # 1113: STCALL  ROLLC
            nxt = 26325
            try:
                m.write16(116, agcmem.cpu_of(26324))
                m.write_raw(2097151, 1074900)
                t_p = 1741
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
        if pc == 1074889:  # 1098: (DSU)
            nxt = 1074890
            try:
                m.write16(116, agcmem.cpu_of(26315))
                m.write_raw(2097151, 0)
                t_p = 1951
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
        if pc == 1074892:  # 1101: (TLOAD)
            nxt = 1074893
            try:
                m.write16(116, agcmem.cpu_of(26318))
                m.write_raw(2097151, 0)
                t_p = 1741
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
        if pc == 1074896:  # 1109: (TLOAD)
            nxt = 1074897
            try:
                m.write16(116, agcmem.cpu_of(26323))
                m.write_raw(2097151, 0)
                t_p = 27353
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
        if pc == 1074900:  # 1113: (CALL)
            nxt = 1074901
            try:
                m.write16(116, agcmem.cpu_of(26325))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(26326)))
                t_j = 26882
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

def PREFINAL(m, pc):
    """Colossus237.REENTRY_CONTROL.PREFINAL"""
    while True:
        if pc == 26326:  # 1122: SSP RTB
            nxt = 26327
            try:
                m.write16(116, agcmem.cpu_of(26328))
                m.write_raw(2097151, 1074902)
                t_p = 1957
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(22230))
                nxt = 1074902
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26330:  # 1131: SET SSP
            nxt = 26331
            try:
                m.write16(116, agcmem.cpu_of(26331))
                m.write_raw(2097151, 1074906)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 128), 128)
                m.write16(66, ones.or16(t_w, 128))
                nxt = 1074906
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074902:  # 1122: (RTB)
            nxt = 1074903
            try:
                m.write16(116, agcmem.cpu_of(26329))
                m.write_raw(2097151, 0)
                m.write16(116, agcmem.cpu_of(26329))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 26943
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074906:  # 1131: (SSP)
            nxt = 1074907
            try:
                m.write16(116, agcmem.cpu_of(26333))
                m.write_raw(2097151, 0)
                t_p = 1957
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), ones.ext16(22238))
                nxt = 26334
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PREDICT3(m, pc):
    """Colossus237.REENTRY_CONTROL.PREDICT3"""
    while True:
        if pc == 26334:  # 1137: DLOAD DSU
            nxt = 26335
            try:
                m.write16(116, agcmem.cpu_of(26335))
                m.write_raw(2097151, 1074910)
                t_p = 1979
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
        if pc == 26337:  # 1140: BMN EXIT
            nxt = 26338
            try:
                m.write16(116, agcmem.cpu_of(26338))
                m.write_raw(2097151, 1074913)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26501
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074913
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26339:  # 1143: CA EBENTRY
            nxt = 26340
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2539)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26340:  # 1144: TS EBANK
            nxt = 26341
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(3), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26342
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26341:  # 1146: CA TWELVE
            nxt = 26342
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2992)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074910:  # 1137: (DSU)
            nxt = 1074911
            try:
                m.write16(116, agcmem.cpu_of(26336))
                m.write_raw(2097151, 0)
                t_p = 27275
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
        if pc == 1074913:  # 1140: (EXIT)
            nxt = 1074914
            try:
                m.write16(116, agcmem.cpu_of(26338))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 26339
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def BACK(m, pc):
    """Colossus237.REENTRY_CONTROL.BACK"""
    while True:
        if pc == 26342:  # 1147: TS JJ
            nxt = 26343
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1017), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26344
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26343:  # 1149: CS V
            nxt = 26344
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(955))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26344:  # 1150: INDEX JJ
            nxt = 26345
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(1017))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 26345:  # 1151: AD VREFER
            nxt = 26346
            try:
                t_r = m.reword(26521, 0, 'ad')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 26345)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1945))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26346:  # 1152: CCS A
            nxt = 26347
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 26350
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 26349
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 26348
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26347:  # 1153: CCS JJ
            nxt = 26348
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(1017)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 26351
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 26350
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 26349
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26348:  # 1154: TCF BACK
            nxt = 26349
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1766))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26349:  # 1155: AD ONE
            nxt = 26350
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26350:  # 1156: TS TEM1B
            nxt = 26351
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(934), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26352
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26351:  # 1158: INDEX JJ
            nxt = 26352
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(1017))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 26352:  # 1159: CS VREFER
            nxt = 26353
            try:
                t_r = m.reword(18329, 0, 'cs')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 26352)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(1945))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26353:  # 1160: INDEX JJ
            nxt = 26354
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(1017))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 26354:  # 1161: AD VREFER + 1
            nxt = 26355
            try:
                t_r = m.reword(26522, 0, 'ad')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 26354)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1946))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26355:  # 1162: XCH TEM1B
            nxt = 26356
            try:
                m.charge(2)
                t_k = m.read16(m.addr(934))
                t_r = m.read16(0)
                m.write16(m.addr(934), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26356:  # 1163: ZL
            nxt = 26357
            try:
                m.charge(2)
                m.write16(1, 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26357:  # 1164: EXTEND
            nxt = 26358
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 26358:  # 1165: DV TEM1B
            nxt = 26359
            try:
                m.charge(6)
                t_q = ones.dv(ones.corr15(m.read16(0)), ones.corr15(m.read16(1)), ones.corr15(m.read16(m.addr(934))))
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
        if pc == 26359:  # 1166: TS GRAD
            nxt = 26360
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(937), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26361
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26360:  # 1168: CAF FIVE
            nxt = 26361
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2509)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def BACK2(m, pc):
    """Colossus237.REENTRY_CONTROL.BACK2"""
    while True:
        if pc == 26361:  # 1171: TS MM
            nxt = 26362
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(936), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26363
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26362:  # 1172: CAF THIRTEEN
            nxt = 26363
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2512)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26363:  # 1173: ADS JJ
            nxt = 26364
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(1017)))
                m.write16(0, t_s)
                m.write16(m.addr(1017), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26364:  # 1174: INDEX A
            nxt = 26365
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 26365:  # 1175: CS VREFER
            nxt = 26366
            try:
                t_r = m.reword(18329, 0, 'cs')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 26365)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(1945))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26366:  # 1176: INDEX JJ
            nxt = 26367
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(1017))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 26367:  # 1177: AD VREFER + 1
            nxt = 26368
            try:
                t_r = m.reword(26522, 0, 'ad')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 26367)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1946))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26368:  # 1178: EXTEND
            nxt = 26369
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 26369:  # 1179: MP GRAD
            nxt = 26370
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(937)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26370:  # 1180: INDEX JJ
            nxt = 26371
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(1017))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 26371:  # 1181: AD VREFER
            nxt = 26372
            try:
                t_r = m.reword(26521, 0, 'ad')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 26371)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1945))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26372:  # 1182: INDEX MM
            nxt = 26373
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(936))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 26373:  # 1183: TS FX
            nxt = 26374
            try:
                t_r = m.reword(23466, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 26373)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(938), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26375
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26374:  # 1184: CCS MM
            nxt = 26375
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(936)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 26378
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 26377
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 26376
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26375:  # 1185: TCF BACK2
            nxt = 26376
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1785))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26376:  # 1186: XCH FX +1
            nxt = 26377
            try:
                m.charge(2)
                t_k = m.read16(m.addr(939))
                t_r = m.read16(0)
                m.write16(m.addr(939), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26377:  # 1187: AD D
            nxt = 26378
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(927))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26378:  # 1188: EXTEND
            nxt = 26379
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 26379:  # 1189: MP FX + 5
            nxt = 26380
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(943)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26380:  # 1190: DXCH MPAC
            nxt = 26381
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
        if pc == 26381:  # 1192: EXTEND
            nxt = 26382
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 26382:  # 1193: DCS RDOT
            nxt = 26383
            try:
                m.charge(3)
                t_h = ones.neg16(m.read16(m.addr(959)))
                t_l = ones.neg16(m.read16(nat.add(m.addr(959), 1)))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26383:  # 1194: DDOUBL
            nxt = 26384
            try:
                m.charge(3)
                t_l = ones.add16(m.read16(1), m.read16(1))
                t_c = ones.overflow(t_l)
                t_s = ones.add16(m.read16(0), m.read16(0))
                if t_c:
                    t_s = ones.add16(t_s, ones.plus_one16(t_c))
                m.write16(0, t_s)
                m.write16(1, ones.ext16(ones.corr15(t_l)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26384:  # 1195: DDOUBL
            nxt = 26385
            try:
                m.charge(3)
                t_l = ones.add16(m.read16(1), m.read16(1))
                t_c = ones.overflow(t_l)
                t_s = ones.add16(m.read16(0), m.read16(0))
                if t_c:
                    t_s = ones.add16(t_s, ones.plus_one16(t_c))
                m.write16(0, t_s)
                m.write16(1, ones.ext16(ones.corr15(t_l)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26385:  # 1196: DDOUBL
            nxt = 26386
            try:
                m.charge(3)
                t_l = ones.add16(m.read16(1), m.read16(1))
                t_c = ones.overflow(t_l)
                t_s = ones.add16(m.read16(0), m.read16(0))
                if t_c:
                    t_s = ones.add16(t_s, ones.plus_one16(t_c))
                m.write16(0, t_s)
                m.write16(1, ones.ext16(ones.corr15(t_l)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26386:  # 1197: AD FX + 3
            nxt = 26387
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(941))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26387:  # 1198: EXTEND
            nxt = 26388
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 26388:  # 1199: MP FX + 4
            nxt = 26389
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(942)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26389:  # 1200: AD FX +2
            nxt = 26390
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(940))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26390:  # 1201: DAS MPAC
            nxt = 26391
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
        if pc == 26391:  # 1202: CA MPAC
            nxt = 26392
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(108)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26392:  # 1203: TS PREDANG
            nxt = 26393
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1016), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26394
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26393:  # 1205: TC INTPRET
            nxt = 26394
            try:
                m.charge(1)
                m.write16(2, 1818)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26394:  # 1207: SR3 DSU
            nxt = 26395
            try:
                m.write16(116, agcmem.cpu_of(26394))
                m.write_raw(2097151, 1074970)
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
        if pc == 26396:  # 1209: BON BOFF
            nxt = 26397
            try:
                m.write16(116, agcmem.cpu_of(26398))
                m.write_raw(2097151, 1074972)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 512), 512)
                if t_on:
                    t_j = 26419
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1074972
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26401:  # 1214: DLOAD SET
            nxt = 26402
            try:
                m.write16(116, agcmem.cpu_of(26402))
                m.write_raw(2097151, 1074977)
                t_p = 26612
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
        if pc == 26404:  # 1217: STCALL  DNRNGERR
            nxt = 26405
            try:
                m.write16(116, agcmem.cpu_of(26404))
                m.write_raw(2097151, 1074980)
                t_p = 1997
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
        if pc == 1074970:  # 1207: (DSU)
            nxt = 1074971
            try:
                m.write16(116, agcmem.cpu_of(26395))
                m.write_raw(2097151, 0)
                t_p = 1985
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
        if pc == 1074972:  # 1209: (BOFF)
            nxt = 1074973
            try:
                m.write16(116, agcmem.cpu_of(26400))
                m.write_raw(2097151, 0)
                t_w = m.read16(67)
                t_on = ones.eq(ones.and16(t_w, 128), 128)
                if ones.eq(t_on, 0):
                    t_j = 26406
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 26401
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074977:  # 1214: (SET)
            nxt = 1074978
            try:
                m.write16(116, agcmem.cpu_of(26403))
                m.write_raw(2097151, 0)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 512), 512)
                m.write16(66, ones.or16(t_w, 512))
                nxt = 26404
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1074980:  # 1217: (CALL)
            nxt = 1074981
            try:
                m.write16(116, agcmem.cpu_of(26405))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(26406)))
                t_j = 26419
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

def HAVDNRNG(m, pc):
    """Colossus237.REENTRY_CONTROL.HAVDNRNG"""
    while True:
        if pc == 26406:  # 1220: STORE  DNRNGERR
            nxt = 26407
            try:
                m.write16(116, agcmem.cpu_of(26406))
                m.write_raw(2097151, 0)
                t_p = 1997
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
        if pc == 26407:  # 1222: DCOMP
            nxt = 26408
            try:
                m.write16(116, agcmem.cpu_of(26407))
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
        if pc == 26408:  # 1223: BOVB DDV
            nxt = 26409
            try:
                m.write16(116, agcmem.cpu_of(26409))
                m.write_raw(2097151, 1074984)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 1074984
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(26409))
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
        if pc == 26411:  # 1226: SL BOV
            nxt = 26412
            try:
                m.write16(116, agcmem.cpu_of(26412))
                m.write_raw(2097151, 1074987)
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
        if pc == 26414:  # 1229: DAD BOV
            nxt = 26415
            try:
                m.write16(116, agcmem.cpu_of(26415))
                m.write_raw(2097151, 1074990)
                t_p = 1941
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
        if pc == 26417:  # 1232: STCALL  L/D
            nxt = 26418
            try:
                m.write16(116, agcmem.cpu_of(26417))
                m.write_raw(2097151, 1074993)
                t_p = 1947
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
        if pc == 1074984:  # 1223: (DDV)
            nxt = 1074985
            try:
                m.write16(116, agcmem.cpu_of(26410))
                m.write_raw(2097151, 0)
                t_p = 1962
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
        if pc == 1074987:  # 1226: (BOV)
            nxt = 1074988
            try:
                m.write16(116, agcmem.cpu_of(26413))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 26414
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    t_j = 26421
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
        if pc == 1074990:  # 1229: (BOV)
            nxt = 1074991
            try:
                m.write16(116, agcmem.cpu_of(26416))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 26417
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    t_j = 26421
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
        if pc == 1074993:  # 1232: (CALL)
            nxt = 1074994
            try:
                m.write16(116, agcmem.cpu_of(26418))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(26419)))
                t_j = 26425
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

def GONEGLAD(m, pc):
    """Colossus237.REENTRY_CONTROL.GONEGLAD"""
    while True:
        if pc == 26419:  # 1237: DLOAD
            nxt = 26420
            try:
                m.write16(116, agcmem.cpu_of(26420))
                m.write_raw(2097151, 0)
                t_p = 26419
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

def GOMAXL_2f_D(m, pc):
    """Colossus237.REENTRY_CONTROL.GOMAXL/D"""
    while True:
        if pc == 26421:  # 1240: RTB DMP
            nxt = 26422
            try:
                m.write16(116, agcmem.cpu_of(26422))
                m.write_raw(2097151, 1074997)
                m.write16(116, agcmem.cpu_of(26422))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 23495
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26424:  # 1243: STORE  L/D
            nxt = 26425
            try:
                m.write16(116, agcmem.cpu_of(26424))
                m.write_raw(2097151, 0)
                t_p = 1947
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
        if pc == 1074997:  # 1240: (DMP)
            nxt = 1074998
            try:
                m.write16(116, agcmem.cpu_of(26423))
                m.write_raw(2097151, 0)
                t_p = 1939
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
        return pc

def GLIMITER(m, pc):
    """Colossus237.REENTRY_CONTROL.GLIMITER"""
    while True:
        if pc == 26425:  # 1245: DLOAD DSU
            nxt = 26426
            try:
                m.write16(116, agcmem.cpu_of(26426))
                m.write_raw(2097151, 1075001)
                t_p = 27247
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
        if pc == 26428:  # 1248: BPL DAD
            nxt = 26429
            try:
                m.write16(116, agcmem.cpu_of(26429))
                m.write_raw(2097151, 1075004)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 26449
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1075004
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26431:  # 1251: BMN DMP
            nxt = 26432
            try:
                m.write16(116, agcmem.cpu_of(26432))
                m.write_raw(2097151, 1075007)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26446
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1075007
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26434:  # 1254: PDDL DMP
            nxt = 26435
            try:
                m.write16(116, agcmem.cpu_of(26435))
                m.write_raw(2097151, 1075010)
                t_p = 1963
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
        if pc == 26437:  # 1257: DAD DMP
            nxt = 26438
            try:
                m.write16(116, agcmem.cpu_of(26438))
                m.write_raw(2097151, 1075013)
                t_p = 1939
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
        if pc == 26439:  # 1259: PDDL DDV
            nxt = 26440
            try:
                m.write16(116, agcmem.cpu_of(26440))
                m.write_raw(2097151, 1075015)
                t_p = 27315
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
        if pc == 26442:  # 1262: DAD SQRT
            nxt = 26443
            try:
                m.write16(116, agcmem.cpu_of(26442))
                m.write_raw(2097151, 1075018)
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
        if pc == 26443:  # 1263: DAD BPL
            nxt = 26444
            try:
                m.write16(116, agcmem.cpu_of(26444))
                m.write_raw(2097151, 1075019)
                t_p = 1983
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
        if pc == 1075001:  # 1245: (DSU)
            nxt = 1075002
            try:
                m.write16(116, agcmem.cpu_of(26427))
                m.write_raw(2097151, 0)
                t_p = 1951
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
        if pc == 1075004:  # 1248: (DAD)
            nxt = 1075005
            try:
                m.write16(116, agcmem.cpu_of(26430))
                m.write_raw(2097151, 0)
                t_p = 27247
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
        if pc == 1075007:  # 1251: (DMP)
            nxt = 1075008
            try:
                m.write16(116, agcmem.cpu_of(26433))
                m.write_raw(2097151, 0)
                t_p = 27313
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
        if pc == 1075010:  # 1254: (DMP)
            nxt = 1075011
            try:
                m.write16(116, agcmem.cpu_of(26436))
                m.write_raw(2097151, 0)
                t_p = 27351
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
        if pc == 1075013:  # 1257: (DMP)
            nxt = 1075014
            try:
                m.write16(116, agcmem.cpu_of(26438))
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
        if pc == 1075015:  # 1259: (DDV)
            nxt = 1075016
            try:
                m.write16(116, agcmem.cpu_of(26441))
                m.write_raw(2097151, 0)
                t_p = 1937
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
        if pc == 1075018:  # 1262: (SQRT)
            nxt = 1075019
            try:
                m.write16(116, agcmem.cpu_of(26442))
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
        if pc == 1075019:  # 1263: (BPL)
            nxt = 1075020
            try:
                m.write16(116, agcmem.cpu_of(26445))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 26449
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 26446
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def GOPOSLAD(m, pc):
    """Colossus237.REENTRY_CONTROL.GOPOSLAD"""
    while True:
        if pc == 26446:  # 1267: DLOAD
            nxt = 26447
            try:
                m.write16(116, agcmem.cpu_of(26447))
                m.write_raw(2097151, 0)
                t_p = 1939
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

def STOREL_2f_D(m, pc):
    """Colossus237.REENTRY_CONTROL.STOREL/D"""
    while True:
        if pc == 26448:  # 1269: STORE  L/D
            nxt = 26449
            try:
                m.write16(116, agcmem.cpu_of(26448))
                m.write_raw(2097151, 0)
                t_p = 1947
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

def LIMITL_2f_D(m, pc):
    """Colossus237.REENTRY_CONTROL.LIMITL/D"""
    while True:
        if pc == 26449:  # 1272: DLOAD
            nxt = 26450
            try:
                m.write16(116, agcmem.cpu_of(26450))
                m.write_raw(2097151, 0)
                t_p = 1947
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
        if pc == 26451:  # 1274: STODL  L/D1
            nxt = 26452
            try:
                m.write16(116, agcmem.cpu_of(26451))
                m.write_raw(2097151, 1075027)
                t_p = 1949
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
        if pc == 26453:  # 1277: BON
            nxt = 26454
            try:
                m.write16(116, agcmem.cpu_of(26455))
                m.write_raw(2097151, 0)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 512), 512)
                if t_on:
                    t_j = 26481
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 26456
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26456:  # 1280: DMP DAD
            nxt = 26457
            try:
                m.write16(116, agcmem.cpu_of(26457))
                m.write_raw(2097151, 1075032)
                t_p = 1945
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
        if pc == 1075027:  # 1274: (DLOAD)
            nxt = 1075028
            try:
                m.write16(116, agcmem.cpu_of(26452))
                m.write_raw(2097151, 0)
                t_p = 1937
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
        if pc == 1075032:  # 1280: (DAD)
            nxt = 1075033
            try:
                m.write16(116, agcmem.cpu_of(26458))
                m.write_raw(2097151, 0)
                t_p = 27297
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

def L350(m, pc):
    """Colossus237.REENTRY_CONTROL.L350"""
    while True:
        if pc == 26459:  # 1283: PDDL ABS
            nxt = 26460
            try:
                m.write16(116, agcmem.cpu_of(26460))
                m.write_raw(2097151, 1075035)
                t_p = 1947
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
        if pc == 26461:  # 1285: DSU BMN
            nxt = 26462
            try:
                m.write16(116, agcmem.cpu_of(26462))
                m.write_raw(2097151, 1075037)
                t_p = 1943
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
        if pc == 26464:  # 1288: DLOAD SIGN
            nxt = 26465
            try:
                m.write16(116, agcmem.cpu_of(26465))
                m.write_raw(2097151, 1075040)
                t_p = 1981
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
        if pc == 26467:  # 1291: BMN DLOAD
            nxt = 26468
            try:
                m.write16(116, agcmem.cpu_of(26468))
                m.write_raw(2097151, 1075043)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26516
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1075043
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26469:  # 1293: SR1 PUSH
            nxt = 26470
            try:
                m.write16(116, agcmem.cpu_of(26469))
                m.write_raw(2097151, 1075045)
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
        if pc == 1075035:  # 1283: (ABS)
            nxt = 1075036
            try:
                m.write16(116, agcmem.cpu_of(26460))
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
        if pc == 1075037:  # 1285: (BMN)
            nxt = 1075038
            try:
                m.write16(116, agcmem.cpu_of(26463))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26470
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 26464
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1075040:  # 1288: (SIGN)
            nxt = 1075041
            try:
                m.write16(116, agcmem.cpu_of(26466))
                m.write_raw(2097151, 0)
                t_p = 1955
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
        if pc == 1075043:  # 1291: (DLOAD)
            nxt = 1075044
            try:
                m.write16(116, agcmem.cpu_of(26468))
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
        if pc == 1075045:  # 1293: (PUSH)
            nxt = 1075046
            try:
                m.write16(116, agcmem.cpu_of(26469))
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

def L353(m, pc):
    """Colossus237.REENTRY_CONTROL.L353"""
    while True:
        if pc == 26470:  # 1294: DLOAD SIGN
            nxt = 26471
            try:
                m.write16(116, agcmem.cpu_of(26471))
                m.write_raw(2097151, 1075046)
                t_p = 1981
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
        if pc == 26473:  # 1297: DSU
            nxt = 26474
            try:
                m.write16(116, agcmem.cpu_of(26473))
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
        if pc == 26474:  # 1298: BMN DLOAD
            nxt = 26475
            try:
                m.write16(116, agcmem.cpu_of(26475))
                m.write_raw(2097151, 1075050)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 26481
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1075050
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26477:  # 1301: BONCLR DCOMP
            nxt = 26478
            try:
                m.write16(116, agcmem.cpu_of(26479))
                m.write_raw(2097151, 1075053)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 64), 64)
                m.write16(66, ones.and16(t_w, 65471))
                if t_on:
                    t_j = 26481
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1075053
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26480:  # 1304: STORE  K2ROLL
            nxt = 26481
            try:
                m.write16(116, agcmem.cpu_of(26480))
                m.write_raw(2097151, 0)
                t_p = 1955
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
        if pc == 1075046:  # 1294: (SIGN)
            nxt = 1075047
            try:
                m.write16(116, agcmem.cpu_of(26472))
                m.write_raw(2097151, 0)
                t_p = 1955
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
        if pc == 1075050:  # 1298: (DLOAD)
            nxt = 1075051
            try:
                m.write16(116, agcmem.cpu_of(26476))
                m.write_raw(2097151, 0)
                t_p = 1955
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
        if pc == 1075053:  # 1301: (DCOMP)
            nxt = 1075054
            try:
                m.write16(116, agcmem.cpu_of(26479))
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
        return pc

def L355(m, pc):
    """Colossus237.REENTRY_CONTROL.L355"""
    while True:
        if pc == 26481:  # 1306: DLOAD DDV
            nxt = 26482
            try:
                m.write16(116, agcmem.cpu_of(26482))
                m.write_raw(2097151, 1075057)
                t_p = 1949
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
        if pc == 26484:  # 1309: SR1 ACOS
            nxt = 26485
            try:
                m.write16(116, agcmem.cpu_of(26484))
                m.write_raw(2097151, 1075060)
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
        if pc == 26485:  # 1310: SIGN
            nxt = 26486
            try:
                m.write16(116, agcmem.cpu_of(26486))
                m.write_raw(2097151, 0)
                t_p = 1955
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
        if pc == 26487:  # 1312: STORE  ROLLC
            nxt = 26488
            try:
                m.write16(116, agcmem.cpu_of(26487))
                m.write_raw(2097151, 0)
                t_p = 1741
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
        if pc == 1075057:  # 1306: (DDV)
            nxt = 1075058
            try:
                m.write16(116, agcmem.cpu_of(26483))
                m.write_raw(2097151, 0)
                t_p = 1939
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
        if pc == 1075060:  # 1309: (ACOS)
            nxt = 1075061
            try:
                m.write16(116, agcmem.cpu_of(26484))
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

def ENDEXIT(m, pc):
    """Colossus237.REENTRY_CONTROL.ENDEXIT"""
    while True:
        if pc == 26488:  # 1314: EXIT
            nxt = 26489
            try:
                m.write16(116, agcmem.cpu_of(26488))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 26489
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def OVERNOUT(m, pc):
    """Colossus237.REENTRY_CONTROL.OVERNOUT"""
    while True:
        if pc == 26489:  # 1316: CA BIT13
            nxt = 26490
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2494)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26490:  # 1317: MASK CM/FLAGS
            nxt = 26491
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(66))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26491:  # 1318: EXTEND
            nxt = 26492
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 26492:  # 1319: BZF NODISKY
            nxt = 26493
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1920))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26493:  # 1321: CA ENTRYVN
            nxt = 26494
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(691)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26494:  # 1323: TC BANKCALL
            nxt = 26495
            try:
                m.charge(1)
                m.write16(2, 1919)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NODISKY(m, pc):
    """Colossus237.REENTRY_CONTROL.NODISKY"""
    while True:
        if pc == 26496:  # 1326: INHINT
            nxt = 26497
            try:
                m.charge(1)
                m.effect('interrupts', 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26497:  # 1327: CCS NEWJOB
            nxt = 26498
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(55)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 26501
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 26500
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 26499
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26498:  # 1328: TC CHANG1
            nxt = 26499
            try:
                m.charge(1)
                m.write16(2, 1923)
                nxt = m.jump(m.addr(2607))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SERVNOUT(m, pc):
    """Colossus237.REENTRY_CONTROL.SERVNOUT"""
    while True:
        if pc == 26499:  # 1329: TC POSTJUMP
            nxt = 26500
            try:
                m.charge(1)
                m.write16(2, 1924)
                nxt = m.jump(m.addr(2428))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def STEEROFF(m, pc):
    """Colossus237.REENTRY_CONTROL.STEEROFF"""
    while True:
        if pc == 26501:  # 1335: EXIT
            nxt = 26502
            try:
                m.write16(116, agcmem.cpu_of(26501))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 26502
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26502:  # 1336: CA EBENTRY
            nxt = 26503
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2539)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26503:  # 1337: TS EBANK
            nxt = 26504
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(3), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26505
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26504:  # 1339: CA PRIO16
            nxt = 26505
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2547)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26505:  # 1340: TC NOVAC
            nxt = 26506
            try:
                m.charge(1)
                m.write16(2, 1930)
                nxt = m.jump(m.addr(2583))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26508:  # 1346: TC 2PHSCHNG
            nxt = 26509
            try:
                m.charge(1)
                m.write16(2, 1933)
                nxt = m.jump(m.addr(2737))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26511:  # 1350: CA P67.2CAD
            nxt = 26512
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1939)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26512:  # 1351: TS GOTOADDR
            nxt = 26513
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(933), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26514
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26513:  # 1353: TC INTPRET
            nxt = 26514
            try:
                m.charge(1)
                m.write16(2, 1938)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26514:  # 1354: GOTO
            nxt = 26515
            try:
                m.write16(116, agcmem.cpu_of(26515))
                m.write_raw(2097151, 0)
                t_j = 26968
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

def L357(m, pc):
    """Colossus237.REENTRY_CONTROL.L357"""
    while True:
        if pc == 26516:  # 1357: DLOAD SIGN
            nxt = 26517
            try:
                m.write16(116, agcmem.cpu_of(26517))
                m.write_raw(2097151, 1075092)
                t_p = 1943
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
        if pc == 26519:  # 1360: STCALL  L/D1
            nxt = 26520
            try:
                m.write16(116, agcmem.cpu_of(26519))
                m.write_raw(2097151, 1075095)
                t_p = 1949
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
        if pc == 1075092:  # 1357: (SIGN)
            nxt = 1075093
            try:
                m.write16(116, agcmem.cpu_of(26518))
                m.write_raw(2097151, 0)
                t_p = 1947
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
        if pc == 1075095:  # 1360: (CALL)
            nxt = 1075096
            try:
                m.write16(116, agcmem.cpu_of(26520))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(26521)))
                t_j = 26481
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

def GETETA(m, pc):
    """Colossus237.REENTRY_CONTROL.GETETA"""
    while True:
        if pc == 27195:  # 326: DLOAD DDV
            nxt = 27196
            try:
                m.write16(116, agcmem.cpu_of(27196))
                m.write_raw(2097151, 1075771)
                t_p = 1983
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
        if pc == 27198:  # 330: PDDL DMP
            nxt = 27199
            try:
                m.write16(116, agcmem.cpu_of(27199))
                m.write_raw(2097151, 1075774)
                t_p = 1951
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
        if pc == 27201:  # 333: DDV DAD
            nxt = 27202
            try:
                m.write16(116, agcmem.cpu_of(27202))
                m.write_raw(2097151, 1075777)
                t_p = 1979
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
        if pc == 27203:  # 336: DMP DAD
            nxt = 27204
            try:
                m.write16(116, agcmem.cpu_of(27204))
                m.write_raw(2097151, 1075779)
                t_p = 1951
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
        if pc == 27206:  # 339: STORE  D
            nxt = 27207
            try:
                m.write16(116, agcmem.cpu_of(27206))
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
        if pc == 27207:  # 341: BON DLOAD
            nxt = 27208
            try:
                m.write16(116, agcmem.cpu_of(27209))
                m.write_raw(2097151, 1075783)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 128), 128)
                if t_on:
                    t_j = 27214
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1075783
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27211:  # 345: DMP GOTO
            nxt = 27212
            try:
                m.write16(116, agcmem.cpu_of(27212))
                m.write_raw(2097151, 1075787)
                t_p = 27291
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
        if pc == 1075771:  # 326: (DDV)
            nxt = 1075772
            try:
                m.write16(116, agcmem.cpu_of(27197))
                m.write_raw(2097151, 0)
                t_p = 27339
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
        if pc == 1075774:  # 330: (DMP)
            nxt = 1075775
            try:
                m.write16(116, agcmem.cpu_of(27200))
                m.write_raw(2097151, 0)
                t_p = 27341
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
        if pc == 1075777:  # 333: (DAD)
            nxt = 1075778
            try:
                m.write16(116, agcmem.cpu_of(27202))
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
        if pc == 1075779:  # 336: (DAD)
            nxt = 1075780
            try:
                m.write16(116, agcmem.cpu_of(27205))
                m.write_raw(2097151, 0)
                t_p = 1951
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
        if pc == 1075783:  # 341: (DLOAD)
            nxt = 1075784
            try:
                m.write16(116, agcmem.cpu_of(27210))
                m.write_raw(2097151, 0)
                t_p = 1985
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
        if pc == 1075787:  # 345: (GOTO)
            nxt = 1075788
            try:
                m.write16(116, agcmem.cpu_of(27213))
                m.write_raw(2097151, 0)
                t_j = 25723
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

def SUBETA(m, pc):
    """Colossus237.REENTRY_CONTROL.SUBETA"""
    while True:
        if pc == 27214:  # 349: DLOAD DSU
            nxt = 27215
            try:
                m.write16(116, agcmem.cpu_of(27215))
                m.write_raw(2097151, 1075790)
                t_p = 1979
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
        if pc == 27217:  # 352: BPL SET
            nxt = 27218
            try:
                m.write16(116, agcmem.cpu_of(27218))
                m.write_raw(2097151, 1075793)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 27220
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1075793
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1075790:  # 349: (DSU)
            nxt = 1075791
            try:
                m.write16(116, agcmem.cpu_of(27216))
                m.write_raw(2097151, 0)
                t_p = 27345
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
        if pc == 1075793:  # 352: (SET)
            nxt = 1075794
            try:
                m.write16(116, agcmem.cpu_of(27219))
                m.write_raw(2097151, 0)
                t_w = m.read16(66)
                t_on = ones.eq(ones.and16(t_w, 256), 256)
                m.write16(66, ones.or16(t_w, 256))
                nxt = 27220
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SUBETA2(m, pc):
    """Colossus237.REENTRY_CONTROL.SUBETA2"""
    while True:
        if pc == 27220:  # 356: DLOAD DMP
            nxt = 27221
            try:
                m.write16(116, agcmem.cpu_of(27221))
                m.write_raw(2097151, 1075796)
                t_p = 1985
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
        if pc == 27223:  # 360: DDV GOTO
            nxt = 27224
            try:
                m.write16(116, agcmem.cpu_of(27224))
                m.write_raw(2097151, 1075799)
                t_p = 1979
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
        if pc == 1075796:  # 356: (DMP)
            nxt = 1075797
            try:
                m.write16(116, agcmem.cpu_of(27222))
                m.write_raw(2097151, 0)
                t_p = 27293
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
        if pc == 1075799:  # 360: (GOTO)
            nxt = 1075800
            try:
                m.write16(116, agcmem.cpu_of(27225))
                m.write_raw(2097151, 0)
                t_j = 25723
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

def SETMIND(m, pc):
    """Colossus237.REENTRY_CONTROL.SETMIND"""
    while True:
        if pc == 27226:  # 364: DLOAD GOTO
            nxt = 27227
            try:
                m.write16(116, agcmem.cpu_of(27227))
                m.write_raw(2097151, 1075802)
                t_p = 27861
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
        if pc == 1075802:  # 364: (GOTO)
            nxt = 1075803
            try:
                m.write16(116, agcmem.cpu_of(27228))
                m.write_raw(2097151, 0)
                t_j = 25714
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

def TINYTHET(m, pc):
    """Colossus237.REENTRY_CONTROL.TINYTHET"""
    while True:
        if pc == 27229:  # 369: DSU ABS
            nxt = 27230
            try:
                m.write16(116, agcmem.cpu_of(27230))
                m.write_raw(2097151, 1075805)
                t_p = 27862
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
        if pc == 27231:  # 371: SL SQRT
            nxt = 27232
            try:
                m.write16(116, agcmem.cpu_of(27232))
                m.write_raw(2097151, 1075807)
                m.write16(78, ones.ext16(1165))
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
        if pc == 27233:  # 373: DMP GOTO
            nxt = 27234
            try:
                m.write16(116, agcmem.cpu_of(27234))
                m.write_raw(2097151, 1075809)
                t_p = 27301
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
        if pc == 1075805:  # 369: (ABS)
            nxt = 1075806
            try:
                m.write16(116, agcmem.cpu_of(27230))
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
        if pc == 1075807:  # 371: (SQRT)
            nxt = 1075808
            try:
                m.write16(116, agcmem.cpu_of(27232))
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
        if pc == 1075809:  # 373: (GOTO)
            nxt = 1075810
            try:
                m.write16(116, agcmem.cpu_of(27235))
                m.write_raw(2097151, 0)
                t_j = 25750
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
