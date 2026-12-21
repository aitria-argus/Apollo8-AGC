"""M/D1（IR から書き出した。言語だけを変えた写し）。"""

from agcir_runtime import agcmem, nat, ones
from agcir_runtime.machine import Hole
from . import _generic


class _Out(Exception):
    pass


def ROOTOPOO(m, pc):
    """Colossus237.FRESH_START_AND_RESTART.ROOTOPOO"""
    while True:
        if pc == 8216:  # 795: INHINT
            nxt = 8217
            try:
                m.charge(1)
                m.effect('interrupts', 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8217:  # 796: CAF EBANK6
            nxt = 8218
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2538)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8218:  # 798: TS EBANK
            nxt = 8219
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(3), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 8220
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8219:  # 800: CAE CSMMASS
            nxt = 8220
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(828)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8220:  # 801: TS MASSTMP
            nxt = 8221
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(946), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 8222
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8221:  # 802: TC IBNKCALL
            nxt = 8222
            try:
                m.charge(1)
                m.write16(2, 1054)
                nxt = m.jump(m.addr(2459))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8223:  # 804: TC IBNKCALL
            nxt = 8224
            try:
                m.charge(1)
                m.write16(2, 1056)
                nxt = m.jump(m.addr(2459))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8225:  # 806: CAF 3.1SEC
            nxt = 8226
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1282)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8226:  # 807: TC IBNKCALL
            nxt = 8227
            try:
                m.charge(1)
                m.write16(2, 1059)
                nxt = m.jump(m.addr(2459))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8228:  # 810: TC IBNKCALL
            nxt = 8229
            try:
                m.charge(1)
                m.write16(2, 1061)
                nxt = m.jump(m.addr(2459))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8230:  # 812: CAF ZERO
            nxt = 8231
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8231:  # 813: TS MMNUMBER
            nxt = 8232
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(509), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 8233
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8232:  # 814: RELINT
            nxt = 8233
            try:
                m.charge(1)
                m.effect('interrupts', 1)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8233:  # 815: CAF FIVE
            nxt = 8234
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2509)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8234:  # 816: TC BANKCALL
            nxt = 8235
            try:
                m.charge(1)
                m.write16(2, 1067)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8236:  # 818: CAF ZERO
            nxt = 8237
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8237:  # 819: EXTEND
            nxt = 8238
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 8238:  # 820: WRITE 5
            nxt = 8239
            try:
                m.charge(2)
                m.write16(5, 1071)
                m.chan_write(m.addr(5), m.read16(0))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 8239:  # 821: EXTEND
            nxt = 8240
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 8240:  # 822: WRITE 6
            nxt = 8241
            try:
                m.charge(2)
                m.chan_write(m.addr(6), m.read16(0))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def RATEAVG(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.RATEAVG"""
    while True:
        if pc == 17768:  # 142: COM
            nxt = 17769
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17769:  # 143: AD JETEM
            nxt = 17770
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(976))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17770:  # 144: EXTEND
            nxt = 17771
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17771:  # 145: MP HALF
            nxt = 17772
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2493)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17772:  # 146: AD JETEM
            nxt = 17773
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(976))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17773:  # 147: TC Q
            nxt = 17774
            try:
                m.charge(1)
                t_e = m.addr(2)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1390)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def BODYRATE(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.BODYRATE"""
    while True:
        if pc == 17774:  # 300: CA AMG
            nxt = 17775
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(947)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17775:  # 301: TC SPCOS
            nxt = 17776
            try:
                m.charge(1)
                m.write16(2, 1392)
                nxt = m.jump(m.addr(2551))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17776:  # 302: TS COSM
            nxt = 17777
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(841), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17778
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17777:  # 304: CA AOG
            nxt = 17778
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(945)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17778:  # 305: TC SPSIN
            nxt = 17779
            try:
                m.charge(1)
                m.write16(2, 1395)
                nxt = m.jump(m.addr(2552))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17779:  # 306: TS SINO
            nxt = 17780
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(842), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17781
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17780:  # 308: EXTEND
            nxt = 17781
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17781:  # 309: MP COSM
            nxt = 17782
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(841)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17782:  # 310: TS SINOCOSM
            nxt = 17783
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(844), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17784
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17783:  # 312: CA AOG
            nxt = 17784
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(945)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17784:  # 313: TC SPCOS
            nxt = 17785
            try:
                m.charge(1)
                m.write16(2, 1401)
                nxt = m.jump(m.addr(2551))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17785:  # 314: TS COSO
            nxt = 17786
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(843), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17787
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17786:  # 316: EXTEND
            nxt = 17787
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17787:  # 317: MP COSM
            nxt = 17788
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(841)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17788:  # 318: TS COSOCOSM
            nxt = 17789
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(845), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17790
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17789:  # 322: CS -DELAMG
            nxt = 17790
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(959))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17790:  # 323: EXTEND
            nxt = 17791
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17791:  # 324: MP SINO
            nxt = 17792
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(842)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17792:  # 325: DXCH JETEM
            nxt = 17793
            try:
                m.charge(3)
                t_h = m.read16(m.addr(976))
                t_l = m.read16(nat.add(m.addr(976), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(976), t_a)
                m.write16(nat.add(m.addr(976), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17793:  # 326: CS -DELAIG
            nxt = 17794
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(958))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17794:  # 327: EXTEND
            nxt = 17795
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17795:  # 328: MP COSOCOSM
            nxt = 17796
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(845)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17796:  # 329: DAS JETEM
            nxt = 17797
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(976), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(976)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(976), 1), t_lo)
                m.write16(m.addr(976), t_hi)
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
        if pc == 17797:  # 330: CA JETEM
            nxt = 17798
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(976)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17798:  # 331: XCH OLDELQ
            nxt = 17799
            try:
                m.charge(2)
                t_k = m.read16(m.addr(967))
                t_r = m.read16(0)
                m.write16(m.addr(967), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17799:  # 332: TC RATEAVG
            nxt = 17800
            try:
                m.charge(1)
                m.write16(2, 1416)
                nxt = m.jump(m.addr(1384))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17800:  # 333: TS QREL
            nxt = 17801
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(962), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17802
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17801:  # 338: CS -DELAMG
            nxt = 17802
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(959))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17802:  # 339: EXTEND
            nxt = 17803
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17803:  # 340: MP COSO
            nxt = 17804
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(843)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17804:  # 341: DXCH JETEM
            nxt = 17805
            try:
                m.charge(3)
                t_h = m.read16(m.addr(976))
                t_l = m.read16(nat.add(m.addr(976), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(976), t_a)
                m.write16(nat.add(m.addr(976), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17805:  # 342: CA -DELAIG
            nxt = 17806
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(958)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17806:  # 343: EXTEND
            nxt = 17807
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17807:  # 344: MP SINOCOSM
            nxt = 17808
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(844)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17808:  # 345: DAS JETEM
            nxt = 17809
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(976), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(976)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(976), 1), t_lo)
                m.write16(m.addr(976), t_hi)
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
        if pc == 17809:  # 346: CA JETEM
            nxt = 17810
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(976)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17810:  # 347: XCH OLDELR
            nxt = 17811
            try:
                m.charge(2)
                t_k = m.read16(m.addr(968))
                t_r = m.read16(0)
                m.write16(m.addr(968), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17811:  # 348: TC RATEAVG
            nxt = 17812
            try:
                m.charge(1)
                m.write16(2, 1428)
                nxt = m.jump(m.addr(1384))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17812:  # 349: TS RREL
            nxt = 17813
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(963), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17814
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17813:  # 353: CA AMG
            nxt = 17814
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(947)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17814:  # 354: TC SPSIN
            nxt = 17815
            try:
                m.charge(1)
                m.write16(2, 1431)
                nxt = m.jump(m.addr(2552))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17815:  # 355: TS SINM
            nxt = 17816
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(840), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17817
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17816:  # 357: EXTEND
            nxt = 17817
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17817:  # 358: MP -DELAIG
            nxt = 17818
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(958)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17818:  # 359: TS JETEM
            nxt = 17819
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(976), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17820
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17819:  # 360: CA ZERO
            nxt = 17820
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17820:  # 361: DDOUBL
            nxt = 17821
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
        if pc == 17821:  # 362: AD -DELAOG
            nxt = 17822
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(957))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17822:  # 363: AD JETEM
            nxt = 17823
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(976))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17823:  # 364: CS A
            nxt = 17824
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(0))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17824:  # 365: TS JETEM
            nxt = 17825
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(976), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17826
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17825:  # 366: XCH OLDELP
            nxt = 17826
            try:
                m.charge(2)
                t_k = m.read16(m.addr(966))
                t_r = m.read16(0)
                m.write16(m.addr(966), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17826:  # 367: TC RATEAVG
            nxt = 17827
            try:
                m.charge(1)
                m.write16(2, 1443)
                nxt = m.jump(m.addr(1384))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17827:  # 368: TS PREL
            nxt = 17828
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(961), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17829
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17828:  # 372: CCS GAMDOT
            nxt = 17829
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(979)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 17832
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 17831
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 17830
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17829:  # 373: TC +2
            nxt = 17830
            try:
                m.charge(1)
                m.write16(2, 1446)
                nxt = m.jump(m.addr(1447))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17830:  # 374: TC NOGAMDUT
            nxt = 17831
            try:
                m.charge(1)
                m.write16(2, 1447)
                nxt = m.jump(m.addr(1465))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17831:  # 375: CS ROLL/180
            nxt = 17832
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(948))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17832:  # 376: TC SPSIN
            nxt = 17833
            try:
                m.charge(1)
                m.write16(2, 1449)
                nxt = m.jump(m.addr(2552))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17833:  # 377: EXTEND
            nxt = 17834
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17834:  # 378: MP GAMDOT
            nxt = 17835
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(979)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17835:  # 379: TS JETEM +1
            nxt = 17836
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(977), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17837
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17836:  # 380: EXTEND
            nxt = 17837
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17837:  # 381: MP SALFA
            nxt = 17838
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(839)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17838:  # 382: ADS PREL
            nxt = 17839
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(961)))
                m.write16(0, t_s)
                m.write16(m.addr(961), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17839:  # 384: CA ROLL/180
            nxt = 17840
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(948)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17840:  # 385: TC SPCOS
            nxt = 17841
            try:
                m.charge(1)
                m.write16(2, 1457)
                nxt = m.jump(m.addr(2551))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17841:  # 387: COM
            nxt = 17842
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17842:  # 388: EXTEND
            nxt = 17843
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17843:  # 389: MP GAMDOT
            nxt = 17844
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(979)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17844:  # 390: ADS QREL
            nxt = 17845
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(962)))
                m.write16(0, t_s)
                m.write16(m.addr(962), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17845:  # 392: CS JETEM +1
            nxt = 17846
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(977))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17846:  # 393: EXTEND
            nxt = 17847
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17847:  # 394: MP CALFA
            nxt = 17848
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(838)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17848:  # 395: ADS RREL
            nxt = 17849
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(963)))
                m.write16(0, t_s)
                m.write16(m.addr(963), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ATTRATES_40_aog(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.ATTRATES@aog"""
    while True:
        if pc == 17866:  # 427: TS CM/SAVE
            nxt = 17867
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(915), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17868
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17870:  # 433: TS ALFA/180
            nxt = 17871
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(949), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17872
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17872:  # 435: TS CALFA
            nxt = 17873
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(838), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17874
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17873:  # 436: TS PHIDOT
            nxt = 17874
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(965), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17875
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17876:  # 440: XCH PHIDOT
            nxt = 17877
            try:
                m.charge(2)
                t_k = m.read16(m.addr(965))
                t_r = m.read16(0)
                m.write16(m.addr(965), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17879:  # 443: TS BETADOT
            nxt = 17880
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(964), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17881
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17882:  # 447: TS SALFA
            nxt = 17883
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(839), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17884
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17885:  # 451: ADS PHIDOT
            nxt = 17886
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(965)))
                m.write16(0, t_s)
                m.write16(m.addr(965), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17889:  # 456: ADS BETADOT
            nxt = 17890
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(964)))
                m.write16(0, t_s)
                m.write16(m.addr(964), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17890:  # 457: ADS BETA/180
            nxt = 17891
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(950)))
                m.write16(0, t_s)
                m.write16(m.addr(950), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17896:  # 464: TS ALFA/180
            nxt = 17897
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(949), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17898
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17901:  # 471: TS QAXERR
            nxt = 17902
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(890), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17903
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17905:  # 476: TS ROLLTM
            nxt = 17906
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(972), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17907
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17906:  # 477: TS ROLL/180
            nxt = 17907
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(948), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17908
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17912:  # 486: TS CMDAPMOD
            nxt = 17913
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(960), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17914
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17921:  # 498: TS JETEM
            nxt = 17922
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(976), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17923
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def EXDAPIN(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.EXDAPIN"""
    while True:
        if pc == 17924:  # 504: INDEX A
            nxt = 17925
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17925:  # 505: CAF P/RJCODE
            nxt = 17926
            try:
                t_r = m.reword(13968, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 17925)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1680)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17926:  # 506: ADS JETEM
            nxt = 17927
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(976)))
                m.write16(0, t_s)
                m.write16(m.addr(976), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17927:  # 508: EXTEND
            nxt = 17928
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17928:  # 509: WRITE PYJETS
            nxt = 17929
            try:
                m.charge(2)
                m.write16(5, 1545)
                m.chan_write(m.addr(5), m.read16(0))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17929:  # 511: CCS JETAG
            nxt = 17930
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(969)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 17933
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 17932
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 17931
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17930:  # 512: TC CM/RCS
            nxt = 17931
            try:
                m.charge(1)
                m.write16(2, 1547)
                nxt = m.jump(m.addr(1689))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17931:  # 513: TC CM/FDAI
            nxt = 17932
            try:
                m.charge(1)
                m.write16(2, 1548)
                nxt = m.jump(m.addr(1983))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17932:  # 514: TC CM/FDAI
            nxt = 17933
            try:
                m.charge(1)
                m.write16(2, 1549)
                nxt = m.jump(m.addr(1983))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def BIASEDZ(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.BIASEDZ"""
    while True:
        if pc == 17938:  # 526: TS JETEM2
            nxt = 17939
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(916), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17940
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17939:  # 527: CCS A
            nxt = 17940
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 17943
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 17942
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 17941
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17940:  # 528: CS CM/BIAS
            nxt = 17941
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(1673))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17941:  # 529: TCF +2
            nxt = 17942
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1559))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17942:  # 530: CA CM/BIAS
            nxt = 17943
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1673)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17943:  # 531: AD L
            nxt = 17944
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17944:  # 532: LXCH Q
            nxt = 17945
            try:
                m.charge(2)
                t_k = m.read16(m.addr(2))
                t_r = m.read16(1)
                m.write16(m.addr(2), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17945:  # 533: TC 3DDZ
            nxt = 17946
            try:
                m.charge(1)
                m.write16(2, 1562)
                nxt = m.jump(m.addr(1549))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17946:  # 534: DXCH L
            nxt = 17947
            try:
                m.charge(3)
                t_h = m.read16(m.addr(1))
                t_l = m.read16(nat.add(m.addr(1), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(1), t_a)
                m.write16(nat.add(m.addr(1), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def f_4D_2f_SDZ(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.4D/SDZ"""
    while True:
        if pc == 17947:  # 535: CCS JETEM2
            nxt = 17948
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(916)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 17951
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 17950
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 17949
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17948:  # 536: AD 4D/SLIM
            nxt = 17949
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1671))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17949:  # 537: TCF +2
            nxt = 17950
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1567))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17950:  # 538: AD 4D/SLIM
            nxt = 17951
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1671))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17951:  # 539: TS A
            nxt = 17952
            try:
                m.charge(2)
                t_e = m.addr(0)
                if nat.eq(t_e, 0):
                    if ones.overflow(m.read16(0)):
                        nxt = 17953
                        raise _Out
                else:
                    t_a = m.read16(0)
                    t_ov = ones.overflow(t_a)
                    m.write16(t_e, t_a)
                    if t_ov:
                        m.write16(0, ones.plus_one16(t_ov))
                        nxt = 17953
                        raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17952:  # 540: TCF +2
            nxt = 17953
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1570))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17953:  # 541: ZL
            nxt = 17954
            try:
                m.charge(2)
                m.write16(1, 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17954:  # 542: XCH JETEM2
            nxt = 17955
            try:
                m.charge(2)
                t_k = m.read16(m.addr(916))
                t_r = m.read16(0)
                m.write16(m.addr(916), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DZNOCOM(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.DZNOCOM"""
    while True:
        if pc == 17960:  # 549: TS JETEM +1
            nxt = 17961
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(977), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17962
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17961:  # 550: CA ZERO
            nxt = 17962
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17962:  # 551: TC Q
            nxt = 17963
            try:
                m.charge(1)
                t_e = m.addr(2)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1579)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def EXDAP(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.EXDAP"""
    while True:
        if pc == 17963:  # 581: TS CMDAPMOD
            nxt = 17964
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(960), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17965
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17964:  # 582: CS BETA/180
            nxt = 17965
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(950))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17965:  # 583: AD BETACOM
            nxt = 17966
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(900))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17966:  # 584: TS JETEM +1
            nxt = 17967
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(977), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17968
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17967:  # 586: CCS CALFA
            nxt = 17968
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(838)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 17971
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 17970
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 17969
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17968:  # 587: AD C45LIM
            nxt = 17969
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1675))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17969:  # 588: TCF +2
            nxt = 17970
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1587))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17970:  # 589: AD C45LIM
            nxt = 17971
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1675))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17971:  # 590: TS A
            nxt = 17972
            try:
                m.charge(2)
                t_e = m.addr(0)
                if nat.eq(t_e, 0):
                    if ones.overflow(m.read16(0)):
                        nxt = 17973
                        raise _Out
                else:
                    t_a = m.read16(0)
                    t_ov = ones.overflow(t_a)
                    m.write16(t_e, t_a)
                    if t_ov:
                        m.write16(0, ones.plus_one16(t_ov))
                        nxt = 17973
                        raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17972:  # 591: TCF EXDAP2
            nxt = 17973
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1635))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17973:  # 593: CCS P63FLAG
            nxt = 17974
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(983)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 17977
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 17976
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 17975
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17974:  # 594: TC EXDAP4
            nxt = 17975
            try:
                m.charge(1)
                m.write16(2, 1591)
                nxt = m.jump(m.addr(1601))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17975:  # 595: TC +2
            nxt = 17976
            try:
                m.charge(1)
                m.write16(2, 1592)
                nxt = m.jump(m.addr(1593))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17976:  # 596: TC EXDAP4
            nxt = 17977
            try:
                m.charge(1)
                m.write16(2, 1593)
                nxt = m.jump(m.addr(1601))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17977:  # 597: TC PHASCHNG
            nxt = 17978
            try:
                m.charge(1)
                m.write16(2, 1594)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17979:  # 599: CS ONE
            nxt = 17980
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17980:  # 600: TS P63FLAG
            nxt = 17981
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(983), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17982
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17981:  # 601: CA NSEC
            nxt = 17982
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1670)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17982:  # 602: TC WAITLIST
            nxt = 17983
            try:
                m.charge(1)
                m.write16(2, 1599)
                nxt = m.jump(m.addr(2656))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def EXDAP4(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.EXDAP4"""
    while True:
        if pc == 17985:  # 610: CCS JETAG
            nxt = 17986
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(969)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 17989
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 17988
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 17987
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17986:  # 611: TCF EXDAP3
            nxt = 17987
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1608))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17987:  # 612: TCF EXDAP3
            nxt = 17988
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1608))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17988:  # 613: CA ZERO
            nxt = 17989
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17989:  # 614: EXTEND
            nxt = 17990
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 17990:  # 615: WRITE ROLLJETS
            nxt = 17991
            try:
                m.charge(2)
                m.chan_write(m.addr(6), m.read16(0))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17991:  # 616: TS JETAG
            nxt = 17992
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(969), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17993
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def EXDAP3(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.EXDAP3"""
    while True:
        if pc == 17992:  # 619: CCS CALFA
            nxt = 17993
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(838)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 17996
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 17995
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 17994
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17993:  # 620: CA JETEM +1
            nxt = 17994
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(977)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17994:  # 621: TCF EXDAP1
            nxt = 17995
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1614))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17995:  # 622: CS ZERO
            nxt = 17996
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2508))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17996:  # 623: TS CMDAPMOD
            nxt = 17997
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(960), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 17998
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 17997:  # 624: CS JETEM +1
            nxt = 17998
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(977))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def EXDAP1_40_aog(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.EXDAP1@aog"""
    while True:
        if pc == 17998:  # 625: TS RAXERR
            nxt = 17999
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(891), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18000
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18011:  # 639: TS JETEM
            nxt = 18012
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(976), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18013
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def EXDAP2(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.EXDAP2"""
    while True:
        if pc == 18019:  # 649: INCR CMDAPMOD
            nxt = 18020
            try:
                m.charge(2)
                m.write16(m.addr(960), ones.add16(m.read16(m.addr(960)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18020:  # 651: CS ONE
            nxt = 18021
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18021:  # 652: TS JETAG
            nxt = 18022
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(969), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18023
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18022:  # 656: CCS P63FLAG
            nxt = 18023
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(983)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18026
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18025
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18024
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18023:  # 657: TS P63FLAG
            nxt = 18024
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(983), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18025
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18024:  # 658: NOOP
            nxt = 18025
            try:
                m.charge(1)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18025:  # 660: CCS SALFA
            nxt = 18026
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(839)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18029
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18028
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18027
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18026:  # 661: CS JETEM +1
            nxt = 18027
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(977))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18027:  # 662: TCF +2
            nxt = 18028
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1645))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18028:  # 663: CA JETEM +1
            nxt = 18029
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(977)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18029:  # 664: TS PAXERR1
            nxt = 18030
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(971), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18031
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18030:  # 665: EXTEND
            nxt = 18031
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18031:  # 666: MP HALF
            nxt = 18032
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2493)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18032:  # 667: XCH PAXERR1
            nxt = 18033
            try:
                m.charge(2)
                t_k = m.read16(m.addr(971))
                t_r = m.read16(0)
                m.write16(m.addr(971), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18033:  # 668: TS L
            nxt = 18034
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18035
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18034:  # 669: CCS SALFA
            nxt = 18035
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(839)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18038
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18037
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18036
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18035:  # 670: CS BETADOT
            nxt = 18036
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(964))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18036:  # 671: TC +2
            nxt = 18037
            try:
                m.charge(1)
                m.write16(2, 1653)
                nxt = m.jump(m.addr(1654))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18037:  # 672: CA BETADOT
            nxt = 18038
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(964)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18038:  # 673: TC BIASEDZ
            nxt = 18039
            try:
                m.charge(1)
                m.write16(2, 1655)
                nxt = m.jump(m.addr(1554))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18039:  # 674: EXTEND
            nxt = 18040
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18040:  # 675: ROR LCHAN
            nxt = 18041
            try:
                m.charge(2)
                t_v = ones.or16(m.read16(0), m.read16(1))
                m.write16(0, t_v)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18041:  # 676: INDEX A
            nxt = 18042
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18042:  # 677: CAF P/RJCODE
            nxt = 18043
            try:
                t_r = m.reword(13968, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 18042)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1680)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18043:  # 678: EXTEND
            nxt = 18044
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18044:  # 679: WRITE ROLLJETS
            nxt = 18045
            try:
                m.charge(2)
                m.chan_write(m.addr(6), m.read16(0))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18045:  # 681: CA ROLLHOLD
            nxt = 18046
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(975)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18046:  # 682: EXTEND
            nxt = 18047
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18047:  # 683: MSU ROLL/180
            nxt = 18048
            try:
                m.charge(2)
                m.write16(0, ones.ext16(ones.msu15(ones.corr15(m.read16(0)), ones.corr15(m.read16(m.addr(948))))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18048:  # 684: TS L
            nxt = 18049
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18050
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18049:  # 685: CCS SALFA
            nxt = 18050
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(839)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18053
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18052
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18051
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18050:  # 686: CA L
            nxt = 18051
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18051:  # 687: TC EXDAP1
            nxt = 18052
            try:
                m.charge(1)
                m.write16(2, 1668)
                nxt = m.jump(m.addr(1614))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18052:  # 688: CS L
            nxt = 18053
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(1))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18053:  # 689: TC EXDAP1
            nxt = 18054
            try:
                m.charge(1)
                m.write16(2, 1670)
                nxt = m.jump(m.addr(1614))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SETJTAG(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.SETJTAG"""
    while True:
        if pc == 18066:  # 718: CS TIME1
            nxt = 18067
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(21))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18067:  # 719: TS TUSED
            nxt = 18068
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(970), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18069
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18068:  # 721: CA ONE
            nxt = 18069
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18069:  # 722: TS JETAG
            nxt = 18070
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(969), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18071
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18070:  # 723: TC PHASCHNG
            nxt = 18071
            try:
                m.charge(1)
                m.write16(2, 1687)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18072:  # 726: TC TASKOVER
            nxt = 18073
            try:
                m.charge(1)
                m.write16(2, 1689)
                nxt = m.jump(m.addr(2699))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CM_2f_RCS(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.CM/RCS"""
    while True:
        if pc == 18073:  # 740: CS ONE
            nxt = 18074
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18074:  # 741: TS JNDX
            nxt = 18075
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(911), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18076
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18075:  # 743: CS 2T/TCDU
            nxt = 18076
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2518))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18076:  # 744: EXTEND
            nxt = 18077
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18077:  # 745: MP PREL
            nxt = 18078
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
        if pc == 18078:  # 746: AD L
            nxt = 18079
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18079:  # 747: TS -VT/180
            nxt = 18080
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(907), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18081
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18080:  # 749: CS ROLL/180
            nxt = 18081
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(948))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18081:  # 750: TS SR
            nxt = 18082
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(17), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18083
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18082:  # 752: CS CM/FLAGS
            nxt = 18083
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(66))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18083:  # 753: MASK BIT4
            nxt = 18084
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2503))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18084:  # 754: EXTEND
            nxt = 18085
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18085:  # 755: BZF GETLCX
            nxt = 18086
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1707))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18086:  # 756: ADS CM/FLAGS
            nxt = 18087
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(66)))
                m.write16(0, t_s)
                m.write16(m.addr(66), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18087:  # 757: CA ROLLC
            nxt = 18088
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(973)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18088:  # 758: AD SR
            nxt = 18089
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(17))))
                m.write16(m.addr(17), ones.ext16(ones.corr15(m.read16(m.addr(17)))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18089:  # 759: XCH LCX/360
            nxt = 18090
            try:
                m.charge(2)
                t_k = m.read16(m.addr(908))
                t_r = m.read16(0)
                m.write16(m.addr(908), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18090:  # 760: TCF COMPAT
            nxt = 18091
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1739))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def GETLCX(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.GETLCX"""
    while True:
        if pc == 18091:  # 763: CA POS1/2
            nxt = 18092
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2493)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18092:  # 764: DOUBLE
            nxt = 18093
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18093:  # 765: AD ROLLC
            nxt = 18094
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(973))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18094:  # 766: XCH LCX/360
            nxt = 18095
            try:
                m.charge(2)
                t_k = m.read16(m.addr(908))
                t_r = m.read16(0)
                m.write16(m.addr(908), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18095:  # 768: CA SR
            nxt = 18096
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(17)))
                m.write16(m.addr(17), ones.ext16(ones.corr15(m.read16(m.addr(17)))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18096:  # 769: AD NEG1/2
            nxt = 18097
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2491))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18097:  # 770: AD NEG1/2
            nxt = 18098
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2491))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18098:  # 771: XCH LCX/360
            nxt = 18099
            try:
                m.charge(2)
                t_k = m.read16(m.addr(908))
                t_r = m.read16(0)
                m.write16(m.addr(908), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18099:  # 772: ADS LCX/360
            nxt = 18100
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(908)))
                m.write16(0, t_s)
                m.write16(m.addr(908), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18100:  # 776: CCS -VT/180
            nxt = 18101
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(907)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18104
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18103
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18102
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18101:  # 777: AD ONE
            nxt = 18102
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18102:  # 778: TCF +2
            nxt = 18103
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1720))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18103:  # 779: AD ONE
            nxt = 18104
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18104:  # 780: EXTEND
            nxt = 18105
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18105:  # 781: MP -VT/180
            nxt = 18106
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(907)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18106:  # 782: EXTEND
            nxt = 18107
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18107:  # 783: MP 1/16A1
            nxt = 18108
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2028)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18108:  # 784: EXTEND
            nxt = 18109
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18109:  # 785: DV CALFA
            nxt = 18110
            try:
                m.charge(6)
                t_q = ones.dv(ones.corr15(m.read16(0)), ones.corr15(m.read16(1)), ones.corr15(m.read16(m.addr(838))))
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
        if pc == 18110:  # 786: TS L
            nxt = 18111
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18112
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18111:  # 787: CCS LCX/360
            nxt = 18112
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(908)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18115
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18114
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18113
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18112:  # 788: CAF POS1/2
            nxt = 18113
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2493)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18113:  # 789: TCF +2
            nxt = 18114
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1731))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18114:  # 790: CS POS1/2
            nxt = 18115
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2493))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18115:  # 791: AD LCX/360
            nxt = 18116
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(908))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18116:  # 792: AD L
            nxt = 18117
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18117:  # 793: TS L
            nxt = 18118
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18119
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18118:  # 794: TCF COMPAT
            nxt = 18119
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1739))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TRTAGXPI(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.TRTAGXPI"""
    while True:
        if pc == 18119:  # 795: INDEX A
            nxt = 18120
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18120:  # 796: CS HALFPR
            nxt = 18121
            try:
                t_r = m.reword(18876, 0, 'cs')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 18120)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2492))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18121:  # 797: DOUBLE
            nxt = 18122
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18122:  # 798: ADS LCX/360
            nxt = 18123
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(908)))
                m.write16(0, t_s)
                m.write16(m.addr(908), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def COMPAT(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.COMPAT"""
    while True:
        if pc == 18123:  # 800: CA LCX/360
            nxt = 18124
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(908)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18124:  # 801: EXTEND
            nxt = 18125
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18125:  # 802: MP CALFA
            nxt = 18126
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(838)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18126:  # 803: TS LCX/360
            nxt = 18127
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(908), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18128
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18127:  # 805: CCS CMDAPMOD
            nxt = 18128
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(960)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18131
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18130
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18129
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18128:  # 806: TC DZCALL1
            nxt = 18129
            try:
                m.charge(1)
                m.write16(2, 1745)
                nxt = m.jump(m.addr(1981))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18129:  # 808: TC +1
            nxt = 18130
            try:
                m.charge(1)
                m.write16(2, 1746)
                nxt = m.jump(m.addr(1746))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18130:  # 809: CA LCX/360
            nxt = 18131
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(908)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18131:  # 810: TS LCX/360
            nxt = 18132
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(908), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18133
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18132:  # 811: TS PAXERR1
            nxt = 18133
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(971), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18134
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18133:  # 814: CA -VT/180
            nxt = 18134
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(907)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18134:  # 815: TS SR
            nxt = 18135
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(17), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18136
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18135:  # 816: CA SR
            nxt = 18136
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(17)))
                m.write16(m.addr(17), ones.ext16(ones.corr15(m.read16(m.addr(17)))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18136:  # 817: TS -VT/180E
            nxt = 18137
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(888), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18138
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18137:  # 818: XCH -VT/180
            nxt = 18138
            try:
                m.charge(2)
                t_k = m.read16(m.addr(907))
                t_r = m.read16(0)
                m.write16(m.addr(907), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18138:  # 819: EXTEND
            nxt = 18139
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18139:  # 820: MP -VT/180
            nxt = 18140
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(907)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18140:  # 821: EXTEND
            nxt = 18141
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18141:  # 822: MP 180/8ATT
            nxt = 18142
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2028)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18142:  # 823: TS VSQ/4API
            nxt = 18143
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(910), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18144
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def WHICHALF(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.WHICHALF"""
    while True:
        if pc == 18143:  # 827: DOUBLE
            nxt = 18144
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18144:  # 828: COM
            nxt = 18145
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18145:  # 829: AD BUFLIM
            nxt = 18146
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2033))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18146:  # 830: TS L
            nxt = 18147
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18148
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18147:  # 831: CCS -VT/180
            nxt = 18148
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(907)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18151
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18150
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18149
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18148:  # 832: CS L
            nxt = 18149
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(1))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18149:  # 833: TCF +2
            nxt = 18150
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1767))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18150:  # 834: CA L
            nxt = 18151
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18151:  # 835: AD LCX/360
            nxt = 18152
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(908))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18152:  # 836: AD BUFLIM
            nxt = 18153
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2033))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18153:  # 837: EXTEND
            nxt = 18154
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18154:  # 838: BZMF REFLECT
            nxt = 18155
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1783))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18155:  # 842: COM
            nxt = 18156
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18156:  # 843: AD BUFLIM
            nxt = 18157
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2033))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18157:  # 844: AD BUFLIM
            nxt = 18158
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2033))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18158:  # 845: EXTEND
            nxt = 18159
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18159:  # 846: BZMF DZ1
            nxt = 18160
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1790))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18160:  # 850: CS VSQMIN
            nxt = 18161
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2027))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18161:  # 851: AD VSQ/4API
            nxt = 18162
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(910))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18162:  # 852: EXTEND
            nxt = 18163
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18163:  # 853: BZMF DZCALL
            nxt = 18164
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1977))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18164:  # 857: CS JNDX
            nxt = 18165
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(911))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18165:  # 858: TS JNDX1
            nxt = 18166
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(912), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18167
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18166:  # 859: TC OVRLINE1
            nxt = 18167
            try:
                m.charge(1)
                m.write16(2, 1783)
                nxt = m.jump(m.addr(1833))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def REFLECT(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.REFLECT"""
    while True:
        if pc == 18167:  # 861: CS -VT/180
            nxt = 18168
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(907))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18168:  # 862: TS -VT/180
            nxt = 18169
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(907), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18170
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18169:  # 863: TS SR
            nxt = 18170
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(17), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18171
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18170:  # 865: CS LCX/360
            nxt = 18171
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(908))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18171:  # 866: TS LCX/360
            nxt = 18172
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(908), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18173
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18172:  # 867: CS JNDX
            nxt = 18173
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(911))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18173:  # 868: TS JNDX
            nxt = 18174
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(911), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18175
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def MAXVTEST(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.MAXVTEST"""
    while True:
        if pc == 18184:  # 888: CS JNDX
            nxt = 18185
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(911))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18185:  # 889: TS JNDX1
            nxt = 18186
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(912), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18187
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18186:  # 890: CS XS/360
            nxt = 18187
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2033))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18187:  # 891: AD VSQ/4API
            nxt = 18188
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(910))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18188:  # 892: AD LCX/360
            nxt = 18189
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(908))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18189:  # 893: TS XD/360
            nxt = 18190
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(909), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18191
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18190:  # 895: AD -VM/360K
            nxt = 18191
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2032))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18191:  # 896: COM
            nxt = 18192
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18192:  # 897: EXTEND
            nxt = 18193
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18193:  # 898: BZMF MAXVTIM1
            nxt = 18194
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1815))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18194:  # 899: CA XD/360
            nxt = 18195
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(909)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18195:  # 900: EXTEND
            nxt = 18196
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18196:  # 901: MP KTRCS
            nxt = 18197
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2493)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18197:  # 902: DDOUBL
            nxt = 18198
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
        if pc == 18198:  # 904: TC GETON1
            nxt = 18199
            try:
                m.charge(1)
                m.write16(2, 1815)
                nxt = m.jump(m.addr(1818))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def GETON1(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.GETON1"""
    while True:
        if pc == 18202:  # 908: TS VDT/180
            nxt = 18203
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(887), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18204
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18203:  # 909: AD -VT/180
            nxt = 18204
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(907))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18204:  # 910: DOUBLE
            nxt = 18205
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18205:  # 911: EXTEND
            nxt = 18206
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18206:  # 912: MP 180/8ATT
            nxt = 18207
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2028)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18207:  # 913: TS TON1
            nxt = 18208
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(913), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18209
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18208:  # 916: EXTEND
            nxt = 18209
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18209:  # 917: BZMF OVRLINE
            nxt = 18210
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1827))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18210:  # 918: TC GETON2
            nxt = 18211
            try:
                m.charge(1)
                m.write16(2, 1827)
                nxt = m.jump(m.addr(1837))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def MAXVTIM2(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.MAXVTIM2"""
    while True:
        if pc == 18213:  # 922: CA JNDX1
            nxt = 18214
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(912)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18214:  # 923: TS JNDX
            nxt = 18215
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(911), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18216
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18215:  # 924: CS TON1
            nxt = 18216
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(913))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18216:  # 925: TCF OVRLINE2 +1
            nxt = 18217
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1836))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def OVRLINE1(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.OVRLINE1"""
    while True:
        if pc == 18217:  # 927: CS -VT/180
            nxt = 18218
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(907))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18218:  # 928: TS VDT/180
            nxt = 18219
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(887), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18220
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def OVRLINE2(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.OVRLINE2"""
    while True:
        if pc == 18219:  # 929: CA ZERO
            nxt = 18220
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18220:  # 930: TS TON1
            nxt = 18221
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(913), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18222
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def GETON2(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.GETON2"""
    while True:
        if pc == 18221:  # 931: CA VDT/180
            nxt = 18222
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(887)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18222:  # 932: DOUBLE
            nxt = 18223
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18223:  # 933: EXTEND
            nxt = 18224
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18224:  # 934: MP 180/8ATT
            nxt = 18225
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2028)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18225:  # 935: DOUBLE
            nxt = 18226
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18226:  # 936: TS TON2
            nxt = 18227
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(903), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18228
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18227:  # 938: COM
            nxt = 18228
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18228:  # 939: EXTEND
            nxt = 18229
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18229:  # 940: BZMF GETOFF
            nxt = 18230
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1849))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18230:  # 941: TS TON2
            nxt = 18231
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(903), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18232
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18231:  # 942: CA JNDX
            nxt = 18232
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(911)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18232:  # 943: TS JNDX1
            nxt = 18233
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(912), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18234
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def GETOFF(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.GETOFF"""
    while True:
        if pc == 18233:  # 945: CS TON2
            nxt = 18234
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(903))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18234:  # 946: EXTEND
            nxt = 18235
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18235:  # 947: MP VDT/180
            nxt = 18236
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(887)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18236:  # 948: TS XD/360
            nxt = 18237
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(909), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18238
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18237:  # 949: CS VDT/180
            nxt = 18238
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(887))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18238:  # 950: EXTEND
            nxt = 18239
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18239:  # 951: BZF TOFFOVFL
            nxt = 18240
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1867))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18240:  # 952: AD -VT/180
            nxt = 18241
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(907))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18241:  # 953: EXTEND
            nxt = 18242
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18242:  # 954: MP TON1
            nxt = 18243
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(913)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18243:  # 955: AD XD/360
            nxt = 18244
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(909))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18244:  # 956: AD LCX/360
            nxt = 18245
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(908))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18245:  # 957: ZL
            nxt = 18246
            try:
                m.charge(2)
                m.write16(1, 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18246:  # 958: XCH L
            nxt = 18247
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
        if pc == 18247:  # 959: EXTEND
            nxt = 18248
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18248:  # 960: DV VDT/180
            nxt = 18249
            try:
                m.charge(6)
                t_q = ones.dv(ones.corr15(m.read16(0)), ones.corr15(m.read16(1)), ones.corr15(m.read16(m.addr(887))))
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
        if pc == 18249:  # 961: EXTEND
            nxt = 18250
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18250:  # 962: BZF GETOFF2
            nxt = 18251
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1869))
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

def TIMSCAL(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.TIMSCAL"""
    while True:
        if pc == 18258:  # 972: TS TOFF
            nxt = 18259
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(901), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18260
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18259:  # 974: CAF 4JETT
            nxt = 18260
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2030)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18260:  # 975: EXTEND
            nxt = 18261
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18261:  # 976: MP TON1
            nxt = 18262
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(913)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18262:  # 977: TS TON1
            nxt = 18263
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(913), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18264
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18263:  # 979: CAF 4JETT
            nxt = 18264
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2030)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18264:  # 980: EXTEND
            nxt = 18265
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18265:  # 981: MP TON2
            nxt = 18266
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(903)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18266:  # 982: TS TON2
            nxt = 18267
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(903), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18268
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18267:  # 984: CA ZERO
            nxt = 18268
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18268:  # 985: TS JETAG
            nxt = 18269
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(969), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18270
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18269:  # 991: CA ONE
            nxt = 18270
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18270:  # 992: TS SW/NDX
            nxt = 18271
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(197), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18272
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TIMETST(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.TIMETST"""
    while True:
        if pc == 18271:  # 1004: CA TIME1
            nxt = 18272
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(21)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18272:  # 1005: AD POS1/2
            nxt = 18273
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2493))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18273:  # 1006: AD POS1/2
            nxt = 18274
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2493))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18274:  # 1007: ADS TUSED
            nxt = 18275
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(970)))
                m.write16(0, t_s)
                m.write16(m.addr(970), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18275:  # 1009: CA -T-3
            nxt = 18276
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2026)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18276:  # 1011: ADS TUSED
            nxt = 18277
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(970)))
                m.write16(0, t_s)
                m.write16(m.addr(970), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18277:  # 1013: CS TWO
            nxt = 18278
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2505))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18278:  # 1014: AD TON1
            nxt = 18279
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(913))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18279:  # 1015: EXTEND
            nxt = 18280
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18280:  # 1016: BZMF TIMETST1
            nxt = 18281
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1906))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18281:  # 1017: INDEX JNDX
            nxt = 18282
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(911))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18282:  # 1018: CAF P/RJCODE
            nxt = 18283
            try:
                t_r = m.reword(13968, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 18282)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1680)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18283:  # 1019: TS T1BITS
            nxt = 18284
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(914), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18285
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18284:  # 1021: CA TON1
            nxt = 18285
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(913)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18285:  # 1022: ADS TUSED
            nxt = 18286
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(970)))
                m.write16(0, t_s)
                m.write16(m.addr(970), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18286:  # 1023: EXTEND
            nxt = 18287
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18287:  # 1024: BZMF TOFFTEST
            nxt = 18288
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1908))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18288:  # 1025: CA ZERO
            nxt = 18289
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18289:  # 1026: TCF TIMETST3
            nxt = 18290
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1933))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TIMETST1(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.TIMETST1"""
    while True:
        if pc == 18290:  # 1027: CS ONE
            nxt = 18291
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18291:  # 1028: TS TON1
            nxt = 18292
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(913), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18293
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TOFFTEST(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.TOFFTEST"""
    while True:
        if pc == 18292:  # 1029: CS TWO
            nxt = 18293
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2505))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18293:  # 1030: AD TOFF
            nxt = 18294
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(901))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18294:  # 1031: EXTEND
            nxt = 18295
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18295:  # 1032: BZMF TIMETST2
            nxt = 18296
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1918))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18296:  # 1033: CA TOFF
            nxt = 18297
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(901)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18297:  # 1034: ADS TUSED
            nxt = 18298
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(970)))
                m.write16(0, t_s)
                m.write16(m.addr(970), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18298:  # 1035: EXTEND
            nxt = 18299
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18299:  # 1036: BZMF TON2TEST
            nxt = 18300
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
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
        if pc == 18300:  # 1037: CA ZERO
            nxt = 18301
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18301:  # 1038: TCF TIMETST4
            nxt = 18302
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1935))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TIMETST2(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.TIMETST2"""
    while True:
        if pc == 18302:  # 1039: CS ONE
            nxt = 18303
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18303:  # 1040: TS TOFF
            nxt = 18304
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(901), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18305
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TON2TEST(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.TON2TEST"""
    while True:
        if pc == 18304:  # 1041: CS TWO
            nxt = 18305
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2505))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18305:  # 1042: AD TON2
            nxt = 18306
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(903))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18306:  # 1043: EXTEND
            nxt = 18307
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18307:  # 1044: BZMF TIMETST5
            nxt = 18308
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1936))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18308:  # 1046: INDEX JNDX1
            nxt = 18309
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(912))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18309:  # 1047: CAF P/RJCODE
            nxt = 18310
            try:
                t_r = m.reword(13968, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 18309)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1680)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18310:  # 1048: TS T2BITS
            nxt = 18311
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(904), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18312
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18311:  # 1049: CA TON2
            nxt = 18312
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(903)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18312:  # 1050: ADS TUSED
            nxt = 18313
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(970)))
                m.write16(0, t_s)
                m.write16(m.addr(970), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18313:  # 1051: EXTEND
            nxt = 18314
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18314:  # 1052: BZMF JETCALL1
            nxt = 18315
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1938))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18315:  # 1053: CA ZERO
            nxt = 18316
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18316:  # 1054: TCF TIMETST5 +1
            nxt = 18317
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1937))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TIMETST3(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.TIMETST3"""
    while True:
        if pc == 18317:  # 1055: TS TON1
            nxt = 18318
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(913), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18319
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18318:  # 1056: CS ONE
            nxt = 18319
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TIMETST4(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.TIMETST4"""
    while True:
        if pc == 18319:  # 1057: TS TOFF
            nxt = 18320
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(901), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18321
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TIMETST5(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.TIMETST5"""
    while True:
        if pc == 18320:  # 1058: CS ONE
            nxt = 18321
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18321:  # 1059: TS TON2
            nxt = 18322
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(903), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18323
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def JETCALL1(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.JETCALL1"""
    while True:
        if pc == 18322:  # 1068: CA ZERO
            nxt = 18323
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18323:  # 1069: TS OUTTAG
            nxt = 18324
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(905), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18325
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18324:  # 1070: TS NUJET
            nxt = 18325
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(906), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18326
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18325:  # 1071: TS TBITS
            nxt = 18326
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(902), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18327
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18326:  # 1072: DXCH TON1
            nxt = 18327
            try:
                m.charge(3)
                t_h = m.read16(m.addr(913))
                t_l = m.read16(nat.add(m.addr(913), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(913), t_a)
                m.write16(nat.add(m.addr(913), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18327:  # 1073: CCS A
            nxt = 18328
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18331
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18330
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18329
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18328:  # 1074: TCF JETCALL2
            nxt = 18329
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

def JETCALL3(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.JETCALL3"""
    while True:
        if pc == 18329:  # 1075: LXCH NUJET
            nxt = 18330
            try:
                m.charge(2)
                t_k = m.read16(m.addr(906))
                t_r = m.read16(1)
                m.write16(m.addr(906), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18330:  # 1076: CS ONE
            nxt = 18331
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18331:  # 1077: DXCH TOFF
            nxt = 18332
            try:
                m.charge(3)
                t_h = m.read16(m.addr(901))
                t_l = m.read16(nat.add(m.addr(901), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(901), t_a)
                m.write16(nat.add(m.addr(901), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18332:  # 1078: CCS A
            nxt = 18333
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18336
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18335
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18334
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18333:  # 1079: TCF JETCALL2
            nxt = 18334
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
        if pc == 18334:  # 1080: LXCH NUJET
            nxt = 18335
            try:
                m.charge(2)
                t_k = m.read16(m.addr(906))
                t_r = m.read16(1)
                m.write16(m.addr(906), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18335:  # 1081: CS ONE
            nxt = 18336
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18336:  # 1082: DXCH TON2
            nxt = 18337
            try:
                m.charge(3)
                t_h = m.read16(m.addr(903))
                t_l = m.read16(nat.add(m.addr(903), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(903), t_a)
                m.write16(nat.add(m.addr(903), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18337:  # 1083: CCS A
            nxt = 18338
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18341
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18340
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18339
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18338:  # 1084: TCF JETCALL2
            nxt = 18339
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
        if pc == 18339:  # 1085: LXCH NUJET
            nxt = 18340
            try:
                m.charge(2)
                t_k = m.read16(m.addr(906))
                t_r = m.read16(1)
                m.write16(m.addr(906), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18340:  # 1086: TC JETACTN
            nxt = 18341
            try:
                m.charge(1)
                m.write16(2, 1957)
                nxt = m.jump(m.addr(1964))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def JETCALL2(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.JETCALL2"""
    while True:
        if pc == 18341:  # 1087: XCH L
            nxt = 18342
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
        if pc == 18342:  # 1088: ADS NUJET
            nxt = 18343
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(906)))
                m.write16(0, t_s)
                m.write16(m.addr(906), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18343:  # 1089: XCH L
            nxt = 18344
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
        if pc == 18344:  # 1090: AD ONE
            nxt = 18345
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18345:  # 1091: TC WAITLIST
            nxt = 18346
            try:
                m.charge(1)
                m.write16(2, 1962)
                nxt = m.jump(m.addr(2656))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def JETCALL(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.JETCALL"""
    while True:
        if pc == 18354:  # 1107: CAF BIT2
            nxt = 18355
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2505)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18355:  # 1108: TS OUTTAG
            nxt = 18356
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(905), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18357
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18356:  # 1109: MASK CM/FLAGS
            nxt = 18357
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(66))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18357:  # 1110: EXTEND
            nxt = 18358
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18358:  # 1111: BZF JETACTN +1
            nxt = 18359
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1965))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18359:  # 1112: ZL
            nxt = 18360
            try:
                m.charge(2)
                m.write16(1, 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18360:  # 1113: TCF JETCALL3
            nxt = 18361
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1945))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DZCALL(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.DZCALL"""
    while True:
        if pc == 18361:  # 1117: CA ZERO
            nxt = 18362
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18362:  # 1118: EXTEND
            nxt = 18363
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18363:  # 1119: WRITE ROLLJETS
            nxt = 18364
            try:
                m.charge(2)
                m.chan_write(m.addr(6), m.read16(0))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18364:  # 1120: TS VDT/180
            nxt = 18365
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(887), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18366
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DZCALL1(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.DZCALL1"""
    while True:
        if pc == 18365:  # 1121: TS JETAG
            nxt = 18366
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(969), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18367
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18366:  # 1122: TC ROLLDUMP
            nxt = 18367
            try:
                m.charge(1)
                m.write16(2, 1983)
                nxt = m.jump(m.addr(1969))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CM_2f_FDAI(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.CM/FDAI"""
    while True:
        if pc == 18367:  # 1137: CCS CMDAPMOD
            nxt = 18368
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(960)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18371
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18370
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18369
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18368:  # 1138: TCF CM/FDAIR -1
            nxt = 18369
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1992))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18369:  # 1139: TCF +2
            nxt = 18370
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1987))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18370:  # 1140: TCF +1
            nxt = 18371
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1987))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18371:  # 1141: CS PHIDOT
            nxt = 18372
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(965))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18372:  # 1142: EXTEND
            nxt = 18373
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18373:  # 1143: MP CALFA
            nxt = 18374
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(838)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18374:  # 1144: EXTEND
            nxt = 18375
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18375:  # 1145: MP HALF
            nxt = 18376
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2493)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18376:  # 1146: ADS PAXERR1
            nxt = 18377
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(971)))
                m.write16(0, t_s)
                m.write16(m.addr(971), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CM_2f_FDAIR(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.CM/FDAIR"""
    while True:
        if pc == 18377:  # 1149: CA HALF
            nxt = 18378
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2493)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18378:  # 1150: EXTEND
            nxt = 18379
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18379:  # 1151: MP PAXERR1
            nxt = 18380
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(971)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18380:  # 1152: TS PAXERR
            nxt = 18381
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(830), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18382
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CM_2f_DUMPR(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.CM/DUMPR"""
    while True:
        if pc == 18381:  # 1161: CS SW/NDX
            nxt = 18382
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(197))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18382:  # 1162: TS SW/NDX
            nxt = 18383
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(197), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18384
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18383:  # 1163: EXTEND
            nxt = 18384
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18384:  # 1164: BZMF CMTMFILE
            nxt = 18385
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(2004))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18385:  # 1168: TC IBNKCALL
            nxt = 18386
            try:
                m.charge(1)
                m.write16(2, 2002)
                nxt = m.jump(m.addr(2459))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18387:  # 1171: TC CM/END
            nxt = 18388
            try:
                m.charge(1)
                m.write16(2, 2004)
                nxt = m.jump(m.addr(2018))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CMTMFILE(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.CMTMFILE"""
    while True:
        if pc == 18388:  # 1176: AD THREE
            nxt = 18389
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(3212))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18389:  # 1177: EXTEND
            nxt = 18390
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18390:  # 1178: BZMF SAVENDX
            nxt = 18391
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(2010))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18391:  # 1180: CA TIME1
            nxt = 18392
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(21)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18392:  # 1181: TS CMTMTIME
            nxt = 18393
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(196), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18394
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18393:  # 1182: CS THIRTEEN
            nxt = 18394
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2512))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SAVENDX(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.SAVENDX"""
    while True:
        if pc == 18394:  # 1183: TS SW/NDX
            nxt = 18395
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(197), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18396
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18395:  # 1184: EXTEND
            nxt = 18396
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18396:  # 1185: DCA PREL
            nxt = 18397
            try:
                m.charge(3)
                t_h = m.read16(m.addr(961))
                t_l = m.read16(nat.add(m.addr(961), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18397:  # 1186: INDEX SW/NDX
            nxt = 18398
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(197))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18398:  # 1187: DXCH ENDBUF -1
            nxt = 18399
            try:
                t_r = m.reword(21716, 0, 'dxch')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 18398)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(211))
                t_l = m.read16(nat.add(m.addr(211), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(211), t_a)
                m.write16(nat.add(m.addr(211), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18399:  # 1188: CA RREL
            nxt = 18400
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(963)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18400:  # 1189: INDEX SW/NDX
            nxt = 18401
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(197))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18401:  # 1190: TS ENDBUF +1
            nxt = 18402
            try:
                t_r = m.reword(22741, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 18401)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(213), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18403
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def S40_2e_8_40_omegac(m, pc):
    """Colossus237.P40-P47.S40·8@omegac"""
    while True:
        if pc == 18555:  # 1598: TS REPFRAC
            nxt = 18556
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(938), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18557
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def XPRODUCT(m, pc):
    """Colossus237.P40-P47.XPRODUCT"""
    while True:
        if pc == 18591:  # 1637: VLOAD VXSC
            nxt = 18592
            try:
                m.write16(116, agcmem.cpu_of(18592))
                m.write_raw(2097151, 1067167)
                t_p = 1988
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
        if pc == 18594:  # 1640: VSL2 VSU
            nxt = 18595
            try:
                m.write16(116, agcmem.cpu_of(18594))
                m.write_raw(2097151, 1067170)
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
        if pc == 18596:  # 1642: UNIT PDVL
            nxt = 18597
            try:
                m.write16(116, agcmem.cpu_of(18596))
                m.write_raw(2097151, 1067172)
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
        if pc == 18598:  # 1644: UNIT VXV
            nxt = 18599
            try:
                m.write16(116, agcmem.cpu_of(18598))
                m.write_raw(2097151, 1067174)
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
        if pc == 18599:  # 1645: MXV CALL
            nxt = 18600
            try:
                m.write16(116, agcmem.cpu_of(18600))
                m.write_raw(2097151, 1067175)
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
        if pc == 18602:  # 1648: VXSC
            nxt = 18603
            try:
                m.write16(116, agcmem.cpu_of(18603))
                m.write_raw(2097151, 0)
                t_p = 1700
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
        if pc == 1067167:  # 1637: (VXSC)
            nxt = 1067168
            try:
                m.write16(116, agcmem.cpu_of(18593))
                m.write_raw(2097151, 0)
                t_p = 1986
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
        if pc == 1067170:  # 1640: (VSU)
            nxt = 1067171
            try:
                m.write16(116, agcmem.cpu_of(18595))
                m.write_raw(2097151, 0)
                t_p = 1818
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
        if pc == 1067172:  # 1642: (PDVL)
            nxt = 1067173
            try:
                m.write16(116, agcmem.cpu_of(18597))
                m.write_raw(2097151, 0)
                t_p = 1839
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
        if pc == 1067174:  # 1644: (VXV)
            nxt = 1067175
            try:
                m.write16(116, agcmem.cpu_of(18598))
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
        if pc == 1067175:  # 1645: (CALL)
            nxt = 1067176
            try:
                m.write16(116, agcmem.cpu_of(18601))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(18602)))
                t_j = 24447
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

def OMEGACLC(m, pc):
    """Colossus237.P40-P47.OMEGACLC"""
    while True:
        if pc == 18604:  # 1650: STORE  OMEGAC
            nxt = 18605
            try:
                m.write16(116, agcmem.cpu_of(18604))
                m.write_raw(2097151, 0)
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
        if pc == 18605:  # 1651: GOTO
            nxt = 18606
            try:
                m.write16(116, agcmem.cpu_of(18606))
                m.write_raw(2097151, 0)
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

def ROLLPREP_40_oganow(m, pc):
    """Colossus237.TVCEXECUTIVE.ROLLPREP@oganow"""
    while True:
        if pc == 18873:  # 97: XCH OGANOW
            nxt = 18874
            try:
                m.charge(2)
                t_k = m.read16(m.addr(954))
                t_r = m.read16(0)
                m.write16(m.addr(954), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18874:  # 98: XCH OGAPAST
            nxt = 18875
            try:
                m.charge(2)
                t_k = m.read16(m.addr(955))
                t_r = m.read16(0)
                m.write16(m.addr(955), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18881:  # 107: TS OGAERR
            nxt = 18882
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(956), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18883
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def VARGAINS(m, pc):
    """Colossus237.TVCEXECUTIVE.VARGAINS"""
    while True:
        if pc == 18888:  # 118: CAF BIT13
            nxt = 18889
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2494)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18889:  # 119: EXTEND
            nxt = 18890
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18890:  # 120: RAND DSALMOUT
            nxt = 18891
            try:
                m.charge(2)
                t_v = ones.and16(m.read16(0), m.chan_read(m.addr(9)))
                m.write16(0, t_v)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18891:  # 121: CCS A
            nxt = 18892
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18895
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18894
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18893
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18892:  # 122: TCF +4
            nxt = 18893
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1488))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18893:  # 123: CAF TWO
            nxt = 18894
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2505)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18894:  # 124: TS TVCEXPHS
            nxt = 18895
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(945), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18896
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18895:  # 125: TCF SWT/COR
            nxt = 18896
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1512))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18896:  # 127: CCS VCNTR
            nxt = 18897
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(939)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18900
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18899
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18898
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18897:  # 128: TCF +4
            nxt = 18898
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1493))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18898:  # 129: TCF GAINCHNG
            nxt = 18899
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1497))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18899:  # 130: TCF +0
            nxt = 18900
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1491))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18900:  # 131: TCF VARGAINS +5
            nxt = 18901
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1485))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18901:  # 133: TS VCNTRTMP
            nxt = 18902
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(947), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18903
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18902:  # 134: CAE CSMMASS
            nxt = 18903
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(828)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18903:  # 135: TS MASSTMP
            nxt = 18904
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(946), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18905
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18904:  # 136: TCF EXECCOPY
            nxt = 18905
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1505))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def GAINCHNG(m, pc):
    """Colossus237.TVCEXECUTIVE.GAINCHNG"""
    while True:
        if pc == 18905:  # 138: TC IBNKCALL
            nxt = 18906
            try:
                m.charge(1)
                m.write16(2, 1498)
                nxt = m.jump(m.addr(2459))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18907:  # 140: TC S40.15
            nxt = 18908
            try:
                m.charge(1)
                m.write16(2, 1500)
                nxt = m.jump(m.addr(1637))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18908:  # 141: CS TENMDOT
            nxt = 18909
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(935))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18909:  # 142: AD CSMMASS
            nxt = 18910
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(828))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18910:  # 143: TS MASSTMP
            nxt = 18911
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(946), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18912
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18911:  # 145: CAF NINETEEN
            nxt = 18912
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2300)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NOUPDATE(m, pc):
    """Colossus237.TVCEXECUTIVE.NOUPDATE"""
    while True:
        if pc == 18912:  # 146: TS VCNTRTMP
            nxt = 18913
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(947), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18914
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def EXECCOPY_40_omegac(m, pc):
    """Colossus237.TVCEXECUTIVE.EXECCOPY@omegac"""
    while True:
        if pc == 18913:  # 148: INCR TVCEXPHS
            nxt = 18914
            try:
                m.charge(2)
                m.write16(m.addr(945), ones.add16(m.read16(m.addr(945)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18917:  # 154: TS VCNTR
            nxt = 18918
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(939), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18919
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18919:  # 157: INCR TVCEXPHS
            nxt = 18920
            try:
                m.charge(2)
                m.write16(m.addr(945), ones.add16(m.read16(m.addr(945)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def EXECCOPY_40_v97vcntr(m, pc):
    """Colossus237.TVCEXECUTIVE.EXECCOPY@v97vcntr"""
    while True:
        if pc == 18918:  # 155: TS V97VCNTR
            nxt = 18919
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(804), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18920
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SWT_2f_COR(m, pc):
    """Colossus237.TVCEXECUTIVE.SWT/COR"""
    while True:
        if pc == 18920:  # 159: CCS CNTR
            nxt = 18921
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(807)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 18924
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 18923
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 18922
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18921:  # 160: TCF +4
            nxt = 18922
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1517))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18922:  # 161: TCF SWTCHOVR
            nxt = 18923
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1531))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18923:  # 162: TCF REPCHEK
            nxt = 18924
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1521))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18924:  # 163: TCF SWTCHOVR
            nxt = 18925
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1531))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18925:  # 165: TS CNTRTMP
            nxt = 18926
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(967), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18927
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18926:  # 166: CAF SEVEN
            nxt = 18927
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2510)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18927:  # 167: TS TVCEXPHS
            nxt = 18928
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(945), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18929
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18928:  # 169: TCF CNTRCOPY
            nxt = 18929
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1618))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def REPCHEK(m, pc):
    """Colossus237.TVCEXECUTIVE.REPCHEK"""
    while True:
        if pc == 18929:  # 171: CAE REPFRAC
            nxt = 18930
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(938)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18930:  # 172: EXTEND
            nxt = 18931
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18931:  # 173: BZMF +5
            nxt = 18932
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1528))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18932:  # 174: TS TEMPDAP +1
            nxt = 18933
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(806), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18934
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18933:  # 175: CAF FIVE
            nxt = 18934
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2509)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18934:  # 176: TS TVCEXPHS
            nxt = 18935
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(945), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18936
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18935:  # 177: TCF CORSETUP
            nxt = 18936
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1579))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18936:  # 179: CAF EIGHT
            nxt = 18937
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2503)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18937:  # 180: TS TVCEXPHS
            nxt = 18938
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(945), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18939
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18938:  # 181: TCF STRKUP
            nxt = 18939
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1621))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SWTCHOVR_40_omegac(m, pc):
    """Colossus237.TVCEXECUTIVE.SWTCHOVR@omegac"""
    while True:
        if pc == 18953:  # 200: TS TVCEXPHS
            nxt = 18954
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(945), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18955
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SWTCOPY(m, pc):
    """Colossus237.TVCEXECUTIVE.SWTCOPY"""
    while True:
        if pc == 18967:  # 217: INCR TVCEXPHS
            nxt = 18968
            try:
                m.charge(2)
                m.write16(m.addr(945), ones.add16(m.read16(m.addr(945)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18968:  # 220: CAF OCT37774
            nxt = 18969
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(4031)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18969:  # 221: TS T5TVCDT
            nxt = 18970
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(925), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18971
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18970:  # 223: CAE EKPRIME +1
            nxt = 18971
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(780)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18971:  # 224: DOUBLE
            nxt = 18972
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18972:  # 225: DOUBLE
            nxt = 18973
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18973:  # 226: TS KPRIMEDT
            nxt = 18974
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(932), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18975
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18974:  # 234: CAE TKTLX/I
            nxt = 18975
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(962)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18975:  # 235: TS KTLX/I
            nxt = 18976
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(934), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18977
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18976:  # 237: TC S40.15 +7
            nxt = 18977
            try:
                m.charge(1)
                m.write16(2, 1569)
                nxt = m.jump(m.addr(1644))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def STRKCALL_40_omegac(m, pc):
    """Colossus237.TVCEXECUTIVE.STRKCALL@omegac"""
    while True:
        if pc == 18983:  # 246: INCR TVCEXPHS
            nxt = 18984
            try:
                m.charge(2)
                m.write16(m.addr(945), ones.add16(m.read16(m.addr(945)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TEMPSET(m, pc):
    """Colossus237.TVCEXECUTIVE.TEMPSET"""
    while True:
        if pc == 18984:  # 248: CAE ECORFRAC
            nxt = 18985
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(786)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18985:  # 249: TS TEMPDAP +1
            nxt = 18986
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(806), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18987
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18986:  # 251: INCR TVCEXPHS
            nxt = 18987
            try:
                m.charge(2)
                m.write16(m.addr(945), ones.add16(m.read16(m.addr(945)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CORSETUP(m, pc):
    """Colossus237.TVCEXECUTIVE.CORSETUP"""
    while True:
        if pc == 18987:  # 253: CAE DAPDATR1
            nxt = 18988
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(822)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18988:  # 254: MASK BIT13
            nxt = 18989
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2494))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18989:  # 255: EXTEND
            nxt = 18990
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 18990:  # 256: BZF +2
            nxt = 18991
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1584))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18991:  # 257: CAE TEMPDAP +1
            nxt = 18992
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(806)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18992:  # 258: AD TEMPDAP +1
            nxt = 18993
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(806))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18993:  # 259: TS TEMPDAP
            nxt = 18994
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(805), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18995
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18994:  # 261: CAF NEGONE
            nxt = 18995
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(4046)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 18995:  # 262: TS CNTRTMP
            nxt = 18996
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(967), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 18997
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CORCOPY(m, pc):
    """Colossus237.TVCEXECUTIVE.CORCOPY"""
    while True:
        if pc == 19016:  # 287: INCR TVCEXPHS
            nxt = 19017
            try:
                m.charge(2)
                m.write16(m.addr(945), ones.add16(m.read16(m.addr(945)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19017:  # 289: EXTEND
            nxt = 19018
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19018:  # 290: DCA PACTTMP
            nxt = 19019
            try:
                m.charge(3)
                t_h = m.read16(m.addr(963))
                t_l = m.read16(nat.add(m.addr(963), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19019:  # 291: TS PACTOFF
            nxt = 19020
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(789), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19021
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19020:  # 292: DXCH PDELOFF
            nxt = 19021
            try:
                m.charge(3)
                t_h = m.read16(m.addr(917))
                t_l = m.read16(nat.add(m.addr(917), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(917), t_a)
                m.write16(nat.add(m.addr(917), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19021:  # 294: EXTEND
            nxt = 19022
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19022:  # 295: DCA YACTTMP
            nxt = 19023
            try:
                m.charge(3)
                t_h = m.read16(m.addr(965))
                t_l = m.read16(nat.add(m.addr(965), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19023:  # 296: TS YACTOFF
            nxt = 19024
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(790), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19025
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19024:  # 297: DXCH YDELOFF
            nxt = 19025
            try:
                m.charge(3)
                t_h = m.read16(m.addr(919))
                t_l = m.read16(nat.add(m.addr(919), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(919), t_a)
                m.write16(nat.add(m.addr(919), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19025:  # 299: INCR TVCEXPHS
            nxt = 19026
            try:
                m.charge(2)
                m.write16(m.addr(945), ones.add16(m.read16(m.addr(945)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CNTRCOPY(m, pc):
    """Colossus237.TVCEXECUTIVE.CNTRCOPY"""
    while True:
        if pc == 19026:  # 301: CAE CNTRTMP
            nxt = 19027
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(967)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19027:  # 302: TS CNTR
            nxt = 19028
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(807), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19029
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19028:  # 304: INCR TVCEXPHS
            nxt = 19029
            try:
                m.charge(2)
                m.write16(m.addr(945), ones.add16(m.read16(m.addr(945)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def STRKNOW(m, pc):
    """Colossus237.TVCEXECUTIVE.STRKNOW"""
    while True:
        if pc == 19035:  # 314: CAE ESTROKER
            nxt = 19036
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(778)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19036:  # 315: TS STROKER
            nxt = 19037
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(908), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19038
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19037:  # 316: CAF NEGONE
            nxt = 19038
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(4046)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19038:  # 317: TS STRKTTMP
            nxt = 19039
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(968), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19040
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def STRKTCPY_40_omegac(m, pc):
    """Colossus237.TVCEXECUTIVE.STRKTCPY@omegac"""
    while True:
        if pc == 19039:  # 319: INCR TVCEXPHS
            nxt = 19040
            try:
                m.charge(2)
                m.write16(m.addr(945), ones.add16(m.read16(m.addr(945)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TVCEXFIN(m, pc):
    """Colossus237.TVCEXECUTIVE.TVCEXFIN"""
    while True:
        if pc == 19042:  # 325: CAF ZERO
            nxt = 19043
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19043:  # 326: TS TVCEXPHS
            nxt = 19044
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(945), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19045
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19044:  # 328: TCF TASKOVER
            nxt = 19045
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2699))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def S40_2e_15(m, pc):
    """Colossus237.TVCEXECUTIVE.S40·15"""
    while True:
        if pc == 19045:  # 334: CAE IXX
            nxt = 19046
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(824)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19046:  # 335: EXTEND
            nxt = 19047
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19047:  # 336: MP 2PI/M
            nxt = 19048
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(1652)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19048:  # 337: DDOUBL
            nxt = 19049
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
        if pc == 19049:  # 338: DDOUBL
            nxt = 19050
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
        if pc == 19050:  # 339: DDOUBL
            nxt = 19051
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
        if pc == 19051:  # 340: TS 1/CONACC
            nxt = 19052
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(936), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19053
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19052:  # 342: CAE KTLX/I
            nxt = 19053
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(934)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19053:  # 343: EXTEND
            nxt = 19054
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19054:  # 344: MP IAVG/TLX
            nxt = 19055
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(826)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19055:  # 345: DDOUBL
            nxt = 19056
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
        if pc == 19056:  # 346: DDOUBL
            nxt = 19057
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
        if pc == 19057:  # 347: DDOUBL
            nxt = 19058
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
        if pc == 19058:  # 348: TS VARK
            nxt = 19059
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(937), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19060
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19059:  # 350: TC Q
            nxt = 19060
            try:
                m.charge(1)
                t_e = m.addr(2)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1652)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DURATION(m, pc):
    """Colossus237.TVCROLLDAP.DURATION"""
    while True:
        if pc == 19153:  # 212: CA ROLLFIRE
            nxt = 19154
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(905)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19154:  # 213: EXTEND
            nxt = 19155
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19155:  # 214: BZF +2
            nxt = 19156
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1749))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19156:  # 215: TCF ROLLOGIC
            nxt = 19157
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1755))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19157:  # 217: CAE TEMREG
            nxt = 19158
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(907)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19158:  # 218: EXTEND
            nxt = 19159
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19159:  # 219: BZF ROLLOGIC
            nxt = 19160
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1755))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19160:  # 221: CAF ZERO
            nxt = 19161
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19161:  # 222: TS TEMREG
            nxt = 19162
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(907), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19163
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ROLLOGIC(m, pc):
    """Colossus237.TVCROLLDAP.ROLLOGIC"""
    while True:
        if pc == 19163:  # 226: CS OGARATE
            nxt = 19164
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(859))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19164:  # 227: EXTEND
            nxt = 19165
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19165:  # 228: MP 1/CONACC
            nxt = 19166
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(936)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19166:  # 229: EXTEND
            nxt = 19167
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19167:  # 230: MP OGARATE
            nxt = 19168
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(859)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19168:  # 231: AD DB
            nxt = 19169
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2002))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19169:  # 232: TS TEMREG
            nxt = 19170
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(907), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19171
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19170:  # 235: CA OGARATE
            nxt = 19171
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(859)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19171:  # 236: EXTEND
            nxt = 19172
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19172:  # 237: BZMF +3
            nxt = 19173
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1767))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19173:  # 238: CA BIT1
            nxt = 19174
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19174:  # 239: TCF +2
            nxt = 19175
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1768))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19175:  # 240: CS BIT1
            nxt = 19176
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19176:  # 241: TS SGNRT
            nxt = 19177
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(958), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19178
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19177:  # 244: EXTEND
            nxt = 19178
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19178:  # 245: MP TEMREG
            nxt = 19179
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(907)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19179:  # 247: CS L
            nxt = 19180
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(1))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19180:  # 248: AD OGA
            nxt = 19181
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(956))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DELOGAC(m, pc):
    """Colossus237.TVCROLLDAP.DELOGAC"""
    while True:
        if pc == 19181:  # 249: TS DELOGA
            nxt = 19182
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(959), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19183
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19182:  # 251: EXTEND
            nxt = 19183
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19183:  # 252: BZMF +3
            nxt = 19184
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1778))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19184:  # 253: CAF PRIO30
            nxt = 19185
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2297)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19185:  # 254: TCF +2
            nxt = 19186
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1779))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19186:  # 255: CAF BIT15
            nxt = 19187
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2492)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19187:  # 256: TS I
            nxt = 19188
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(960), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19189
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19188:  # 258: INDEX I
            nxt = 19189
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(960))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19189:  # 259: RAW 0 SGNRT
            nxt = 19190
            try:
                t_r = m.reword(958, 0, 'tc')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19189)
                    raise _Out
                m.charge(1)
                m.write16(2, 1782)
                nxt = m.jump(m.addr(958))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19190:  # 260: COM
            nxt = 19191
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19191:  # 261: EXTEND
            nxt = 19192
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        return pc

def REG1TST(m, pc):
    """Colossus237.TVCROLLDAP.REG1TST"""
    while True:
        if pc == 19192:  # 262: BZMF ROLLON
            nxt = 19193
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1825))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19193:  # 265: INDEX I
            nxt = 19194
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(960))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19194:  # 266: RAW 0 OGARATE
            nxt = 19195
            try:
                t_r = m.reword(859, 0, 'tc')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19194)
                    raise _Out
                m.charge(1)
                m.write16(2, 1787)
                nxt = m.jump(m.addr(859))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19195:  # 267: TS IOGARATE
            nxt = 19196
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(961), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19197
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19196:  # 268: AD MAXLIM
            nxt = 19197
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2008))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19197:  # 269: EXTEND
            nxt = 19198
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        return pc

def REG3TST(m, pc):
    """Colossus237.TVCROLLDAP.REG3TST"""
    while True:
        if pc == 19198:  # 270: BZMF RATELIM
            nxt = 19199
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1872))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19199:  # 274: CA OGARATE
            nxt = 19200
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(859)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19200:  # 275: EXTEND
            nxt = 19201
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19201:  # 276: MP BIT14
            nxt = 19202
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2493)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19202:  # 277: TS TEMREG
            nxt = 19203
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(907), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19204
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19203:  # 278: CA OGA
            nxt = 19204
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(956)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19204:  # 279: EXTEND
            nxt = 19205
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19205:  # 280: MP -SLOPE
            nxt = 19206
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2003)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19206:  # 281: DDOUBL
            nxt = 19207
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
        if pc == 19207:  # 282: DDOUBL
            nxt = 19208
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
        if pc == 19208:  # 283: DDOUBL
            nxt = 19209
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
        if pc == 19209:  # 284: AD TEMREG
            nxt = 19210
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(907))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19210:  # 286: INDEX I
            nxt = 19211
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(960))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19211:  # 287: RAW 0 A
            nxt = 19212
            try:
                t_r = m.reword(0, 0, 'tc')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19211)
                    raise _Out
                m.charge(1)
                t_e = m.addr(0)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1804)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19212:  # 288: COM
            nxt = 19213
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19213:  # 289: AD INTERCEP
            nxt = 19214
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2005))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19214:  # 290: COM
            nxt = 19215
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19215:  # 291: EXTEND
            nxt = 19216
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        return pc

def REGION6(m, pc):
    """Colossus237.TVCROLLDAP.REGION6"""
    while True:
        if pc == 19228:  # 317: CAE OGA
            nxt = 19229
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(956)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19229:  # 318: TS DELOGA
            nxt = 19230
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(959), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19231
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19230:  # 319: CA OGARATE
            nxt = 19231
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(859)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19231:  # 320: TS DELOGART
            nxt = 19232
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(957), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19233
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19232:  # 321: TCF ONROLL
            nxt = 19233
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1832))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ROLLON(m, pc):
    """Colossus237.TVCROLLDAP.ROLLON"""
    while True:
        if pc == 19233:  # 327: INDEX I
            nxt = 19234
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(960))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19234:  # 328: RAW 0 DB
            nxt = 19235
            try:
                t_r = m.reword(2002, 0, 'tc')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19234)
                    raise _Out
                m.charge(1)
                m.write16(2, 1827)
                nxt = m.jump(m.addr(2002))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19235:  # 329: ADS DELOGA
            nxt = 19236
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(959)))
                m.write16(0, t_s)
                m.write16(m.addr(959), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19236:  # 331: CS LMCRATE
            nxt = 19237
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2004))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19237:  # 332: INDEX I
            nxt = 19238
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(960))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19238:  # 333: RAW 0 A
            nxt = 19239
            try:
                t_r = m.reword(0, 0, 'tc')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19238)
                    raise _Out
                m.charge(1)
                t_e = m.addr(0)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1831)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19239:  # 334: TS DELOGART
            nxt = 19240
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(957), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19241
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ONROLL(m, pc):
    """Colossus237.TVCROLLDAP.ONROLL"""
    while True:
        if pc == 19240:  # 337: EXTEND
            nxt = 19241
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19241:  # 338: MP 1/CONACC
            nxt = 19242
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(936)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19242:  # 339: DOUBLE
            nxt = 19243
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19243:  # 340: EXTEND
            nxt = 19244
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19244:  # 341: MP -SLOPE
            nxt = 19245
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2003)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19245:  # 342: TS TEMREG
            nxt = 19246
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(907), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19247
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19246:  # 343: EXTEND
            nxt = 19247
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19247:  # 344: MP DELOGART
            nxt = 19248
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(957)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19248:  # 345: TS DELOGART
            nxt = 19249
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(957), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19250
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19249:  # 346: CS BIT11
            nxt = 19250
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2496))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19250:  # 347: INDEX I
            nxt = 19251
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(960))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19251:  # 349: RAW 0 A
            nxt = 19252
            try:
                t_r = m.reword(0, 0, 'tc')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19251)
                    raise _Out
                m.charge(1)
                t_e = m.addr(0)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1844)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def RATEDEN(m, pc):
    """Colossus237.TVCROLLDAP.RATEDEN"""
    while True:
        if pc == 19252:  # 350: ADS TEMREG
            nxt = 19253
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(907)))
                m.write16(0, t_s)
                m.write16(m.addr(907), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19253:  # 352: INDEX I
            nxt = 19254
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(960))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19254:  # 353: RAW 0 DELOGA
            nxt = 19255
            try:
                t_r = m.reword(959, 0, 'tc')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19254)
                    raise _Out
                m.charge(1)
                m.write16(2, 1847)
                nxt = m.jump(m.addr(959))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19255:  # 354: COM
            nxt = 19256
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19256:  # 355: AD DB
            nxt = 19257
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2002))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19257:  # 356: COM
            nxt = 19258
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19258:  # 357: EXTEND
            nxt = 19259
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19259:  # 358: MP -SLOPE
            nxt = 19260
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2003)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19260:  # 359: ADS DELOGART
            nxt = 19261
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(957)))
                m.write16(0, t_s)
                m.write16(m.addr(957), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19261:  # 360: CA LMCRATE
            nxt = 19262
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2004)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19262:  # 361: EXTEND
            nxt = 19263
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19263:  # 362: MP BIT11
            nxt = 19264
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2496)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ROLLSET(m, pc):
    """Colossus237.TVCROLLDAP.ROLLSET"""
    while True:
        if pc == 19283:  # 389: TS TEMREG
            nxt = 19284
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(907), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19285
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19284:  # 390: EXTEND
            nxt = 19285
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19285:  # 391: SU OGARATE
            nxt = 19286
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), ones.neg16(m.read16(m.addr(859)))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19286:  # 392: TS A
            nxt = 19287
            try:
                m.charge(2)
                t_e = m.addr(0)
                if nat.eq(t_e, 0):
                    if ones.overflow(m.read16(0)):
                        nxt = 19288
                        raise _Out
                else:
                    t_a = m.read16(0)
                    t_ov = ones.overflow(t_a)
                    m.write16(t_e, t_a)
                    if t_ov:
                        m.write16(0, ones.plus_one16(t_ov))
                        nxt = 19288
                        raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19287:  # 393: TS TEMREG
            nxt = 19288
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(907), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19289
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19288:  # 394: EXTEND
            nxt = 19289
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19289:  # 395: MP T6SCALE
            nxt = 19290
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(4021)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19290:  # 396: EXTEND
            nxt = 19291
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19291:  # 397: MP 1/CONACC
            nxt = 19292
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(936)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19292:  # 398: DDOUBL
            nxt = 19293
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
        if pc == 19293:  # 400: TS TEMREG
            nxt = 19294
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(907), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19295
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19294:  # 401: DDOUBL
            nxt = 19295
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
        if pc == 19295:  # 402: TS A
            nxt = 19296
            try:
                m.charge(2)
                t_e = m.addr(0)
                if nat.eq(t_e, 0):
                    if ones.overflow(m.read16(0)):
                        nxt = 19297
                        raise _Out
                else:
                    t_a = m.read16(0)
                    t_ov = ones.overflow(t_a)
                    m.write16(t_e, t_a)
                    if t_ov:
                        m.write16(0, ones.plus_one16(t_ov))
                        nxt = 19297
                        raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19296:  # 403: TS TEMREG
            nxt = 19297
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(907), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19298
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19297:  # 404: EXTEND
            nxt = 19298
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19298:  # 405: BZF NOROLL
            nxt = 19299
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1941))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19299:  # 408: CAE TEMREG
            nxt = 19300
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(907)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19300:  # 409: EXTEND
            nxt = 19301
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19301:  # 410: MP ROLLFIRE
            nxt = 19302
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(905)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19302:  # 411: CCS A
            nxt = 19303
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 19306
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 19305
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 19304
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19303:  # 412: TCF MOREROLL
            nxt = 19304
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
        if pc == 19304:  # 413: TCF NEWROLL
            nxt = 19305
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1902))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19305:  # 414: TCF NOROLL
            nxt = 19306
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1941))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19306:  # 415: TCF NEWROLL
            nxt = 19307
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1902))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def MOREROLL(m, pc):
    """Colossus237.TVCROLLDAP.MOREROLL"""
    while True:
        if pc == 19307:  # 418: CAF ZERO
            nxt = 19308
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19308:  # 419: TS I
            nxt = 19309
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(960), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19310
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19309:  # 420: TCF MAXTFIRE
            nxt = 19310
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
        return pc

def MAXTST(m, pc):
    """Colossus237.TVCROLLDAP.MAXTST"""
    while True:
        if pc == 19323:  # 438: BZF NOMXFIRE
            nxt = 19324
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1921))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19324:  # 440: CCS A
            nxt = 19325
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 19328
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 19327
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 19326
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19325:  # 441: CAF TMAXFIRE
            nxt = 19326
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2010)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19326:  # 442: TCF +2
            nxt = 19327
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1920))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19327:  # 443: CS TMAXFIRE
            nxt = 19328
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2010))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19328:  # 444: TS TEMREG
            nxt = 19329
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(907), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19330
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NOMXFIRE(m, pc):
    """Colossus237.TVCROLLDAP.NOMXFIRE"""
    while True:
        if pc == 19329:  # 447: CCS TEMREG
            nxt = 19330
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(907)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 19333
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 19332
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 19331
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19330:  # 448: CA POSMAX
            nxt = 19331
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2490)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19331:  # 449: TCF +2
            nxt = 19332
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1925))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19332:  # 451: CA NEGMAX
            nxt = 19333
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2492)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19333:  # 452: TS ROLLFIRE
            nxt = 19334
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(905), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19335
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19334:  # 454: COM
            nxt = 19335
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19335:  # 455: EXTEND
            nxt = 19336
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19336:  # 456: BZMF +3
            nxt = 19337
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1931))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19337:  # 457: CS TEMREG
            nxt = 19338
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(907))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19338:  # 458: TS TEMREG
            nxt = 19339
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(907), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19340
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NOROLL(m, pc):
    """Colossus237.TVCROLLDAP.NOROLL"""
    while True:
        if pc == 19349:  # 472: CS ZERO
            nxt = 19350
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2508))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19350:  # 473: TS ROLLFIRE
            nxt = 19351
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(905), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19352
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19351:  # 474: TS TEMREG
            nxt = 19352
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(907), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19353
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NO_2e_13_2d_15(m, pc):
    """Colossus237.TVCROLLDAP.NO·13-15"""
    while True:
        if pc == 19369:  # 498: CS BIT1
            nxt = 19370
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19370:  # 499: MASK ROLLWORD
            nxt = 19371
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(906))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19371:  # 500: TS ROLLWORD
            nxt = 19372
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(906), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19373
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19372:  # 502: CAF +ROLL2
            nxt = 19373
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2522)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19373:  # 503: EXTEND
            nxt = 19374
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19374:  # 504: WRITE CHAN6
            nxt = 19375
            try:
                m.charge(2)
                m.chan_write(m.addr(6), m.read16(0))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19375:  # 505: TCF T6ENABL
            nxt = 19376
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1990))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NO_2e_9_2d_11(m, pc):
    """Colossus237.TVCROLLDAP.NO·9-11"""
    while True:
        if pc == 19376:  # 507: CAF BIT1
            nxt = 19377
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19377:  # 508: ADS ROLLWORD
            nxt = 19378
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(906)))
                m.write16(0, t_s)
                m.write16(m.addr(906), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19378:  # 509: CAF +ROLL1
            nxt = 19379
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2509)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19379:  # 510: EXTEND
            nxt = 19380
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19380:  # 511: WRITE CHAN6
            nxt = 19381
            try:
                m.charge(2)
                m.chan_write(m.addr(6), m.read16(0))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19381:  # 512: TCF T6ENABL
            nxt = 19382
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1990))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NO_2e_16_2d_14(m, pc):
    """Colossus237.TVCROLLDAP.NO·16-14"""
    while True:
        if pc == 19386:  # 519: CS BIT2
            nxt = 19387
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2505))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19387:  # 520: MASK ROLLWORD
            nxt = 19388
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(906))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19388:  # 521: TS ROLLWORD
            nxt = 19389
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(906), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19390
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19389:  # 522: CAF -ROLL2
            nxt = 19390
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2011)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19390:  # 523: EXTEND
            nxt = 19391
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19391:  # 524: WRITE CHAN6
            nxt = 19392
            try:
                m.charge(2)
                m.chan_write(m.addr(6), m.read16(0))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19392:  # 525: TCF T6ENABL
            nxt = 19393
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1990))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NO_2e_12_2d_10(m, pc):
    """Colossus237.TVCROLLDAP.NO·12-10"""
    while True:
        if pc == 19393:  # 527: CAF BIT2
            nxt = 19394
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2505)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19394:  # 528: ADS ROLLWORD
            nxt = 19395
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(906)))
                m.write16(0, t_s)
                m.write16(m.addr(906), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19395:  # 529: CAF -ROLL1
            nxt = 19396
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2303)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19396:  # 530: EXTEND
            nxt = 19397
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19397:  # 531: WRITE CHAN6
            nxt = 19398
            try:
                m.charge(2)
                m.chan_write(m.addr(6), m.read16(0))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def MRCLEAN_40_v97vcntr(m, pc):
    """Colossus237.TVCINITIALIZE.MRCLEAN@v97vcntr"""
    while True:
        if pc == 19487:  # 60: TS CNTR
            nxt = 19488
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(807), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19489
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def MRCLEAN_40_omegac(m, pc):
    """Colossus237.TVCINITIALIZE.MRCLEAN@omegac"""
    while True:
        if pc == 19491:  # 64: DXCH OMEGAYC
            nxt = 19492
            try:
                t_r = m.reword(22360, 0, 'dxch')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19491)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(855))
                t_l = m.read16(nat.add(m.addr(855), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(855), t_a)
                m.write16(nat.add(m.addr(855), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TVCINIT1(m, pc):
    """Colossus237.TVCINITIALIZE.TVCINIT1"""
    while True:
        if pc == 19500:  # 75: LXCH BANKRUPT
            nxt = 19501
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
        if pc == 19501:  # 76: EXTEND
            nxt = 19502
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19502:  # 77: QXCH QRUPT
            nxt = 19503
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
        if pc == 19503:  # 79: TC IBNKCALL
            nxt = 19504
            try:
                m.charge(1)
                m.write16(2, 1072)
                nxt = m.jump(m.addr(2459))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19505:  # 82: CAF MDOTLO
            nxt = 19506
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1048)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19506:  # 83: EXTEND
            nxt = 19507
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19507:  # 84: MP ONETHOU
            nxt = 19508
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(1160)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19508:  # 85: TS TENMDOT
            nxt = 19509
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(935), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19510
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19509:  # 86: COM
            nxt = 19510
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19510:  # 87: AD CSMMASS
            nxt = 19511
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(828))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19511:  # 88: TS MASSTMP
            nxt = 19512
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(946), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19513
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19512:  # 90: CAE DAPDATR1
            nxt = 19513
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(822)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19513:  # 91: MASK BIT14
            nxt = 19514
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2493))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19514:  # 92: CCS A
            nxt = 19515
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 19518
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 19517
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 19516
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19515:  # 93: CAF BIT1
            nxt = 19516
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19516:  # 94: TS CNTR
            nxt = 19517
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(807), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19518
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19517:  # 96: INDEX CNTR
            nxt = 19518
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(807))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19518:  # 97: CAE EKTLX/I
            nxt = 19519
            try:
                t_r = m.reword(13070, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19518)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(782)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19519:  # 98: TS KTLX/I
            nxt = 19520
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(934), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19521
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19520:  # 100: TC IBNKCALL
            nxt = 19521
            try:
                m.charge(1)
                m.write16(2, 1089)
                nxt = m.jump(m.addr(2459))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TVCINIT2_40_omegac(m, pc):
    """Colossus237.TVCINITIALIZE.TVCINIT2@omegac"""
    while True:
        if pc == 19527:  # 108: TS KPRIMEDT
            nxt = 19528
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(932), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19529
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19531:  # 113: TS T5TVCDT
            nxt = 19532
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(925), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19533
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19540:  # 124: DXCH KPRIMEDT
            nxt = 19541
            try:
                m.charge(3)
                t_h = m.read16(m.addr(932))
                t_l = m.read16(nat.add(m.addr(932), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(932), t_a)
                m.write16(nat.add(m.addr(932), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19543:  # 128: TS REPFRAC
            nxt = 19544
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(938), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19545
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19547:  # 134: TS VCNTR
            nxt = 19548
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(939), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19549
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TVCINIT2_40_v97vcntr(m, pc):
    """Colossus237.TVCINITIALIZE.TVCINIT2@v97vcntr"""
    while True:
        if pc == 19548:  # 135: TS V97VCNTR
            nxt = 19549
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(804), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19550
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19556:  # 144: TS CNTR
            nxt = 19557
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(807), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19558
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TVCINIT3(m, pc):
    """Colossus237.TVCINITIALIZE.TVCINIT3"""
    while True:
        if pc == 19557:  # 147: CAE PACTOFF
            nxt = 19558
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(789)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19558:  # 148: TS PDELOFF
            nxt = 19559
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(917), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19560
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19559:  # 149: TS PCMD
            nxt = 19560
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(921), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19561
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19560:  # 150: TS DELPBAR
            nxt = 19561
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(913), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19562
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19561:  # 152: CAE YACTOFF
            nxt = 19562
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(790)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19562:  # 153: TS YDELOFF
            nxt = 19563
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(919), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19564
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19563:  # 154: TS YCMD
            nxt = 19564
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(922), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19565
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19564:  # 155: TS DELYBAR
            nxt = 19565
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(915), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19566
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TVCINIT4_40_omegac(m, pc):
    """Colossus237.TVCINITIALIZE.TVCINIT4@omegac"""
    while True:
        if pc == 19571:  # 164: TS TVCPHASE
            nxt = 19572
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(940), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19573
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TVCINIT4_40_oganow(m, pc):
    """Colossus237.TVCINITIALIZE.TVCINIT4@oganow"""
    while True:
        if pc == 19573:  # 168: TS OGANOW
            nxt = 19574
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(954), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19575
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TABPCOM(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.TABPCOM"""
    while True:
        if pc == 19915:  # 122: INDEX XNDX1
            nxt = 19916
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(843))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19916:  # 123: CA XLNNDX
            nxt = 19917
            try:
                t_r = m.reword(13767, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19916)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1479)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19917:  # 124: AD PINDEX
            nxt = 19918
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(848))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19918:  # 125: INDEX A
            nxt = 19919
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19919:  # 126: CA PYTABLE
            nxt = 19920
            try:
                t_r = m.reword(13795, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19919)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1507)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19920:  # 127: MASK PJETS
            nxt = 19921
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(1522))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19921:  # 128: TS PWORD1
            nxt = 19922
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(811), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19923
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19922:  # 129: EXTEND
            nxt = 19923
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19923:  # 130: MP BIT7
            nxt = 19924
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2500)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19924:  # 131: TS NPJETS
            nxt = 19925
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(851), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19926
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TABYCOM(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.TABYCOM"""
    while True:
        if pc == 19956:  # 184: INDEX XNDX2
            nxt = 19957
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(844))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19957:  # 185: CA XLNNDX
            nxt = 19958
            try:
                t_r = m.reword(13767, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19957)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1479)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19958:  # 186: AD YINDEX
            nxt = 19959
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(849))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19959:  # 187: INDEX A
            nxt = 19960
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19960:  # 188: CA PYTABLE
            nxt = 19961
            try:
                t_r = m.reword(13795, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19960)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1507)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19961:  # 189: MASK YJETS
            nxt = 19962
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(1523))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19962:  # 190: TS YWORD1
            nxt = 19963
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(813), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19964
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19963:  # 191: EXTEND
            nxt = 19964
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19964:  # 192: MP BIT5
            nxt = 19965
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2502)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19965:  # 193: TS NYJETS
            nxt = 19966
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(852), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19967
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TABRZCMD(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.TABRZCMD"""
    while True:
        if pc == 20040:  # 299: AD RINDEX
            nxt = 20041
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(847))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20041:  # 300: INDEX A
            nxt = 20042
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20042:  # 301: CA RTABLE
            nxt = 20043
            try:
                t_r = m.reword(13935, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 20042)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1647)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20043:  # 302: MASK BDRJETS
            nxt = 20044
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(1663))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20044:  # 303: TS RWORD1
            nxt = 20045
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(809), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20046
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def BDRACZ(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.BDRACZ"""
    while True:
        if pc == 20065:  # 326: CA T5TEMP
            nxt = 20066
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(834)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20066:  # 327: TS RWORD1
            nxt = 20067
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(809), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20068
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20067:  # 328: TCF ROLLTIME
            nxt = 20068
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1747))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PTAUPOS(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.PTAUPOS"""
    while True:
        if pc == 20115:  # 465: CA TAU1
            nxt = 20116
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(882)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20116:  # 466: EXTEND
            nxt = 20117
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20117:  # 467: INDEX NPJETS
            nxt = 20118
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(851))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20118:  # 468: MP NJET
            nxt = 20119
            try:
                t_r = m.reword(30466, 1, 'mp')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 20118)
                    raise _Out
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(1794)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20119:  # 469: TS BLAST1
            nxt = 20120
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(817), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20121
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20120:  # 470: AD =-.1SEC
            nxt = 20121
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1757))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20121:  # 471: EXTEND
            nxt = 20122
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20122:  # 472: BZMF AD14MSP
            nxt = 20123
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1699))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20123:  # 473: INDEX NPJETS
            nxt = 20124
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(851))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20124:  # 474: CA DFTMAX
            nxt = 20125
            try:
                t_r = m.reword(14046, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 20124)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1758)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20125:  # 475: TS DFT1
            nxt = 20126
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(872), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20127
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20126:  # 476: COM
            nxt = 20127
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20127:  # 477: ADS TAU1
            nxt = 20128
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(882)))
                m.write16(0, t_s)
                m.write16(m.addr(882), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20128:  # 478: CAF =+.1SEC
            nxt = 20129
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1759)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20129:  # 479: TS BLAST1
            nxt = 20130
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(817), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20131
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20130:  # 480: TCF ASMBLWP
            nxt = 20131
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1798))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def AD14MSP(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.AD14MSP"""
    while True:
        if pc == 20131:  # 482: CS BLAST1
            nxt = 20132
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(817))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20132:  # 483: AD =14MS
            nxt = 20133
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1762))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20133:  # 484: EXTEND
            nxt = 20134
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20134:  # 485: BZMF PBLASTOK
            nxt = 20135
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1705))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20135:  # 486: CAF =14MS
            nxt = 20136
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1762)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20136:  # 488: TS BLAST1
            nxt = 20137
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(817), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20138
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def YTAUPOS(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.YTAUPOS"""
    while True:
        if pc == 20151:  # 508: CA TAU2
            nxt = 20152
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(883)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20152:  # 509: EXTEND
            nxt = 20153
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20153:  # 510: INDEX NYJETS
            nxt = 20154
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(852))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20154:  # 511: MP NJET
            nxt = 20155
            try:
                t_r = m.reword(30466, 1, 'mp')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 20154)
                    raise _Out
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(1794)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20155:  # 512: TS BLAST2
            nxt = 20156
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(819), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20157
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20156:  # 513: AD =-.1SEC
            nxt = 20157
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1757))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20157:  # 514: EXTEND
            nxt = 20158
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20158:  # 515: BZMF AD14MSY
            nxt = 20159
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1735))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20159:  # 516: INDEX NYJETS
            nxt = 20160
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(852))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20160:  # 517: CA DFTMAX
            nxt = 20161
            try:
                t_r = m.reword(14046, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 20160)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1758)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20161:  # 518: TS DFT2
            nxt = 20162
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(873), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20163
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20162:  # 519: COM
            nxt = 20163
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20163:  # 520: ADS TAU2
            nxt = 20164
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(883)))
                m.write16(0, t_s)
                m.write16(m.addr(883), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20164:  # 521: CAF =+.1SEC
            nxt = 20165
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1759)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20165:  # 522: TS BLAST2
            nxt = 20166
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(819), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20167
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20166:  # 523: TCF ASMBLWY
            nxt = 20167
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1898))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def AD14MSY(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.AD14MSY"""
    while True:
        if pc == 20167:  # 525: CS BLAST2
            nxt = 20168
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(819))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20168:  # 526: AD =14MS
            nxt = 20169
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1762))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20169:  # 527: EXTEND
            nxt = 20170
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20170:  # 528: BZMF YBLASTOK
            nxt = 20171
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1741))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20171:  # 529: CAF =14MS
            nxt = 20172
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1762)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20172:  # 530: TS BLAST2
            nxt = 20173
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(819), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20174
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def RBLAST(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.RBLAST"""
    while True:
        if pc == 20195:  # 559: CA TAU
            nxt = 20196
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(881)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20196:  # 560: EXTEND
            nxt = 20197
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20197:  # 561: INDEX NRJETS
            nxt = 20198
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(850))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20198:  # 562: MP NJET
            nxt = 20199
            try:
                t_r = m.reword(30466, 1, 'mp')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 20198)
                    raise _Out
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(1794)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20199:  # 563: TS BLAST
            nxt = 20200
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(815), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20201
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20200:  # 565: AD =-.1SEC
            nxt = 20201
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1757))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20201:  # 566: EXTEND
            nxt = 20202
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20202:  # 567: BZMF AD14MSR
            nxt = 20203
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1779))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20203:  # 568: INDEX NRJETS
            nxt = 20204
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(850))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20204:  # 569: CA DFTMAX
            nxt = 20205
            try:
                t_r = m.reword(14046, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 20204)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1758)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20205:  # 570: TS DFT
            nxt = 20206
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(871), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20207
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20206:  # 571: COM
            nxt = 20207
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20207:  # 572: ADS TAU
            nxt = 20208
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(881)))
                m.write16(0, t_s)
                m.write16(m.addr(881), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20208:  # 573: CAF =+.1SEC
            nxt = 20209
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1759)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20209:  # 574: TS BLAST
            nxt = 20210
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(815), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20211
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20210:  # 575: TCF ASMBLWR
            nxt = 20211
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1814))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def AD14MSR(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.AD14MSR"""
    while True:
        if pc == 20211:  # 577: CS BLAST
            nxt = 20212
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(815))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20212:  # 578: AD =14MS
            nxt = 20213
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1762))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20213:  # 579: EXTEND
            nxt = 20214
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20214:  # 580: BZMF RBLASTOK
            nxt = 20215
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1785))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20215:  # 581: CAF =14MS
            nxt = 20216
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1762)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20216:  # 582: TS BLAST
            nxt = 20217
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(815), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20218
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def FPX2(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.FPX2"""
    while True:
        if pc == 20237:  # 613: CA PYTABLE
            nxt = 20238
            try:
                t_r = m.reword(13795, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 20237)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1507)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20238:  # 614: MASK PJETS
            nxt = 20239
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(1522))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20239:  # 615: TS PWORD2
            nxt = 20240
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(812), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20241
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20240:  # 616: TCF YAWTIME
            nxt = 20241
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1711))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PBYPASS(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.PBYPASS"""
    while True:
        if pc == 20241:  # 618: CA PWORD1
            nxt = 20242
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(811)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20242:  # 619: TS PWORD2
            nxt = 20243
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(812), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20244
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20243:  # 620: CAF ZERO
            nxt = 20244
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20244:  # 621: TS BLAST1
            nxt = 20245
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(817), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20246
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20245:  # 622: TCF YAWTIME
            nxt = 20246
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1711))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NO2Y(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.NO2Y"""
    while True:
        if pc == 20248:  # 629: CAF ZERO
            nxt = 20249
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20249:  # 630: TS RWORD2
            nxt = 20250
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(810), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20251
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20250:  # 631: CCS ZNDX
            nxt = 20251
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(846)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 20254
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 20253
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 20252
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20251:  # 632: TCF ACBD2Z
            nxt = 20252
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1858))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NO2Z(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.NO2Z"""
    while True:
        if pc == 20252:  # 633: CAF ZERO
            nxt = 20253
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20253:  # 634: ADS RWORD2
            nxt = 20254
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(810)))
                m.write16(0, t_s)
                m.write16(m.addr(810), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20254:  # 635: TCF PITCHTIM
            nxt = 20255
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1675))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def AC2Y(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.AC2Y"""
    while True:
        if pc == 20269:  # 653: CCS RACFAIL
            nxt = 20270
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(918)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 20273
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 20272
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 20271
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20270:  # 654: CAF THREE
            nxt = 20271
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(3212)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20271:  # 655: TCF +2
            nxt = 20272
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
        if pc == 20272:  # 656: CAF SIX
            nxt = 20273
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(3209)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20273:  # 657: INDEX YNDX
            nxt = 20274
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(845))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20274:  # 658: AD XLN1NDX
            nxt = 20275
            try:
                t_r = m.reword(26128, 0, 'ad')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 20274)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1552))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20275:  # 659: INDEX A
            nxt = 20276
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20276:  # 660: CA YZTABLE
            nxt = 20277
            try:
                t_r = m.reword(13952, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 20276)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1664)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20277:  # 661: MASK ACYJETS
            nxt = 20278
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(1674))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20278:  # 662: TS RWORD2
            nxt = 20279
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(810), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20280
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20279:  # 663: EXTEND
            nxt = 20280
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20280:  # 664: MP BIT4
            nxt = 20281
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
        if pc == 20281:  # 665: AD =-2
            nxt = 20282
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(4045))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20282:  # 666: TS NRJETS
            nxt = 20283
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(850), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20284
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20283:  # 667: CS BLAST
            nxt = 20284
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(815))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20284:  # 668: AD =+.1SEC
            nxt = 20285
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1759))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20285:  # 669: EXTEND
            nxt = 20286
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20286:  # 670: MP NRJETS
            nxt = 20287
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(850)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20287:  # 671: CA L
            nxt = 20288
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20288:  # 672: ADS DFT
            nxt = 20289
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(871)))
                m.write16(0, t_s)
                m.write16(m.addr(871), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20289:  # 673: TCF NO2Y +2
            nxt = 20290
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1818))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ACBD2Z(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.ACBD2Z"""
    while True:
        if pc == 20290:  # 676: CCS ACORBD
            nxt = 20291
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(920)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 20294
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 20293
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 20292
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20291:  # 677: TCF BDF2Z
            nxt = 20292
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1883))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20292:  # 678: TCF BDF2Z
            nxt = 20293
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1883))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20293:  # 679: TCF +1
            nxt = 20294
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1862))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20294:  # 680: CCS RBDFAIL
            nxt = 20295
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(919)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 20298
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 20297
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 20296
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20295:  # 681: CAF THREE
            nxt = 20296
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(3212)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20296:  # 682: TCF +2
            nxt = 20297
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1866))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20297:  # 683: CAF SIX
            nxt = 20298
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(3209)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20298:  # 684: INDEX ZNDX
            nxt = 20299
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(846))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20299:  # 685: AD XLN1NDX
            nxt = 20300
            try:
                t_r = m.reword(26128, 0, 'ad')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 20299)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1552))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20300:  # 686: INDEX A
            nxt = 20301
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20301:  # 687: CA YZTABLE
            nxt = 20302
            try:
                t_r = m.reword(13952, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 20301)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1664)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20302:  # 688: MASK BDZJETS
            nxt = 20303
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(1673))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20303:  # 689: ADS RWORD2
            nxt = 20304
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(810)))
                m.write16(0, t_s)
                m.write16(m.addr(810), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20304:  # 690: EXTEND
            nxt = 20305
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20305:  # 691: MP BIT7
            nxt = 20306
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(2500)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20306:  # 692: AD =-2
            nxt = 20307
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(4045))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20307:  # 693: TS NRJETS
            nxt = 20308
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(850), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20309
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20308:  # 694: CS BLAST
            nxt = 20309
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(815))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20309:  # 695: AD =+.1SEC
            nxt = 20310
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1759))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20310:  # 696: EXTEND
            nxt = 20311
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20311:  # 697: MP NRJETS
            nxt = 20312
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(850)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20312:  # 698: CA L
            nxt = 20313
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20313:  # 699: ADS DFT
            nxt = 20314
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(871)))
                m.write16(0, t_s)
                m.write16(m.addr(871), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20314:  # 700: TCF PITCHTIM
            nxt = 20315
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1675))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def RBYPASS(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.RBYPASS"""
    while True:
        if pc == 20325:  # 713: CA RWORD1
            nxt = 20326
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(809)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20326:  # 714: TS RWORD2
            nxt = 20327
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(810), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20328
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20327:  # 715: CAF ZERO
            nxt = 20328
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20328:  # 716: TS BLAST
            nxt = 20329
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(815), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20330
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20329:  # 717: TCF PITCHTIM
            nxt = 20330
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1675))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def FYX2(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.FYX2"""
    while True:
        if pc == 20337:  # 729: CA PYTABLE
            nxt = 20338
            try:
                t_r = m.reword(13795, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 20337)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1507)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20338:  # 730: MASK YJETS
            nxt = 20339
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(1523))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20339:  # 731: TS YWORD2
            nxt = 20340
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(814), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20341
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20340:  # 732: TCF T6SETUP
            nxt = 20341
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1913))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def YBYPASS(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.YBYPASS"""
    while True:
        if pc == 20341:  # 734: CA YWORD1
            nxt = 20342
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(813)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20342:  # 735: TS YWORD2
            nxt = 20343
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(814), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20344
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20343:  # 736: CAF ZERO
            nxt = 20344
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20344:  # 737: TS BLAST2
            nxt = 20345
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(819), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20346
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def T6SETUP(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.T6SETUP"""
    while True:
        if pc == 20345:  # 758: CAF ZERO
            nxt = 20346
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20346:  # 759: TS BLAST +1
            nxt = 20347
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(816), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20348
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20347:  # 760: CAF FOUR
            nxt = 20348
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2504)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20348:  # 761: TS BLAST1 +1
            nxt = 20349
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(818), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20350
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20349:  # 762: CAF ELEVEN
            nxt = 20350
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2511)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20350:  # 763: TS BLAST2 +1
            nxt = 20351
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(820), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20352
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20351:  # 765: CS BLAST
            nxt = 20352
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(815))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20352:  # 766: AD BLAST1
            nxt = 20353
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(817))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20353:  # 767: EXTEND
            nxt = 20354
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20354:  # 768: BZMF DXCHT12
            nxt = 20355
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1942))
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

def CALCDT6_40_rword1(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.CALCDT6@rword1"""
    while True:
        if pc == 20360:  # 774: ADS BLAST2
            nxt = 20361
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(819)))
                m.write16(0, t_s)
                m.write16(m.addr(819), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20362:  # 776: ADS BLAST1
            nxt = 20363
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(817)))
                m.write16(0, t_s)
                m.write16(m.addr(817), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ENDJETS_40_rword1(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.ENDJETS@rword1"""
    while True:
        if pc == 20370:  # 784: TS T5PHASE
            nxt = 20371
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(821), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20372
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DXCHT12(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.DXCHT12"""
    while True:
        if pc == 20374:  # 791: DXCH BLAST
            nxt = 20375
            try:
                m.charge(3)
                t_h = m.read16(m.addr(815))
                t_l = m.read16(nat.add(m.addr(815), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(815), t_a)
                m.write16(nat.add(m.addr(815), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20375:  # 792: DXCH BLAST1
            nxt = 20376
            try:
                m.charge(3)
                t_h = m.read16(m.addr(817))
                t_l = m.read16(nat.add(m.addr(817), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(817), t_a)
                m.write16(nat.add(m.addr(817), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20376:  # 793: DXCH BLAST
            nxt = 20377
            try:
                m.charge(3)
                t_h = m.read16(m.addr(815))
                t_l = m.read16(nat.add(m.addr(815), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(815), t_a)
                m.write16(nat.add(m.addr(815), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20377:  # 794: TCF CHECKT23
            nxt = 20378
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
        return pc

def DXCHT23(m, pc):
    """Colossus237.JET_SELECTION_LOGIC.DXCHT23"""
    while True:
        if pc == 20378:  # 796: DXCH BLAST1
            nxt = 20379
            try:
                m.charge(3)
                t_h = m.read16(m.addr(817))
                t_l = m.read16(nat.add(m.addr(817), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(817), t_a)
                m.write16(nat.add(m.addr(817), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20379:  # 797: DXCH BLAST2
            nxt = 20380
            try:
                m.charge(3)
                t_h = m.read16(m.addr(819))
                t_l = m.read16(nat.add(m.addr(819), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(819), t_a)
                m.write16(nat.add(m.addr(819), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20380:  # 798: DXCH BLAST1
            nxt = 20381
            try:
                m.charge(3)
                t_h = m.read16(m.addr(817))
                t_l = m.read16(nat.add(m.addr(817), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(817), t_a)
                m.write16(nat.add(m.addr(817), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20381:  # 799: CS BLAST
            nxt = 20382
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(815))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20382:  # 800: AD BLAST1
            nxt = 20383
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(817))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20383:  # 801: EXTEND
            nxt = 20384
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20384:  # 802: BZMF +2
            nxt = 20385
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1954))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20385:  # 803: TCF CALCDT6
            nxt = 20386
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1927))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20386:  # 804: DXCH BLAST
            nxt = 20387
            try:
                m.charge(3)
                t_h = m.read16(m.addr(815))
                t_l = m.read16(nat.add(m.addr(815), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(815), t_a)
                m.write16(nat.add(m.addr(815), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20387:  # 805: DXCH BLAST1
            nxt = 20388
            try:
                m.charge(3)
                t_h = m.read16(m.addr(817))
                t_l = m.read16(nat.add(m.addr(817), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(817), t_a)
                m.write16(nat.add(m.addr(817), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20388:  # 806: DXCH BLAST
            nxt = 20389
            try:
                m.charge(3)
                t_h = m.read16(m.addr(815))
                t_l = m.read16(nat.add(m.addr(815), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(815), t_a)
                m.write16(nat.add(m.addr(815), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20389:  # 807: TCF CALCDT6
            nxt = 20390
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1927))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def S40_2e_81(m, pc):
    """Colossus237.P40-P47.S40·81"""
    while True:
        if pc == 20480:  # 1668: SET VLOAD
            nxt = 20481
            try:
                m.write16(116, agcmem.cpu_of(20481))
                m.write_raw(2097151, 1069056)
                t_w = m.read16(62)
                t_on = ones.eq(ones.and16(t_w, 256), 256)
                m.write16(62, ones.or16(t_w, 256))
                nxt = 1069056
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1069056:  # 1668: (VLOAD)
            nxt = 1069057
            try:
                m.write16(116, agcmem.cpu_of(20482))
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
        return pc

def RATEZRO(m, pc):
    """Colossus237.P40-P47.RATEZRO"""
    while True:
        if pc == 20483:  # 1671: STORE  OMEGAC
            nxt = 20484
            try:
                m.write16(116, agcmem.cpu_of(20483))
                m.write_raw(2097151, 0)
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
        if pc == 20484:  # 1672: EXIT
            nxt = 20485
            try:
                m.write16(116, agcmem.cpu_of(20484))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 20485
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20485:  # 1673: CAF POSMAX
            nxt = 20486
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2490)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20486:  # 1674: TS CNTR
            nxt = 20487
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(807), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20488
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20487:  # 1676: TC INTPRET
            nxt = 20488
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
        if pc == 20488:  # 1677: CLEAR GOTO
            nxt = 20489
            try:
                m.write16(116, agcmem.cpu_of(20489))
                m.write_raw(2097151, 1069064)
                t_w = m.read16(62)
                t_on = ones.eq(ones.and16(t_w, 1024), 1024)
                m.write16(62, ones.and16(t_w, 64511))
                nxt = 1069064
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1069064:  # 1677: (GOTO)
            nxt = 1069065
            try:
                m.write16(116, agcmem.cpu_of(20490))
                m.write_raw(2097151, 0)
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

def LOTHRUST_40_omegac(m, pc):
    """Colossus237.P40-P47.LOTHRUST@omegac"""
    while True:
        if pc == 20501:  # 1691: STORE  OMEGAC
            nxt = 20502
            try:
                m.write16(116, agcmem.cpu_of(20501))
                m.write_raw(2097151, 0)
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
        if pc == 20504:  # 1695: TS VCNTR
            nxt = 20505
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(939), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20506
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20505:  # 1696: TS VCNTRTMP
            nxt = 20506
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(947), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20507
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20506:  # 1697: TS REPFRAC
            nxt = 20507
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(938), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20508
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def RSTRTST(m, pc):
    """Colossus237.P40-P47.RSTRTST"""
    while True:
        if pc == 20535:  # 2016: CCS CNTR
            nxt = 20536
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(807)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 20539
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 20538
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 20537
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20536:  # 2017: TCF GIMTRIM +2
            nxt = 20537
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1112))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20537:  # 2020: CAE MRKRTMP
            nxt = 20538
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(805)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20538:  # 2021: TS CNTR
            nxt = 20539
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(807), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20540
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20539:  # 2022: EXTEND
            nxt = 20540
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20540:  # 2023: BZMF GIMTRIM
            nxt = 20541
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1110))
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

def GDTSETUP(m, pc):
    """Colossus237.P40-P47.GDTSETUP"""
    while True:
        if pc == 20541:  # 2025: CS ZERO
            nxt = 20542
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2508))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20542:  # 2026: TS CNTR
            nxt = 20543
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(807), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20544
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def GIMDTEST(m, pc):
    """Colossus237.P40-P47.GIMDTEST"""
    while True:
        if pc == 20543:  # 2028: CAF +2ACTDEG
            nxt = 20544
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1124)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20544:  # 2029: TC OUTPUT
            nxt = 20545
            try:
                m.charge(1)
                m.write16(2, 1089)
                nxt = m.jump(m.addr(1099))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20545:  # 2030: CAF -4ACTDEG
            nxt = 20546
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1123)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20546:  # 2031: TC OUTPUT
            nxt = 20547
            try:
                m.charge(1)
                m.write16(2, 1091)
                nxt = m.jump(m.addr(1099))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20547:  # 2032: CAF +2ACTDEG
            nxt = 20548
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1124)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20548:  # 2033: TC OUTPUT
            nxt = 20549
            try:
                m.charge(1)
                m.write16(2, 1093)
                nxt = m.jump(m.addr(1099))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20549:  # 2035: CS CNTR
            nxt = 20550
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(807))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20550:  # 2036: CCS A
            nxt = 20551
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 20554
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 20553
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 20552
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20551:  # 2037: TCF GIMTRIM
            nxt = 20552
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1110))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20552:  # 2038: CS BIT1
            nxt = 20553
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20553:  # 2040: TS CNTR
            nxt = 20554
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(807), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20555
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20554:  # 2041: TCF GIMDTEST
            nxt = 20555
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1087))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PCDUDOTS(m, pc):
    """Colossus237.TVCDAPS.PCDUDOTS"""
    while True:
        if pc == 20705:  # 141: CAE CDUY
            nxt = 20706
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(27)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20706:  # 142: XCH PCDUYPST
            nxt = 20707
            try:
                m.charge(2)
                t_k = m.read16(m.addr(941))
                t_r = m.read16(0)
                m.write16(m.addr(941), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20707:  # 143: EXTEND
            nxt = 20708
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20708:  # 144: MSU PCDUYPST
            nxt = 20709
            try:
                m.charge(2)
                m.write16(0, ones.ext16(ones.msu15(ones.corr15(m.read16(0)), ones.corr15(m.read16(m.addr(941))))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20709:  # 145: TS MCDUYDOT
            nxt = 20710
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(943), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20711
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20710:  # 147: CAE CDUZ
            nxt = 20711
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(28)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20711:  # 148: XCH PCDUZPST
            nxt = 20712
            try:
                m.charge(2)
                t_k = m.read16(m.addr(942))
                t_r = m.read16(0)
                m.write16(m.addr(942), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20712:  # 149: EXTEND
            nxt = 20713
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20713:  # 150: MSU PCDUZPST
            nxt = 20714
            try:
                m.charge(2)
                m.write16(0, ones.ext16(ones.msu15(ones.corr15(m.read16(0)), ones.corr15(m.read16(m.addr(942))))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20714:  # 151: TS MCDUZDOT
            nxt = 20715
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(944), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20716
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PINTEGRL(m, pc):
    """Colossus237.TVCDAPS.PINTEGRL"""
    while True:
        if pc == 20715:  # 153: EXTEND
            nxt = 20716
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20716:  # 154: DCA PERRB
            nxt = 20717
            try:
                m.charge(3)
                t_h = m.read16(m.addr(909))
                t_l = m.read16(nat.add(m.addr(909), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20717:  # 155: DXCH ERRBTMP
            nxt = 20718
            try:
                m.charge(3)
                t_h = m.read16(m.addr(994))
                t_l = m.read16(nat.add(m.addr(994), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(994), t_a)
                m.write16(nat.add(m.addr(994), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20718:  # 157: EXTEND
            nxt = 20719
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20719:  # 158: DCA OMEGAYC
            nxt = 20720
            try:
                m.charge(3)
                t_h = m.read16(m.addr(855))
                t_l = m.read16(nat.add(m.addr(855), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20720:  # 159: DAS ERRBTMP
            nxt = 20721
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(994), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(994)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(994), 1), t_lo)
                m.write16(m.addr(994), t_hi)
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
        if pc == 20721:  # 161: CS COSCDUZ
            nxt = 20722
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(486))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20722:  # 162: EXTEND
            nxt = 20723
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20723:  # 163: MP COSCDUX
            nxt = 20724
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(488)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20724:  # 164: DDOUBL
            nxt = 20725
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
        if pc == 20725:  # 165: EXTEND
            nxt = 20726
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20726:  # 166: MP MCDUYDOT
            nxt = 20727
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
        if pc == 20727:  # 167: DDOUBL
            nxt = 20728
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
        if pc == 20728:  # 168: DXCH OMEGAYB
            nxt = 20729
            try:
                m.charge(3)
                t_h = m.read16(m.addr(861))
                t_l = m.read16(nat.add(m.addr(861), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(861), t_a)
                m.write16(nat.add(m.addr(861), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20729:  # 170: CS MCDUZDOT
            nxt = 20730
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(944))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20730:  # 171: EXTEND
            nxt = 20731
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20731:  # 172: MP SINCDUX
            nxt = 20732
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(482)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20732:  # 173: DDOUBL
            nxt = 20733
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
        if pc == 20733:  # 175: DAS OMEGAYB
            nxt = 20734
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(861), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(861)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(861), 1), t_lo)
                m.write16(m.addr(861), t_hi)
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
        if pc == 20734:  # 177: EXTEND
            nxt = 20735
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20735:  # 178: DCS OMEGAYB
            nxt = 20736
            try:
                m.charge(3)
                t_h = ones.neg16(m.read16(m.addr(861)))
                t_l = ones.neg16(m.read16(nat.add(m.addr(861), 1)))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20736:  # 179: DAS ERRBTMP
            nxt = 20737
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(994), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(994)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(994), 1), t_lo)
                m.write16(m.addr(994), t_hi)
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

def PCOPY(m, pc):
    """Colossus237.TVCDAPS.PCOPY"""
    while True:
        if pc == 20836:  # 307: INCR TVCPHASE
            nxt = 20837
            try:
                m.charge(2)
                m.write16(m.addr(940), ones.add16(m.read16(m.addr(940)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NEWB_28_S_29_(m, pc):
    """Colossus237.TVCDAPS.NEWB(S)"""
    while True:
        if pc == 20837:  # 312: EXTEND
            nxt = 20838
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20838:  # 313: DCA B1TMP
            nxt = 20839
            try:
                m.charge(3)
                t_h = m.read16(m.addr(975))
                t_l = m.read16(nat.add(m.addr(975), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20839:  # 314: DXCH B1
            nxt = 20840
            try:
                m.charge(3)
                t_h = m.read16(m.addr(869))
                t_l = m.read16(nat.add(m.addr(869), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(869), t_a)
                m.write16(nat.add(m.addr(869), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20840:  # 315: EXTEND
            nxt = 20841
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20841:  # 316: DCA B3TMP
            nxt = 20842
            try:
                m.charge(3)
                t_h = m.read16(m.addr(977))
                t_l = m.read16(nat.add(m.addr(977), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20842:  # 317: DXCH B3
            nxt = 20843
            try:
                m.charge(3)
                t_h = m.read16(m.addr(871))
                t_l = m.read16(nat.add(m.addr(871), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(871), t_a)
                m.write16(nat.add(m.addr(871), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20843:  # 318: EXTEND
            nxt = 20844
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20844:  # 319: DCA B5TMP
            nxt = 20845
            try:
                m.charge(3)
                t_h = m.read16(m.addr(979))
                t_l = m.read16(nat.add(m.addr(979), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20845:  # 320: DXCH B5
            nxt = 20846
            try:
                m.charge(3)
                t_h = m.read16(m.addr(873))
                t_l = m.read16(nat.add(m.addr(873), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(873), t_a)
                m.write16(nat.add(m.addr(873), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NEWJ_28_S_29_(m, pc):
    """Colossus237.TVCDAPS.NEWJ(S)"""
    while True:
        if pc == 20846:  # 322: EXTEND
            nxt = 20847
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20847:  # 323: DCA J1TMP
            nxt = 20848
            try:
                m.charge(3)
                t_h = m.read16(m.addr(982))
                t_l = m.read16(nat.add(m.addr(982), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20848:  # 324: DXCH J1
            nxt = 20849
            try:
                m.charge(3)
                t_h = m.read16(m.addr(875))
                t_l = m.read16(nat.add(m.addr(875), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(875), t_a)
                m.write16(nat.add(m.addr(875), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20849:  # 325: EXTEND
            nxt = 20850
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20850:  # 326: DCA J2TMP
            nxt = 20851
            try:
                m.charge(3)
                t_h = m.read16(m.addr(984))
                t_l = m.read16(nat.add(m.addr(984), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20851:  # 327: DXCH J2
            nxt = 20852
            try:
                m.charge(3)
                t_h = m.read16(m.addr(877))
                t_l = m.read16(nat.add(m.addr(877), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(877), t_a)
                m.write16(nat.add(m.addr(877), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20852:  # 328: EXTEND
            nxt = 20853
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20853:  # 329: DCA J3TMP
            nxt = 20854
            try:
                m.charge(3)
                t_h = m.read16(m.addr(986))
                t_l = m.read16(nat.add(m.addr(986), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20854:  # 330: DXCH J3
            nxt = 20855
            try:
                m.charge(3)
                t_h = m.read16(m.addr(879))
                t_l = m.read16(nat.add(m.addr(879), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(879), t_a)
                m.write16(nat.add(m.addr(879), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20855:  # 331: EXTEND
            nxt = 20856
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20856:  # 332: DCA J4TMP
            nxt = 20857
            try:
                m.charge(3)
                t_h = m.read16(m.addr(988))
                t_l = m.read16(nat.add(m.addr(988), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20857:  # 333: DXCH J4
            nxt = 20858
            try:
                m.charge(3)
                t_h = m.read16(m.addr(881))
                t_l = m.read16(nat.add(m.addr(881), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(881), t_a)
                m.write16(nat.add(m.addr(881), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20858:  # 334: EXTEND
            nxt = 20859
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20859:  # 335: DCA J5TMP
            nxt = 20860
            try:
                m.charge(3)
                t_h = m.read16(m.addr(990))
                t_l = m.read16(nat.add(m.addr(990), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20860:  # 336: DXCH J5
            nxt = 20861
            try:
                m.charge(3)
                t_h = m.read16(m.addr(883))
                t_l = m.read16(nat.add(m.addr(883), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(883), t_a)
                m.write16(nat.add(m.addr(883), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PMISC_40_omegac(m, pc):
    """Colossus237.TVCDAPS.PMISC@omegac"""
    while True:
        if pc == 20864:  # 341: DXCH PERRB
            nxt = 20865
            try:
                m.charge(3)
                t_h = m.read16(m.addr(909))
                t_l = m.read16(nat.add(m.addr(909), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(909), t_a)
                m.write16(nat.add(m.addr(909), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20867:  # 345: DXCH PNSUM
            nxt = 20868
            try:
                m.charge(3)
                t_h = m.read16(m.addr(865))
                t_l = m.read16(nat.add(m.addr(865), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(865), t_a)
                m.write16(nat.add(m.addr(865), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20870:  # 349: DXCH PDSUM
            nxt = 20871
            try:
                m.charge(3)
                t_h = m.read16(m.addr(867))
                t_l = m.read16(nat.add(m.addr(867), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(867), t_a)
                m.write16(nat.add(m.addr(867), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20872:  # 352: TS PCMD
            nxt = 20873
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(921), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 20874
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20875:  # 357: DXCH DELPBAR
            nxt = 20876
            try:
                m.charge(3)
                t_h = m.read16(m.addr(913))
                t_l = m.read16(nat.add(m.addr(913), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(913), t_a)
                m.write16(nat.add(m.addr(913), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20876:  # 359: INCR TVCPHASE
            nxt = 20877
            try:
                m.charge(2)
                m.write16(m.addr(940), ones.add16(m.read16(m.addr(940)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def YINTEGRL(m, pc):
    """Colossus237.TVCDAPS.YINTEGRL"""
    while True:
        if pc == 20889:  # 382: EXTEND
            nxt = 20890
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20890:  # 383: DCA YERRB
            nxt = 20891
            try:
                m.charge(3)
                t_h = m.read16(m.addr(911))
                t_l = m.read16(nat.add(m.addr(911), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20891:  # 384: DXCH ERRBTMP
            nxt = 20892
            try:
                m.charge(3)
                t_h = m.read16(m.addr(994))
                t_l = m.read16(nat.add(m.addr(994), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(994), t_a)
                m.write16(nat.add(m.addr(994), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20892:  # 386: EXTEND
            nxt = 20893
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20893:  # 387: DCA OMEGAZC
            nxt = 20894
            try:
                m.charge(3)
                t_h = m.read16(m.addr(857))
                t_l = m.read16(nat.add(m.addr(857), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20894:  # 388: DAS ERRBTMP
            nxt = 20895
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(994), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(994)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(994), 1), t_lo)
                m.write16(m.addr(994), t_hi)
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
        if pc == 20895:  # 390: CAE COSCDUZ
            nxt = 20896
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(486)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20896:  # 391: EXTEND
            nxt = 20897
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20897:  # 392: MP SINCDUX
            nxt = 20898
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(482)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20898:  # 393: DDOUBL
            nxt = 20899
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
        if pc == 20899:  # 394: EXTEND
            nxt = 20900
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20900:  # 395: MP MCDUYDOT
            nxt = 20901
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
        if pc == 20901:  # 396: DDOUBL
            nxt = 20902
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
        if pc == 20902:  # 397: DXCH OMEGAZB
            nxt = 20903
            try:
                m.charge(3)
                t_h = m.read16(m.addr(863))
                t_l = m.read16(nat.add(m.addr(863), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(863), t_a)
                m.write16(nat.add(m.addr(863), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20903:  # 399: CS MCDUZDOT
            nxt = 20904
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(944))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20904:  # 400: EXTEND
            nxt = 20905
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20905:  # 401: MP COSCDUX
            nxt = 20906
            try:
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(488)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20906:  # 402: DDOUBL
            nxt = 20907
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
        if pc == 20907:  # 403: DAS OMEGAZB
            nxt = 20908
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(863), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(863)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(863), 1), t_lo)
                m.write16(m.addr(863), t_hi)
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
        if pc == 20908:  # 405: EXTEND
            nxt = 20909
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 20909:  # 406: DCS OMEGAZB
            nxt = 20910
            try:
                m.charge(3)
                t_h = ones.neg16(m.read16(m.addr(863)))
                t_l = ones.neg16(m.read16(nat.add(m.addr(863), 1)))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 20910:  # 407: DAS ERRBTMP
            nxt = 20911
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(994), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(994)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(994), 1), t_lo)
                m.write16(m.addr(994), t_hi)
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

def YCOPY(m, pc):
    """Colossus237.TVCDAPS.YCOPY"""
    while True:
        if pc == 21010:  # 538: INCR TVCPHASE
            nxt = 21011
            try:
                m.charge(2)
                m.write16(m.addr(940), ones.add16(m.read16(m.addr(940)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NEWC_28_S_29_(m, pc):
    """Colossus237.TVCDAPS.NEWC(S)"""
    while True:
        if pc == 21011:  # 543: EXTEND
            nxt = 21012
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21012:  # 544: DCA C1TMP
            nxt = 21013
            try:
                m.charge(3)
                t_h = m.read16(m.addr(975))
                t_l = m.read16(nat.add(m.addr(975), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21013:  # 545: DXCH C1
            nxt = 21014
            try:
                m.charge(3)
                t_h = m.read16(m.addr(889))
                t_l = m.read16(nat.add(m.addr(889), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(889), t_a)
                m.write16(nat.add(m.addr(889), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21014:  # 546: EXTEND
            nxt = 21015
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21015:  # 547: DCA C3TMP
            nxt = 21016
            try:
                m.charge(3)
                t_h = m.read16(m.addr(977))
                t_l = m.read16(nat.add(m.addr(977), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21016:  # 548: DXCH C3
            nxt = 21017
            try:
                m.charge(3)
                t_h = m.read16(m.addr(891))
                t_l = m.read16(nat.add(m.addr(891), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(891), t_a)
                m.write16(nat.add(m.addr(891), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21017:  # 549: EXTEND
            nxt = 21018
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21018:  # 550: DCA C5TMP
            nxt = 21019
            try:
                m.charge(3)
                t_h = m.read16(m.addr(979))
                t_l = m.read16(nat.add(m.addr(979), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21019:  # 551: DXCH C5
            nxt = 21020
            try:
                m.charge(3)
                t_h = m.read16(m.addr(893))
                t_l = m.read16(nat.add(m.addr(893), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(893), t_a)
                m.write16(nat.add(m.addr(893), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NEWY_28_S_29_(m, pc):
    """Colossus237.TVCDAPS.NEWY(S)"""
    while True:
        if pc == 21020:  # 553: EXTEND
            nxt = 21021
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21021:  # 554: DCA Y1TMP
            nxt = 21022
            try:
                m.charge(3)
                t_h = m.read16(m.addr(982))
                t_l = m.read16(nat.add(m.addr(982), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21022:  # 555: DXCH Y1
            nxt = 21023
            try:
                m.charge(3)
                t_h = m.read16(m.addr(895))
                t_l = m.read16(nat.add(m.addr(895), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(895), t_a)
                m.write16(nat.add(m.addr(895), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21023:  # 556: EXTEND
            nxt = 21024
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21024:  # 557: DCA Y2TMP
            nxt = 21025
            try:
                m.charge(3)
                t_h = m.read16(m.addr(984))
                t_l = m.read16(nat.add(m.addr(984), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21025:  # 558: DXCH Y2
            nxt = 21026
            try:
                m.charge(3)
                t_h = m.read16(m.addr(897))
                t_l = m.read16(nat.add(m.addr(897), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(897), t_a)
                m.write16(nat.add(m.addr(897), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21026:  # 559: EXTEND
            nxt = 21027
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21027:  # 560: DCA Y3TMP
            nxt = 21028
            try:
                m.charge(3)
                t_h = m.read16(m.addr(986))
                t_l = m.read16(nat.add(m.addr(986), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21028:  # 561: DXCH Y3
            nxt = 21029
            try:
                m.charge(3)
                t_h = m.read16(m.addr(899))
                t_l = m.read16(nat.add(m.addr(899), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(899), t_a)
                m.write16(nat.add(m.addr(899), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21029:  # 562: EXTEND
            nxt = 21030
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21030:  # 563: DCA Y4TMP
            nxt = 21031
            try:
                m.charge(3)
                t_h = m.read16(m.addr(988))
                t_l = m.read16(nat.add(m.addr(988), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21031:  # 564: DXCH Y4
            nxt = 21032
            try:
                m.charge(3)
                t_h = m.read16(m.addr(901))
                t_l = m.read16(nat.add(m.addr(901), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(901), t_a)
                m.write16(nat.add(m.addr(901), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21032:  # 565: EXTEND
            nxt = 21033
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21033:  # 566: DCA Y5TMP
            nxt = 21034
            try:
                m.charge(3)
                t_h = m.read16(m.addr(990))
                t_l = m.read16(nat.add(m.addr(990), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21034:  # 567: DXCH Y5
            nxt = 21035
            try:
                m.charge(3)
                t_h = m.read16(m.addr(903))
                t_l = m.read16(nat.add(m.addr(903), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(903), t_a)
                m.write16(nat.add(m.addr(903), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def YMISC_40_omegac(m, pc):
    """Colossus237.TVCDAPS.YMISC@omegac"""
    while True:
        if pc == 21038:  # 572: DXCH YERRB
            nxt = 21039
            try:
                m.charge(3)
                t_h = m.read16(m.addr(911))
                t_l = m.read16(nat.add(m.addr(911), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(911), t_a)
                m.write16(nat.add(m.addr(911), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21041:  # 576: DXCH YNSUM
            nxt = 21042
            try:
                m.charge(3)
                t_h = m.read16(m.addr(885))
                t_l = m.read16(nat.add(m.addr(885), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(885), t_a)
                m.write16(nat.add(m.addr(885), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21044:  # 580: DXCH YDSUM
            nxt = 21045
            try:
                m.charge(3)
                t_h = m.read16(m.addr(887))
                t_l = m.read16(nat.add(m.addr(887), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(887), t_a)
                m.write16(nat.add(m.addr(887), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21046:  # 583: TS YCMD
            nxt = 21047
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(922), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21048
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21049:  # 588: DXCH DELYBAR
            nxt = 21050
            try:
                m.charge(3)
                t_h = m.read16(m.addr(915))
                t_l = m.read16(nat.add(m.addr(915), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(915), t_a)
                m.write16(nat.add(m.addr(915), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21051:  # 591: TS TVCPHASE
            nxt = 21052
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(940), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21053
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DAPINIT_40_omegac(m, pc):
    """Colossus237.TVCDAPS.DAPINIT@omegac"""
    while True:
        if pc == 21062:  # 612: TS PCDUYPST
            nxt = 21063
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(941), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21064
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21064:  # 614: TS PCDUZPST
            nxt = 21065
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(942), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21066
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TVCDTCHK(m, pc):
    """Colossus237.TVCSTROKETEST.TVCDTCHK"""
    while True:
        if pc == 21274:  # 131: INHINT
            nxt = 21275
            try:
                m.charge(1)
                m.effect('interrupts', 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21275:  # 132: CAE T5TVCDT
            nxt = 21276
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(925)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21276:  # 133: TS L
            nxt = 21277
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21278
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21277:  # 134: CAF OCT37774
            nxt = 21278
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(4031)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21278:  # 135: EXTEND
            nxt = 21279
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21279:  # 136: RXOR LCHAN
            nxt = 21280
            try:
                m.charge(2)
                t_v = ones.xor16(m.read16(0), m.read16(1))
                m.write16(0, t_v)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21280:  # 137: CCS A
            nxt = 21281
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 21284
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 21283
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 21282
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21281:  # 138: TCF +4
            nxt = 21282
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1829))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21282:  # 140: CAE ESTROKER
            nxt = 21283
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(778)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21283:  # 141: TS STROKER
            nxt = 21284
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(908), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21285
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21284:  # 142: TCF +3
            nxt = 21285
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1831))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21285:  # 144: CS ZERO
            nxt = 21286
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2508))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21286:  # 145: TS STROKER
            nxt = 21287
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(908), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21288
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21287:  # 147: TCF ENDOFJOB
            nxt = 21288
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

def STROKILL(m, pc):
    """Colossus237.TVCSTROKETEST.STROKILL"""
    while True:
        if pc == 21339:  # 238: TS STROKER
            nxt = 21340
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(908), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21341
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21340:  # 239: TC BUNKER
            nxt = 21341
            try:
                m.charge(1)
                m.write16(2, 1885)
                nxt = m.jump(m.addr(951))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def REVUP_40_omegac(m, pc):
    """Colossus237.TVCSTROKETEST.REVUP@omegac"""
    while True:
        if pc == 21350:  # 253: TS STROKER
            nxt = 21351
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(908), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21352
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NOTYET_40_aog(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.NOTYET@aog"""
    while True:
        if pc == 21378:  # 192: TS P63FLAG
            nxt = 21379
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(983), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21380
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21380:  # 197: TS JETAG
            nxt = 21381
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(969), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21382
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21381:  # 198: TS PAXERR1
            nxt = 21382
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(971), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21383
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21385:  # 204: DXCH ALFACOM
            nxt = 21386
            try:
                m.charge(3)
                t_h = m.read16(m.addr(899))
                t_l = m.read16(nat.add(m.addr(899), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(899), t_a)
                m.write16(nat.add(m.addr(899), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21387:  # 206: TS ROLLHOLD
            nxt = 21388
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(975), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21389
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21390:  # 209: TS ROLLC
            nxt = 21391
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(973), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21392
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CM_2f_DAP2C(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.CM/DAP2C"""
    while True:
        if pc == 21403:  # 235: CS PIPTIME +1
            nxt = 21404
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(645))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21404:  # 237: TS JETEM
            nxt = 21405
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(976), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21406
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21405:  # 239: CA POS1/2
            nxt = 21406
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2493)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21406:  # 240: AD POS1/2
            nxt = 21407
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2493))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21407:  # 241: AD TIME1
            nxt = 21408
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(21))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21408:  # 242: ADS JETEM
            nxt = 21409
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(976)))
                m.write16(0, t_s)
                m.write16(m.addr(976), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21409:  # 244: CS FIVE
            nxt = 21410
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2509))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21410:  # 245: AD JETEM
            nxt = 21411
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(976))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21411:  # 246: CCS A
            nxt = 21412
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 21415
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 21414
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 21413
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21412:  # 247: AD -CDUT+1
            nxt = 21413
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1979))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21413:  # 248: TCF -2
            nxt = 21414
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1955))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21414:  # 249: NOOP
            nxt = 21415
            try:
                m.charge(1)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21415:  # 250: AD ONE
            nxt = 21416
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21416:  # 251: TS CM/GYMDT
            nxt = 21417
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(981), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21418
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21417:  # 252: TC WAITLIST
            nxt = 21418
            try:
                m.charge(1)
                m.write16(2, 1962)
                nxt = m.jump(m.addr(2656))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21420:  # 256: CS CM/SWIC1
            nxt = 21421
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(1978))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21421:  # 257: MASK CM/FLAGS
            nxt = 21422
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(66))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21422:  # 258: AD CM/SWIC2
            nxt = 21423
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2303))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21423:  # 261: TS CM/FLAGS
            nxt = 21424
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(66), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21425
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21424:  # 263: CA 7
            nxt = 21425
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(7)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21425:  # 264: TS BETA/180
            nxt = 21426
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(950), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21427
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21426:  # 265: CA ONE
            nxt = 21427
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21427:  # 266: TS SW/NDX
            nxt = 21428
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(197), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21429
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21428:  # 268: TC 2PHSCHNG
            nxt = 21429
            try:
                m.charge(1)
                m.write16(2, 1973)
                nxt = m.jump(m.addr(2737))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21432:  # 273: TC POSTJUMP
            nxt = 21433
            try:
                m.charge(1)
                m.write16(2, 1977)
                nxt = m.jump(m.addr(2428))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def RCSDAPON_40_rword1(m, pc):
    """Colossus237.P40-P47.RCSDAPON@rword1"""
    while True:
        if pc == 21514:  # 2306: TS T5PHASE
            nxt = 21515
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(821), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21516
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def RCSATT_40_rword1(m, pc):
    """Colossus237.RCS-CSM_DIGITAL_AUTOPILOT.RCSATT@rword1"""
    while True:
        if pc == 21596:  # 67: TS T5PHASE
            nxt = 21597
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(821), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21598
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SETT5(m, pc):
    """Colossus237.RCS-CSM_DIGITAL_AUTOPILOT.SETT5"""
    while True:
        if pc == 21604:  # 95: CCS T5PHASE
            nxt = 21605
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(821)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 21608
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 21607
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 21606
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21605:  # 96: TCF FRESHDAP
            nxt = 21606
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1368))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21606:  # 97: TCF T5PHASE2
            nxt = 21607
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1445))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21607:  # 98: TCF REDAP
            nxt = 21608
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1370))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21608:  # 101: TS T5PHASE
            nxt = 21609
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(821), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21610
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21609:  # 102: CA TIME5
            nxt = 21610
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(24)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21610:  # 103: TS T5TIME
            nxt = 21611
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(924), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21612
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21611:  # 104: CAF DELTATT2
            nxt = 21612
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1122)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21612:  # 105: TS TIME5
            nxt = 21613
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(24), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21614
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21613:  # 110: CS IMODES33
            nxt = 21614
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(721))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21614:  # 111: MASK BIT6
            nxt = 21615
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2501))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21615:  # 112: CCS A
            nxt = 21616
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 21619
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 21618
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 21617
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21616:  # 113: TCF RATEFILT
            nxt = 21617
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1148))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ADOTLOOP(m, pc):
    """Colossus237.RCS-CSM_DIGITAL_AUTOPILOT.ADOTLOOP"""
    while True:
        if pc == 21693:  # 214: TS SPNDX
            nxt = 21694
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(838), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21695
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21694:  # 215: DOUBLE
            nxt = 21695
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21695:  # 216: TS DPNDX
            nxt = 21696
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(839), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21697
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21696:  # 217: EXTEND
            nxt = 21697
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21697:  # 218: INDEX DPNDX
            nxt = 21698
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(839))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21698:  # 219: DCA DELTEMPX
            nxt = 21699
            try:
                t_r = m.reword(13134, 1, 'dca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 21698)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(845))
                t_l = m.read16(nat.add(m.addr(845), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21699:  # 220: INDEX DPNDX
            nxt = 21700
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(839))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21700:  # 221: DAS DRHO
            nxt = 21701
            try:
                t_r = m.reword(9067, 0, 'das')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 21700)
                    raise _Out
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(874), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(874)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(874), 1), t_lo)
                m.write16(m.addr(874), t_hi)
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
        if pc == 21701:  # 222: EXTEND
            nxt = 21702
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21702:  # 223: INDEX DPNDX
            nxt = 21703
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(839))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21703:  # 224: DCA DELTEMPX
            nxt = 21704
            try:
                t_r = m.reword(13134, 1, 'dca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 21703)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(845))
                t_l = m.read16(nat.add(m.addr(845), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21704:  # 225: INDEX DPNDX
            nxt = 21705
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(839))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21705:  # 226: DAS MERRORX
            nxt = 21706
            try:
                t_r = m.reword(9058, 0, 'das')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 21705)
                    raise _Out
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(865), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(865)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(865), 1), t_lo)
                m.write16(m.addr(865), t_hi)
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
        if pc == 21706:  # 227: INDEX DPNDX
            nxt = 21707
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(839))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21707:  # 228: CA DRHO
            nxt = 21708
            try:
                t_r = m.reword(13162, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 21707)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(874)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21708:  # 229: DOUBLE
            nxt = 21709
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21709:  # 230: DOUBLE
            nxt = 21710
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21710:  # 231: EXTEND
            nxt = 21711
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21711:  # 232: INDEX ATTKALMN
            nxt = 21712
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(911))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21712:  # 233: MP GAIN2
            nxt = 21713
            try:
                t_r = m.reword(30273, 1, 'mp')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 21712)
                    raise _Out
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(1601)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21713:  # 234: INDEX DPNDX
            nxt = 21714
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(839))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21714:  # 235: DAS ADOT
            nxt = 21715
            try:
                t_r = m.reword(9052, 0, 'das')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 21714)
                    raise _Out
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(859), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(859)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(859), 1), t_lo)
                m.write16(m.addr(859), t_hi)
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
        if pc == 21715:  # 236: INDEX SPNDX
            nxt = 21716
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(838))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21716:  # 237: CA KMJ
            nxt = 21717
            try:
                t_r = m.reword(13200, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 21716)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(912)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21717:  # 238: EXTEND
            nxt = 21718
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21718:  # 239: INDEX SPNDX
            nxt = 21719
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(838))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21719:  # 240: MP DFT
            nxt = 21720
            try:
                t_r = m.reword(29543, 1, 'mp')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 21719)
                    raise _Out
                m.charge(3)
                t_x = m.read16(0)
                t_y = ones.corr15(m.read16(m.addr(871)))
                m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
                m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21720:  # 241: INDEX DPNDX
            nxt = 21721
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(839))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21721:  # 242: DAS ADOT
            nxt = 21722
            try:
                t_r = m.reword(9052, 0, 'das')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 21721)
                    raise _Out
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(859), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(859)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(859), 1), t_lo)
                m.write16(m.addr(859), t_hi)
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
        if pc == 21722:  # 243: CCS SPNDX
            nxt = 21723
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(838)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 21726
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 21725
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 21724
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21723:  # 244: TCF ADOTLOOP
            nxt = 21724
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1213))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def REINIT(m, pc):
    """Colossus237.RCS-CSM_DIGITAL_AUTOPILOT.REINIT"""
    while True:
        if pc == 21840:  # 510: CAF DELAY200
            nxt = 21841
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1364)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21841:  # 511: TS TIME5
            nxt = 21842
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(24), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21843
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21842:  # 512: TS T5PHASE
            nxt = 21843
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(821), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21844
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21843:  # 513: TCF RESUME
            nxt = 21844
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

def ZEROT5(m, pc):
    """Colossus237.RCS-CSM_DIGITAL_AUTOPILOT.ZEROT5"""
    while True:
        if pc == 21855:  # 548: TS SPNDX
            nxt = 21856
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(838), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21857
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21856:  # 549: CAF ZERO
            nxt = 21857
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21857:  # 550: INDEX SPNDX
            nxt = 21858
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(838))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 21858:  # 551: TS WBODY
            nxt = 21859
            try:
                t_r = m.reword(23381, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 21858)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(853), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21860
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21859:  # 552: CCS SPNDX
            nxt = 21860
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(838)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 21863
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 21862
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 21861
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21860:  # 553: TCF ZEROT5
            nxt = 21861
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1375))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21861:  # 554: TCR ZEROJET
            nxt = 21862
            try:
                m.charge(1)
                m.write16(2, 1382)
                nxt = m.jump(m.addr(1422))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21862:  # 556: CS ZERO
            nxt = 21863
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2508))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21863:  # 557: TS CHANTEMP
            nxt = 21864
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(923), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21865
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21864:  # 559: TS CH31TEMP
            nxt = 21865
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(922), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21866
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21865:  # 561: CAF =.24
            nxt = 21866
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1416)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21866:  # 562: TS SLOPE
            nxt = 21867
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(940), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21868
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21867:  # 564: CAF FOUR
            nxt = 21868
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2504)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21868:  # 565: TS T5TIME
            nxt = 21869
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(924), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21870
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21869:  # 571: CAF ELEVEN
            nxt = 21870
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2511)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21870:  # 572: TS ATTKALMN
            nxt = 21871
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(911), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21872
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21871:  # 575: CA CDUX
            nxt = 21872
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(26)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21872:  # 576: TS RHO
            nxt = 21873
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(925), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21874
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21873:  # 577: CA CDUY
            nxt = 21874
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(27)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21874:  # 578: TS RHO1
            nxt = 21875
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(926), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21876
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21875:  # 579: CA CDUZ
            nxt = 21876
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(28)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21876:  # 580: TS RHO2
            nxt = 21877
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(927), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21878
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21877:  # 581: CAF ZERO
            nxt = 21878
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21878:  # 582: TS T5PHASE
            nxt = 21879
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(821), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21880
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21879:  # 584: CS IMODES33
            nxt = 21880
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(721))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21880:  # 585: MASK BIT6
            nxt = 21881
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2501))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21881:  # 586: CCS A
            nxt = 21882
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 21885
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 21884
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 21883
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21882:  # 587: TCF IMUAOK
            nxt = 21883
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1406))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21883:  # 588: TS ATTKALMN
            nxt = 21884
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(911), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21885
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21884:  # 589: CAF RCSINITB
            nxt = 21885
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1418)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21885:  # 590: TCF RCSSWIT
            nxt = 21886
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1411))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ZEROJET_40_rword1(m, pc):
    """Colossus237.RCS-CSM_DIGITAL_AUTOPILOT.ZEROJET@rword1"""
    while True:
        if pc == 21906:  # 625: TS RWORD1
            nxt = 21907
            try:
                t_r = m.reword(23337, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 21906)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(809), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21908
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21910:  # 630: TS BLAST1 +1
            nxt = 21911
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(818), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21912
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 21912:  # 632: TS BLAST2 +1
            nxt = 21913
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(820), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21914
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def KRESUME2(m, pc):
    """Colossus237.RCS-CSM_DIGITAL_AUTOPILOT.KRESUME2"""
    while True:
        if pc == 22113:  # 900: CS ZERO
            nxt = 22114
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2508))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22114:  # 901: TS T5PHASE
            nxt = 22115
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(821), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 22116
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22115:  # 902: TCF RESUME
            nxt = 22116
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

def KALCMAN3(m, pc):
    """Colossus237.ANGLFIND.KALCMAN3"""
    while True:
        if pc == 22528:  # 29: TC INTPRET
            nxt = 22529
            try:
                m.charge(1)
                m.write16(2, 1025)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22529:  # 30: RTB
            nxt = 22530
            try:
                m.write16(116, agcmem.cpu_of(22530))
                m.write_raw(2097151, 0)
                m.write16(116, agcmem.cpu_of(22530))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 22782
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22531:  # 32: STORE  BCDU
            nxt = 22532
            try:
                m.write16(116, agcmem.cpu_of(22531))
                m.write_raw(2097151, 0)
                t_p = 1713
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22532:  # 33: AXC,2 TLOAD
            nxt = 22533
            try:
                m.write16(116, agcmem.cpu_of(22533))
                m.write_raw(2097151, 1071108)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.neg15(1744)))
                nxt = 1071108
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22535:  # 36: CALL
            nxt = 22536
            try:
                m.write16(116, agcmem.cpu_of(22536))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(22537)))
                t_j = 22789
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
        if pc == 22537:  # 38: AXC,2 TLOAD
            nxt = 22538
            try:
                m.write16(116, agcmem.cpu_of(22538))
                m.write_raw(2097151, 1071113)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.neg15(1813)))
                nxt = 1071113
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22540:  # 41: CALL
            nxt = 22541
            try:
                m.write16(116, agcmem.cpu_of(22541))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(22542)))
                t_j = 22789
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
        if pc == 1071108:  # 33: (TLOAD)
            nxt = 1071109
            try:
                m.write16(116, agcmem.cpu_of(22534))
                m.write_raw(2097151, 0)
                t_p = 1713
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
        if pc == 1071113:  # 38: (TLOAD)
            nxt = 1071114
            try:
                m.write16(116, agcmem.cpu_of(22539))
                m.write_raw(2097151, 0)
                t_p = 621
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
        return pc

def SECAD(m, pc):
    """Colossus237.ANGLFIND.SECAD"""
    while True:
        if pc == 22542:  # 43: AXC,1 CALL
            nxt = 22543
            try:
                m.write16(116, agcmem.cpu_of(22543))
                m.write_raw(2097151, 1071118)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(1744)))
                nxt = 1071118
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22545:  # 46: VLOAD
            nxt = 22546
            try:
                m.write16(116, agcmem.cpu_of(22545))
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
        if pc == 22546:  # 47: STADR
            nxt = 22547
            try:
                m.write16(116, agcmem.cpu_of(22546))
                m.write_raw(2097151, 0)
                nxt = 22547
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22547:  # 48: STOVL  TMIS +12D
            nxt = 22548
            try:
                m.write16(116, agcmem.cpu_of(22547))
                m.write_raw(2097151, 1071123)
                t_p = 1730
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22548:  # 49: STADR
            nxt = 22549
            try:
                m.write16(116, agcmem.cpu_of(22548))
                m.write_raw(2097151, 0)
                nxt = 22549
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22549:  # 50: STOVL  TMIS +6
            nxt = 22550
            try:
                m.write16(116, agcmem.cpu_of(22549))
                m.write_raw(2097151, 1071125)
                t_p = 1724
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22550:  # 51: STADR
            nxt = 22551
            try:
                m.write16(116, agcmem.cpu_of(22550))
                m.write_raw(2097151, 0)
                nxt = 22551
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22551:  # 52: STORE  TMIS
            nxt = 22552
            try:
                m.write16(116, agcmem.cpu_of(22551))
                m.write_raw(2097151, 0)
                t_p = 1718
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22552:  # 53: AXC,1 AXC,2
            nxt = 22553
            try:
                m.write16(116, agcmem.cpu_of(22553))
                m.write_raw(2097151, 1071128)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(1718)))
                nxt = 1071128
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22555:  # 56: CALL
            nxt = 22556
            try:
                m.write16(116, agcmem.cpu_of(22556))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(22557)))
                t_j = 22724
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
        if pc == 22557:  # 58: VLOAD STADR
            nxt = 22558
            try:
                m.write16(116, agcmem.cpu_of(22557))
                m.write_raw(2097151, 1071133)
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
        if pc == 22558:  # 59: STOVL  MFI +12D
            nxt = 22559
            try:
                m.write16(116, agcmem.cpu_of(22558))
                m.write_raw(2097151, 1071134)
                t_p = 1825
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22559:  # 60: STADR
            nxt = 22560
            try:
                m.write16(116, agcmem.cpu_of(22559))
                m.write_raw(2097151, 0)
                nxt = 22560
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22560:  # 61: STOVL  MFI +6
            nxt = 22561
            try:
                m.write16(116, agcmem.cpu_of(22560))
                m.write_raw(2097151, 1071136)
                t_p = 1819
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22561:  # 62: STADR
            nxt = 22562
            try:
                m.write16(116, agcmem.cpu_of(22561))
                m.write_raw(2097151, 0)
                nxt = 22562
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22562:  # 63: STORE  MFI
            nxt = 22563
            try:
                m.write16(116, agcmem.cpu_of(22562))
                m.write_raw(2097151, 0)
                t_p = 1813
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22563:  # 64: SETPD CALL
            nxt = 22564
            try:
                m.write16(116, agcmem.cpu_of(22564))
                m.write_raw(2097151, 1071139)
                t_p = nat.work(18, m.read16(80), 45)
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
        if pc == 22566:  # 67: VLOAD STADR
            nxt = 22567
            try:
                m.write16(116, agcmem.cpu_of(22566))
                m.write_raw(2097151, 1071142)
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
        if pc == 22567:  # 68: STOVL  TMFI +12D
            nxt = 22568
            try:
                m.write16(116, agcmem.cpu_of(22567))
                m.write_raw(2097151, 1071143)
                t_p = 1730
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22568:  # 69: STADR
            nxt = 22569
            try:
                m.write16(116, agcmem.cpu_of(22568))
                m.write_raw(2097151, 0)
                nxt = 22569
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22569:  # 70: STOVL  TMFI +6
            nxt = 22570
            try:
                m.write16(116, agcmem.cpu_of(22569))
                m.write_raw(2097151, 1071145)
                t_p = 1724
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22570:  # 72: STADR
            nxt = 22571
            try:
                m.write16(116, agcmem.cpu_of(22570))
                m.write_raw(2097151, 0)
                nxt = 22571
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22571:  # 73: STORE  TMFI
            nxt = 22572
            try:
                m.write16(116, agcmem.cpu_of(22571))
                m.write_raw(2097151, 0)
                t_p = 1718
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22572:  # 77: DLOAD DSU
            nxt = 22573
            try:
                m.write16(116, agcmem.cpu_of(22573))
                m.write_raw(2097151, 1071148)
                t_p = 1720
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
        if pc == 22575:  # 80: PDDL DSU
            nxt = 22576
            try:
                m.write16(116, agcmem.cpu_of(22576))
                m.write_raw(2097151, 1071151)
                t_p = 1817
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
        if pc == 22578:  # 83: PDDL DSU
            nxt = 22579
            try:
                m.write16(116, agcmem.cpu_of(22579))
                m.write_raw(2097151, 1071154)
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
        if pc == 22581:  # 86: VDEF
            nxt = 22582
            try:
                m.write16(116, agcmem.cpu_of(22581))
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
        if pc == 22582:  # 87: STORE  COFSKEW
            nxt = 22583
            try:
                m.write16(116, agcmem.cpu_of(22582))
                m.write_raw(2097151, 0)
                t_p = 1736
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22583:  # 91: DLOAD DAD
            nxt = 22584
            try:
                m.write16(116, agcmem.cpu_of(22584))
                m.write_raw(2097151, 1071159)
                t_p = 1813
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
        if pc == 22586:  # 94: DSU DAD
            nxt = 22587
            try:
                m.write16(116, agcmem.cpu_of(22587))
                m.write_raw(2097151, 1071162)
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
        if pc == 22589:  # 97: STORE  CAM
            nxt = 22590
            try:
                m.write16(116, agcmem.cpu_of(22589))
                m.write_raw(2097151, 0)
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
        if pc == 22590:  # 98: ARCCOS
            nxt = 22591
            try:
                m.write16(116, agcmem.cpu_of(22590))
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
        if pc == 22591:  # 99: STORE  AM
            nxt = 22592
            try:
                m.write16(116, agcmem.cpu_of(22591))
                m.write_raw(2097151, 0)
                t_p = 1780
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22592:  # 100: DSU BPL
            nxt = 22593
            try:
                m.write16(116, agcmem.cpu_of(22593))
                m.write_raw(2097151, 1071168)
                t_p = 22774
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
        if pc == 22595:  # 103: EXIT
            nxt = 22596
            try:
                m.write16(116, agcmem.cpu_of(22595))
                m.write_raw(2097151, 0)
                m.write16(6, m.read16(117))
                nxt = 22596
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22596:  # 104: INHINT
            nxt = 22597
            try:
                m.charge(1)
                m.effect('interrupts', 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22597:  # 105: CS ONE
            nxt = 22598
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22598:  # 106: TS HOLDFLAG
            nxt = 22599
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(730), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 22600
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22599:  # 107: TC LOADCDUD
            nxt = 22600
            try:
                m.charge(1)
                m.write16(2, 1096)
                nxt = m.jump(m.addr(1729))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22600:  # 108: TCF NOGO
            nxt = 22601
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1495))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071118:  # 43: (CALL)
            nxt = 1071119
            try:
                m.write16(116, agcmem.cpu_of(22544))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(22545)))
                t_j = 22748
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
        if pc == 1071123:  # 48: (VLOAD)
            nxt = 1071124
            try:
                m.write16(116, agcmem.cpu_of(22547))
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
        if pc == 1071125:  # 50: (VLOAD)
            nxt = 1071126
            try:
                m.write16(116, agcmem.cpu_of(22549))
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
        if pc == 1071128:  # 53: (AXC)
            nxt = 1071129
            try:
                m.write16(116, agcmem.cpu_of(22554))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.neg15(1813)))
                nxt = 22555
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071133:  # 58: (STADR)
            nxt = 1071134
            try:
                m.write16(116, agcmem.cpu_of(22557))
                m.write_raw(2097151, 0)
                nxt = 22558
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071134:  # 59: (VLOAD)
            nxt = 1071135
            try:
                m.write16(116, agcmem.cpu_of(22558))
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
        if pc == 1071136:  # 61: (VLOAD)
            nxt = 1071137
            try:
                m.write16(116, agcmem.cpu_of(22560))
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
        if pc == 1071139:  # 64: (CALL)
            nxt = 1071140
            try:
                m.write16(116, agcmem.cpu_of(22565))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(22566)))
                t_j = 22755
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
        if pc == 1071142:  # 67: (STADR)
            nxt = 1071143
            try:
                m.write16(116, agcmem.cpu_of(22566))
                m.write_raw(2097151, 0)
                nxt = 22567
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071143:  # 68: (VLOAD)
            nxt = 1071144
            try:
                m.write16(116, agcmem.cpu_of(22567))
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
        if pc == 1071145:  # 70: (VLOAD)
            nxt = 1071146
            try:
                m.write16(116, agcmem.cpu_of(22569))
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
        if pc == 1071148:  # 77: (DSU)
            nxt = 1071149
            try:
                m.write16(116, agcmem.cpu_of(22574))
                m.write_raw(2097151, 0)
                t_p = 1815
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
        if pc == 1071151:  # 80: (DSU)
            nxt = 1071152
            try:
                m.write16(116, agcmem.cpu_of(22577))
                m.write_raw(2097151, 0)
                t_p = 1722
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
        if pc == 1071154:  # 83: (DSU)
            nxt = 1071155
            try:
                m.write16(116, agcmem.cpu_of(22580))
                m.write_raw(2097151, 0)
                t_p = 1823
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
        if pc == 1071159:  # 91: (DAD)
            nxt = 1071160
            try:
                m.write16(116, agcmem.cpu_of(22585))
                m.write_raw(2097151, 0)
                t_p = 1829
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
        if pc == 1071162:  # 94: (DAD)
            nxt = 1071163
            try:
                m.write16(116, agcmem.cpu_of(22588))
                m.write_raw(2097151, 0)
                t_p = 1821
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
        if pc == 1071168:  # 100: (BPL)
            nxt = 1071169
            try:
                m.write16(116, agcmem.cpu_of(22594))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 22601
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 22595
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CHECKMAX(m, pc):
    """Colossus237.ANGLFIND.CHECKMAX"""
    while True:
        if pc == 22601:  # 110: DLOAD DSU
            nxt = 22602
            try:
                m.write16(116, agcmem.cpu_of(22602))
                m.write_raw(2097151, 1071177)
                t_p = 1780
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
        if pc == 22604:  # 113: BPL VLOAD
            nxt = 22605
            try:
                m.write16(116, agcmem.cpu_of(22605))
                m.write_raw(2097151, 1071180)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 22611
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1071180
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22607:  # 116: UNIT
            nxt = 22608
            try:
                m.write16(116, agcmem.cpu_of(22607))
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
        if pc == 22608:  # 117: STORE  COF
            nxt = 22609
            try:
                m.write16(116, agcmem.cpu_of(22608))
                m.write_raw(2097151, 0)
                t_p = 1762
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22609:  # 118: GOTO
            nxt = 22610
            try:
                m.write16(116, agcmem.cpu_of(22610))
                m.write_raw(2097151, 0)
                t_j = 23006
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
        if pc == 1071177:  # 110: (DSU)
            nxt = 1071178
            try:
                m.write16(116, agcmem.cpu_of(22603))
                m.write_raw(2097151, 0)
                t_p = 22775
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
        if pc == 1071180:  # 113: (VLOAD)
            nxt = 1071181
            try:
                m.write16(116, agcmem.cpu_of(22606))
                m.write_raw(2097151, 0)
                t_p = 1736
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

def ALTCALC(m, pc):
    """Colossus237.ANGLFIND.ALTCALC"""
    while True:
        if pc == 22611:  # 120: VLOAD VAD
            nxt = 22612
            try:
                m.write16(116, agcmem.cpu_of(22612))
                m.write_raw(2097151, 1071187)
                t_p = 1813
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
        if pc == 22614:  # 124: VSR1
            nxt = 22615
            try:
                m.write16(116, agcmem.cpu_of(22614))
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
        if pc == 22615:  # 125: STOVL  MFISYM
            nxt = 22616
            try:
                m.write16(116, agcmem.cpu_of(22615))
                m.write_raw(2097151, 1071191)
                t_p = 1718
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22617:  # 127: VAD VSR1
            nxt = 22618
            try:
                m.write16(116, agcmem.cpu_of(22618))
                m.write_raw(2097151, 1071193)
                t_p = 1724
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
        if pc == 22619:  # 129: STOVL  MFISYM +6
            nxt = 22620
            try:
                m.write16(116, agcmem.cpu_of(22619))
                m.write_raw(2097151, 1071195)
                t_p = 1724
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22621:  # 131: VAD VSR1
            nxt = 22622
            try:
                m.write16(116, agcmem.cpu_of(22622))
                m.write_raw(2097151, 1071197)
                t_p = 1730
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
        if pc == 22623:  # 133: STORE  MFISYM +12D
            nxt = 22624
            try:
                m.write16(116, agcmem.cpu_of(22623))
                m.write_raw(2097151, 0)
                t_p = 1730
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22624:  # 138: DLOAD SR1
            nxt = 22625
            try:
                m.write16(116, agcmem.cpu_of(22625))
                m.write_raw(2097151, 1071200)
                t_p = 1742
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
        if pc == 22626:  # 140: PDDL DSU
            nxt = 22627
            try:
                m.write16(116, agcmem.cpu_of(22627))
                m.write_raw(2097151, 1071202)
                t_p = 27351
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
        if pc == 22629:  # 143: BOVB PDDL
            nxt = 22630
            try:
                m.write16(116, agcmem.cpu_of(22630))
                m.write_raw(2097151, 1071205)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 1071205
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(22630))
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
        if pc == 22632:  # 146: DSU DDV
            nxt = 22633
            try:
                m.write16(116, agcmem.cpu_of(22633))
                m.write_raw(2097151, 1071208)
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
        if pc == 22635:  # 149: SQRT PDDL
            nxt = 22636
            try:
                m.write16(116, agcmem.cpu_of(22635))
                m.write_raw(2097151, 1071211)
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
        if pc == 22637:  # 151: DSU DDV
            nxt = 22638
            try:
                m.write16(116, agcmem.cpu_of(22638))
                m.write_raw(2097151, 1071213)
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
        if pc == 22640:  # 154: SQRT PDDL
            nxt = 22641
            try:
                m.write16(116, agcmem.cpu_of(22640))
                m.write_raw(2097151, 1071216)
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
        if pc == 22642:  # 156: DSU DDV
            nxt = 22643
            try:
                m.write16(116, agcmem.cpu_of(22643))
                m.write_raw(2097151, 1071218)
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
        if pc == 22645:  # 159: SQRT VDEF
            nxt = 22646
            try:
                m.write16(116, agcmem.cpu_of(22645))
                m.write_raw(2097151, 1071221)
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
        if pc == 22646:  # 160: UNIT
            nxt = 22647
            try:
                m.write16(116, agcmem.cpu_of(22646))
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
        if pc == 22647:  # 161: STORE  COF
            nxt = 22648
            try:
                m.write16(116, agcmem.cpu_of(22647))
                m.write_raw(2097151, 0)
                t_p = 1762
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071187:  # 120: (VAD)
            nxt = 1071188
            try:
                m.write16(116, agcmem.cpu_of(22613))
                m.write_raw(2097151, 0)
                t_p = 1718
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
        if pc == 1071191:  # 125: (VLOAD)
            nxt = 1071192
            try:
                m.write16(116, agcmem.cpu_of(22616))
                m.write_raw(2097151, 0)
                t_p = 1819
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
        if pc == 1071193:  # 127: (VSR1)
            nxt = 1071194
            try:
                m.write16(116, agcmem.cpu_of(22618))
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
        if pc == 1071195:  # 129: (VLOAD)
            nxt = 1071196
            try:
                m.write16(116, agcmem.cpu_of(22620))
                m.write_raw(2097151, 0)
                t_p = 1825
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
        if pc == 1071197:  # 131: (VSR1)
            nxt = 1071198
            try:
                m.write16(116, agcmem.cpu_of(22622))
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
        if pc == 1071200:  # 138: (SR1)
            nxt = 1071201
            try:
                m.write16(116, agcmem.cpu_of(22625))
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
        if pc == 1071202:  # 140: (DSU)
            nxt = 1071203
            try:
                m.write16(116, agcmem.cpu_of(22628))
                m.write_raw(2097151, 0)
                t_p = 1742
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
        if pc == 1071205:  # 143: (PDDL)
            nxt = 1071206
            try:
                m.write16(116, agcmem.cpu_of(22631))
                m.write_raw(2097151, 0)
                t_p = 1734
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
        if pc == 1071208:  # 146: (DDV)
            nxt = 1071209
            try:
                m.write16(116, agcmem.cpu_of(22634))
                m.write_raw(2097151, 0)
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
        if pc == 1071211:  # 149: (PDDL)
            nxt = 1071212
            try:
                m.write16(116, agcmem.cpu_of(22636))
                m.write_raw(2097151, 0)
                t_p = 1726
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
        if pc == 1071213:  # 151: (DDV)
            nxt = 1071214
            try:
                m.write16(116, agcmem.cpu_of(22639))
                m.write_raw(2097151, 0)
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
        if pc == 1071216:  # 154: (PDDL)
            nxt = 1071217
            try:
                m.write16(116, agcmem.cpu_of(22641))
                m.write_raw(2097151, 0)
                t_p = 1718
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
        if pc == 1071218:  # 156: (DDV)
            nxt = 1071219
            try:
                m.write16(116, agcmem.cpu_of(22644))
                m.write_raw(2097151, 0)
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
        if pc == 1071221:  # 159: (VDEF)
            nxt = 1071222
            try:
                m.write16(116, agcmem.cpu_of(22645))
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

def COFMAXGO(m, pc):
    """Colossus237.ANGLFIND.COFMAXGO"""
    while True:
        if pc == 22648:  # 165: DLOAD DSU
            nxt = 22649
            try:
                m.write16(116, agcmem.cpu_of(22649))
                m.write_raw(2097151, 1071224)
                t_p = 1762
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
        if pc == 22651:  # 168: BMN DLOAD
            nxt = 22652
            try:
                m.write16(116, agcmem.cpu_of(22652))
                m.write_raw(2097151, 1071227)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 22659
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1071227
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22654:  # 171: DSU BMN
            nxt = 22655
            try:
                m.write16(116, agcmem.cpu_of(22655))
                m.write_raw(2097151, 1071230)
                t_p = 1766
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
        if pc == 22657:  # 175: GOTO
            nxt = 22658
            try:
                m.write16(116, agcmem.cpu_of(22658))
                m.write_raw(2097151, 0)
                t_j = 22684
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
        if pc == 1071224:  # 165: (DSU)
            nxt = 1071225
            try:
                m.write16(116, agcmem.cpu_of(22650))
                m.write_raw(2097151, 0)
                t_p = 1764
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
        if pc == 1071227:  # 168: (DLOAD)
            nxt = 1071228
            try:
                m.write16(116, agcmem.cpu_of(22653))
                m.write_raw(2097151, 0)
                t_p = 1762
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
        if pc == 1071230:  # 171: (BMN)
            nxt = 1071231
            try:
                m.write16(116, agcmem.cpu_of(22656))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 22704
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 22657
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def COMP12(m, pc):
    """Colossus237.ANGLFIND.COMP12"""
    while True:
        if pc == 22659:  # 177: DLOAD DSU
            nxt = 22660
            try:
                m.write16(116, agcmem.cpu_of(22660))
                m.write_raw(2097151, 1071235)
                t_p = 1764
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
        if pc == 22662:  # 180: BMN
            nxt = 22663
            try:
                m.write16(116, agcmem.cpu_of(22663))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 22704
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 22664
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071235:  # 177: (DSU)
            nxt = 1071236
            try:
                m.write16(116, agcmem.cpu_of(22661))
                m.write_raw(2097151, 0)
                t_p = 1766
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

def METHOD2(m, pc):
    """Colossus237.ANGLFIND.METHOD2"""
    while True:
        if pc == 22664:  # 183: DLOAD BPL
            nxt = 22665
            try:
                m.write16(116, agcmem.cpu_of(22665))
                m.write_raw(2097151, 1071240)
                t_p = 1738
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
        if pc == 22667:  # 186: VLOAD VCOMP
            nxt = 22668
            try:
                m.write16(116, agcmem.cpu_of(22668))
                m.write_raw(2097151, 1071243)
                t_p = 1762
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
        if pc == 22669:  # 188: STORE  COF
            nxt = 22670
            try:
                m.write16(116, agcmem.cpu_of(22669))
                m.write_raw(2097151, 0)
                t_p = 1762
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071240:  # 183: (BPL)
            nxt = 1071241
            try:
                m.write16(116, agcmem.cpu_of(22666))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 22670
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 22667
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071243:  # 186: (VCOMP)
            nxt = 1071244
            try:
                m.write16(116, agcmem.cpu_of(22668))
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

def U2POS(m, pc):
    """Colossus237.ANGLFIND.U2POS"""
    while True:
        if pc == 22670:  # 189: DLOAD BPL
            nxt = 22671
            try:
                m.write16(116, agcmem.cpu_of(22671))
                m.write_raw(2097151, 1071246)
                t_p = 1720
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
        if pc == 22673:  # 192: DLOAD DCOMP
            nxt = 22674
            try:
                m.write16(116, agcmem.cpu_of(22674))
                m.write_raw(2097151, 1071249)
                t_p = 1762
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
        if pc == 22675:  # 194: STORE  COF
            nxt = 22676
            try:
                m.write16(116, agcmem.cpu_of(22675))
                m.write_raw(2097151, 0)
                t_p = 1762
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071246:  # 189: (BPL)
            nxt = 1071247
            try:
                m.write16(116, agcmem.cpu_of(22672))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 22676
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 22673
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071249:  # 192: (DCOMP)
            nxt = 1071250
            try:
                m.write16(116, agcmem.cpu_of(22674))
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

def OKU21(m, pc):
    """Colossus237.ANGLFIND.OKU21"""
    while True:
        if pc == 22676:  # 195: DLOAD BPL
            nxt = 22677
            try:
                m.write16(116, agcmem.cpu_of(22677))
                m.write_raw(2097151, 1071252)
                t_p = 1728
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
        if pc == 22679:  # 198: DLOAD DCOMP
            nxt = 22680
            try:
                m.write16(116, agcmem.cpu_of(22680))
                m.write_raw(2097151, 1071255)
                t_p = 1766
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
        if pc == 22681:  # 200: STORE  COF +4
            nxt = 22682
            try:
                m.write16(116, agcmem.cpu_of(22681))
                m.write_raw(2097151, 0)
                t_p = 1766
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22682:  # 201: GOTO
            nxt = 22683
            try:
                m.write16(116, agcmem.cpu_of(22683))
                m.write_raw(2097151, 0)
                t_j = 23006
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
        if pc == 1071252:  # 195: (BPL)
            nxt = 1071253
            try:
                m.write16(116, agcmem.cpu_of(22678))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 23006
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 22679
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071255:  # 198: (DCOMP)
            nxt = 1071256
            try:
                m.write16(116, agcmem.cpu_of(22680))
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

def METHOD1(m, pc):
    """Colossus237.ANGLFIND.METHOD1"""
    while True:
        if pc == 22684:  # 203: DLOAD BPL
            nxt = 22685
            try:
                m.write16(116, agcmem.cpu_of(22685))
                m.write_raw(2097151, 1071260)
                t_p = 1736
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
        if pc == 22687:  # 206: VLOAD VCOMP
            nxt = 22688
            try:
                m.write16(116, agcmem.cpu_of(22688))
                m.write_raw(2097151, 1071263)
                t_p = 1762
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
        if pc == 22689:  # 208: STORE  COF
            nxt = 22690
            try:
                m.write16(116, agcmem.cpu_of(22689))
                m.write_raw(2097151, 0)
                t_p = 1762
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071260:  # 203: (BPL)
            nxt = 1071261
            try:
                m.write16(116, agcmem.cpu_of(22686))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 22690
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 22687
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071263:  # 206: (VCOMP)
            nxt = 1071264
            try:
                m.write16(116, agcmem.cpu_of(22688))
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

def U1POS(m, pc):
    """Colossus237.ANGLFIND.U1POS"""
    while True:
        if pc == 22690:  # 209: DLOAD BPL
            nxt = 22691
            try:
                m.write16(116, agcmem.cpu_of(22691))
                m.write_raw(2097151, 1071266)
                t_p = 1720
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
        if pc == 22693:  # 212: DLOAD DCOMP
            nxt = 22694
            try:
                m.write16(116, agcmem.cpu_of(22694))
                m.write_raw(2097151, 1071269)
                t_p = 1764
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
        if pc == 22695:  # 214: STORE  COF +2
            nxt = 22696
            try:
                m.write16(116, agcmem.cpu_of(22695))
                m.write_raw(2097151, 0)
                t_p = 1764
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071266:  # 209: (BPL)
            nxt = 1071267
            try:
                m.write16(116, agcmem.cpu_of(22692))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 22696
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 22693
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071269:  # 212: (DCOMP)
            nxt = 1071270
            try:
                m.write16(116, agcmem.cpu_of(22694))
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

def OKU12(m, pc):
    """Colossus237.ANGLFIND.OKU12"""
    while True:
        if pc == 22696:  # 215: DLOAD BPL
            nxt = 22697
            try:
                m.write16(116, agcmem.cpu_of(22697))
                m.write_raw(2097151, 1071272)
                t_p = 1722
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
        if pc == 22699:  # 218: DLOAD DCOMP
            nxt = 22700
            try:
                m.write16(116, agcmem.cpu_of(22700))
                m.write_raw(2097151, 1071275)
                t_p = 1766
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
        if pc == 22701:  # 220: STORE  COF +4
            nxt = 22702
            try:
                m.write16(116, agcmem.cpu_of(22701))
                m.write_raw(2097151, 0)
                t_p = 1766
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22702:  # 221: GOTO
            nxt = 22703
            try:
                m.write16(116, agcmem.cpu_of(22703))
                m.write_raw(2097151, 0)
                t_j = 23006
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
        if pc == 1071272:  # 215: (BPL)
            nxt = 1071273
            try:
                m.write16(116, agcmem.cpu_of(22698))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 23006
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 22699
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071275:  # 218: (DCOMP)
            nxt = 1071276
            try:
                m.write16(116, agcmem.cpu_of(22700))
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

def METHOD3(m, pc):
    """Colossus237.ANGLFIND.METHOD3"""
    while True:
        if pc == 22704:  # 223: DLOAD BPL
            nxt = 22705
            try:
                m.write16(116, agcmem.cpu_of(22705))
                m.write_raw(2097151, 1071280)
                t_p = 1740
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
        if pc == 22707:  # 227: VLOAD VCOMP
            nxt = 22708
            try:
                m.write16(116, agcmem.cpu_of(22708))
                m.write_raw(2097151, 1071283)
                t_p = 1762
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
        if pc == 22709:  # 229: STORE  COF
            nxt = 22710
            try:
                m.write16(116, agcmem.cpu_of(22709))
                m.write_raw(2097151, 0)
                t_p = 1762
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071280:  # 223: (BPL)
            nxt = 1071281
            try:
                m.write16(116, agcmem.cpu_of(22706))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 22710
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 22707
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071283:  # 227: (VCOMP)
            nxt = 1071284
            try:
                m.write16(116, agcmem.cpu_of(22708))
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

def U3POS(m, pc):
    """Colossus237.ANGLFIND.U3POS"""
    while True:
        if pc == 22710:  # 230: DLOAD BPL
            nxt = 22711
            try:
                m.write16(116, agcmem.cpu_of(22711))
                m.write_raw(2097151, 1071286)
                t_p = 1722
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
        if pc == 22713:  # 233: DLOAD DCOMP
            nxt = 22714
            try:
                m.write16(116, agcmem.cpu_of(22714))
                m.write_raw(2097151, 1071289)
                t_p = 1762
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
        if pc == 22715:  # 235: STORE  COF
            nxt = 22716
            try:
                m.write16(116, agcmem.cpu_of(22715))
                m.write_raw(2097151, 0)
                t_p = 1762
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071286:  # 230: (BPL)
            nxt = 1071287
            try:
                m.write16(116, agcmem.cpu_of(22712))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 22716
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 22713
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071289:  # 233: (DCOMP)
            nxt = 1071290
            try:
                m.write16(116, agcmem.cpu_of(22714))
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

def OKU31(m, pc):
    """Colossus237.ANGLFIND.OKU31"""
    while True:
        if pc == 22716:  # 236: DLOAD BPL
            nxt = 22717
            try:
                m.write16(116, agcmem.cpu_of(22717))
                m.write_raw(2097151, 1071292)
                t_p = 1728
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
        if pc == 22719:  # 239: DLOAD DCOMP
            nxt = 22720
            try:
                m.write16(116, agcmem.cpu_of(22720))
                m.write_raw(2097151, 1071295)
                t_p = 1764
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
        if pc == 22721:  # 241: STORE  COF +2
            nxt = 22722
            try:
                m.write16(116, agcmem.cpu_of(22721))
                m.write_raw(2097151, 0)
                t_p = 1764
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22722:  # 242: GOTO
            nxt = 22723
            try:
                m.write16(116, agcmem.cpu_of(22723))
                m.write_raw(2097151, 0)
                t_j = 23006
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
        if pc == 1071292:  # 236: (BPL)
            nxt = 1071293
            try:
                m.write16(116, agcmem.cpu_of(22718))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 23006
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 22719
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071295:  # 239: (DCOMP)
            nxt = 1071296
            try:
                m.write16(116, agcmem.cpu_of(22720))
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

def DELCOMP(m, pc):
    """Colossus237.ANGLFIND.DELCOMP"""
    while True:
        if pc == 22872:  # 432: SETPD PUSH
            nxt = 22873
            try:
                m.write16(116, agcmem.cpu_of(22873))
                m.write_raw(2097151, 1071448)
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
        if pc == 22874:  # 434: SIN PDDL
            nxt = 22875
            try:
                m.write16(116, agcmem.cpu_of(22874))
                m.write_raw(2097151, 1071450)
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
        if pc == 22875:  # 435: COS PUSH
            nxt = 22876
            try:
                m.write16(116, agcmem.cpu_of(22875))
                m.write_raw(2097151, 1071451)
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
        if pc == 22876:  # 436: SR2 PDDL
            nxt = 22877
            try:
                m.write16(116, agcmem.cpu_of(22876))
                m.write_raw(2097151, 1071452)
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
        if pc == 22877:  # 437: BDSU BOVB
            nxt = 22878
            try:
                m.write16(116, agcmem.cpu_of(22878))
                m.write_raw(2097151, 1071453)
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
        if pc == 22880:  # 443: PDDL
            nxt = 22881
            try:
                m.write16(116, agcmem.cpu_of(22881))
                m.write_raw(2097151, 0)
                t_p = 1762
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
        if pc == 22882:  # 445: DSQ DMP
            nxt = 22883
            try:
                m.write16(116, agcmem.cpu_of(22882))
                m.write_raw(2097151, 1071458)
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
        if pc == 22884:  # 447: DAD SL3
            nxt = 22885
            try:
                m.write16(116, agcmem.cpu_of(22885))
                m.write_raw(2097151, 1071460)
                t_p = nat.work(2, m.read16(80), 45)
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
        if pc == 22886:  # 450: BOVB
            nxt = 22887
            try:
                m.write16(116, agcmem.cpu_of(22887))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 22888
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(22887))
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
        if pc == 22888:  # 452: STODL  DEL
            nxt = 22889
            try:
                m.write16(116, agcmem.cpu_of(22888))
                m.write_raw(2097151, 1071464)
                t_p = 1813
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22890:  # 454: DSQ DMP
            nxt = 22891
            try:
                m.write16(116, agcmem.cpu_of(22890))
                m.write_raw(2097151, 1071466)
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
        if pc == 22892:  # 456: DAD SL3
            nxt = 22893
            try:
                m.write16(116, agcmem.cpu_of(22893))
                m.write_raw(2097151, 1071468)
                t_p = nat.work(2, m.read16(80), 45)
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
        if pc == 22894:  # 458: BOVB
            nxt = 22895
            try:
                m.write16(116, agcmem.cpu_of(22895))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 22896
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(22895))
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
        if pc == 22896:  # 460: STODL  DEL +8D
            nxt = 22897
            try:
                m.write16(116, agcmem.cpu_of(22896))
                m.write_raw(2097151, 1071472)
                t_p = 1821
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22898:  # 462: DSQ DMP
            nxt = 22899
            try:
                m.write16(116, agcmem.cpu_of(22898))
                m.write_raw(2097151, 1071474)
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
        if pc == 22900:  # 464: DAD SL3
            nxt = 22901
            try:
                m.write16(116, agcmem.cpu_of(22901))
                m.write_raw(2097151, 1071476)
                t_p = nat.work(2, m.read16(80), 45)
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
        if pc == 22902:  # 466: BOVB
            nxt = 22903
            try:
                m.write16(116, agcmem.cpu_of(22903))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 22904
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(22903))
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
        if pc == 22904:  # 468: STORE  DEL +16D
            nxt = 22905
            try:
                m.write16(116, agcmem.cpu_of(22904))
                m.write_raw(2097151, 0)
                t_p = 1829
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22905:  # 472: DLOAD DMP
            nxt = 22906
            try:
                m.write16(116, agcmem.cpu_of(22906))
                m.write_raw(2097151, 1071481)
                t_p = 1762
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
        if pc == 22908:  # 475: DMP SL1
            nxt = 22909
            try:
                m.write16(116, agcmem.cpu_of(22909))
                m.write_raw(2097151, 1071484)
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
        if pc == 22910:  # 477: PDDL DMP
            nxt = 22911
            try:
                m.write16(116, agcmem.cpu_of(22911))
                m.write_raw(2097151, 1071486)
                t_p = 1766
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
        if pc == 22913:  # 480: PUSH DAD
            nxt = 22914
            try:
                m.write16(116, agcmem.cpu_of(22913))
                m.write_raw(2097151, 1071489)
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
        if pc == 22915:  # 482: SL2 BOVB
            nxt = 22916
            try:
                m.write16(116, agcmem.cpu_of(22915))
                m.write_raw(2097151, 1071491)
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
        if pc == 22917:  # 484: STODL  DEL +6
            nxt = 22918
            try:
                m.write16(116, agcmem.cpu_of(22917))
                m.write_raw(2097151, 1071493)
                t_p = 1819
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22918:  # 485: BDSU SL2
            nxt = 22919
            try:
                m.write16(116, agcmem.cpu_of(22918))
                m.write_raw(2097151, 1071494)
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
        if pc == 22919:  # 486: BOVB
            nxt = 22920
            try:
                m.write16(116, agcmem.cpu_of(22920))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 22921
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(22920))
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
        if pc == 22921:  # 488: STODL  DEL +2
            nxt = 22922
            try:
                m.write16(116, agcmem.cpu_of(22921))
                m.write_raw(2097151, 1071497)
                t_p = 1815
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22923:  # 490: DMP DMP
            nxt = 22924
            try:
                m.write16(116, agcmem.cpu_of(22924))
                m.write_raw(2097151, 1071499)
                t_p = 1766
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
        if pc == 22926:  # 493: SL1 PDDL
            nxt = 22927
            try:
                m.write16(116, agcmem.cpu_of(22926))
                m.write_raw(2097151, 1071502)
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
        if pc == 22928:  # 495: DMP PUSH
            nxt = 22929
            try:
                m.write16(116, agcmem.cpu_of(22929))
                m.write_raw(2097151, 1071504)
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
        if pc == 22930:  # 497: DAD SL2
            nxt = 22931
            try:
                m.write16(116, agcmem.cpu_of(22931))
                m.write_raw(2097151, 1071506)
                t_p = nat.work(6, m.read16(80), 45)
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
        if pc == 22932:  # 500: BOVB
            nxt = 22933
            try:
                m.write16(116, agcmem.cpu_of(22933))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 22934
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(22933))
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
        if pc == 22934:  # 502: STODL  DEL +4
            nxt = 22935
            try:
                m.write16(116, agcmem.cpu_of(22934))
                m.write_raw(2097151, 1071510)
                t_p = 1817
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22935:  # 503: BDSU SL2
            nxt = 22936
            try:
                m.write16(116, agcmem.cpu_of(22935))
                m.write_raw(2097151, 1071511)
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
        if pc == 22936:  # 504: BOVB
            nxt = 22937
            try:
                m.write16(116, agcmem.cpu_of(22937))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 22938
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(22937))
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
        if pc == 22938:  # 506: STODL  DEL +12D
            nxt = 22939
            try:
                m.write16(116, agcmem.cpu_of(22938))
                m.write_raw(2097151, 1071514)
                t_p = 1825
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22940:  # 508: DMP DMP
            nxt = 22941
            try:
                m.write16(116, agcmem.cpu_of(22941))
                m.write_raw(2097151, 1071516)
                t_p = 1766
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
        if pc == 22943:  # 511: SL1 PDDL
            nxt = 22944
            try:
                m.write16(116, agcmem.cpu_of(22943))
                m.write_raw(2097151, 1071519)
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
        if pc == 22945:  # 513: DMP PUSH
            nxt = 22946
            try:
                m.write16(116, agcmem.cpu_of(22946))
                m.write_raw(2097151, 1071521)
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
        if pc == 22947:  # 515: DAD SL2
            nxt = 22948
            try:
                m.write16(116, agcmem.cpu_of(22948))
                m.write_raw(2097151, 1071523)
                t_p = nat.work(6, m.read16(80), 45)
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
        if pc == 22949:  # 517: BOVB
            nxt = 22950
            try:
                m.write16(116, agcmem.cpu_of(22950))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 22951
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(22950))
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
        if pc == 22951:  # 519: STODL  DEL +14D
            nxt = 22952
            try:
                m.write16(116, agcmem.cpu_of(22951))
                m.write_raw(2097151, 1071527)
                t_p = 1827
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22952:  # 520: BDSU SL2
            nxt = 22953
            try:
                m.write16(116, agcmem.cpu_of(22952))
                m.write_raw(2097151, 1071528)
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
        if pc == 22953:  # 521: BOVB
            nxt = 22954
            try:
                m.write16(116, agcmem.cpu_of(22954))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 22955
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(22954))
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
        if pc == 22955:  # 523: STORE  DEL +10D
            nxt = 22956
            try:
                m.write16(116, agcmem.cpu_of(22955))
                m.write_raw(2097151, 0)
                t_p = 1823
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22956:  # 524: RVQ
            nxt = 22957
            try:
                m.write16(116, agcmem.cpu_of(22956))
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
        if pc == 1071448:  # 432: (PUSH)
            nxt = 1071449
            try:
                m.write16(116, agcmem.cpu_of(22873))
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
        if pc == 1071450:  # 434: (PDDL)
            nxt = 1071451
            try:
                m.write16(116, agcmem.cpu_of(22874))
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
        if pc == 1071451:  # 435: (PUSH)
            nxt = 1071452
            try:
                m.write16(116, agcmem.cpu_of(22875))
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
        if pc == 1071452:  # 436: (PDDL)
            nxt = 1071453
            try:
                m.write16(116, agcmem.cpu_of(22876))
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
        if pc == 1071453:  # 437: (BOVB)
            nxt = 1071454
            try:
                m.write16(116, agcmem.cpu_of(22879))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 22880
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(22879))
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
        if pc == 1071458:  # 445: (DMP)
            nxt = 1071459
            try:
                m.write16(116, agcmem.cpu_of(22883))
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
        if pc == 1071460:  # 447: (SL3)
            nxt = 1071461
            try:
                m.write16(116, agcmem.cpu_of(22885))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(68))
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
        if pc == 1071464:  # 452: (DLOAD)
            nxt = 1071465
            try:
                m.write16(116, agcmem.cpu_of(22889))
                m.write_raw(2097151, 0)
                t_p = 1764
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
        if pc == 1071466:  # 454: (DMP)
            nxt = 1071467
            try:
                m.write16(116, agcmem.cpu_of(22891))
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
        if pc == 1071468:  # 456: (SL3)
            nxt = 1071469
            try:
                m.write16(116, agcmem.cpu_of(22893))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(68))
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
        if pc == 1071472:  # 460: (DLOAD)
            nxt = 1071473
            try:
                m.write16(116, agcmem.cpu_of(22897))
                m.write_raw(2097151, 0)
                t_p = 1766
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
        if pc == 1071474:  # 462: (DMP)
            nxt = 1071475
            try:
                m.write16(116, agcmem.cpu_of(22899))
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
        if pc == 1071476:  # 464: (SL3)
            nxt = 1071477
            try:
                m.write16(116, agcmem.cpu_of(22901))
                m.write_raw(2097151, 0)
                m.write16(0, ones.ext16(68))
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
        if pc == 1071481:  # 472: (DMP)
            nxt = 1071482
            try:
                m.write16(116, agcmem.cpu_of(22907))
                m.write_raw(2097151, 0)
                t_p = 1764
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
        if pc == 1071484:  # 475: (SL1)
            nxt = 1071485
            try:
                m.write16(116, agcmem.cpu_of(22909))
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
        if pc == 1071486:  # 477: (DMP)
            nxt = 1071487
            try:
                m.write16(116, agcmem.cpu_of(22912))
                m.write_raw(2097151, 0)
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
        if pc == 1071489:  # 480: (DAD)
            nxt = 1071490
            try:
                m.write16(116, agcmem.cpu_of(22914))
                m.write_raw(2097151, 0)
                t_p = nat.work(6, m.read16(80), 45)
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
        if pc == 1071491:  # 482: (BOVB)
            nxt = 1071492
            try:
                m.write16(116, agcmem.cpu_of(22916))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 22917
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    m.write16(116, agcmem.cpu_of(22916))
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
        if pc == 1071493:  # 484: (DLOAD)
            nxt = 1071494
            try:
                m.write16(116, agcmem.cpu_of(22917))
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
        if pc == 1071494:  # 485: (SL2)
            nxt = 1071495
            try:
                m.write16(116, agcmem.cpu_of(22918))
                m.write_raw(2097151, 0)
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
        if pc == 1071497:  # 488: (DLOAD)
            nxt = 1071498
            try:
                m.write16(116, agcmem.cpu_of(22922))
                m.write_raw(2097151, 0)
                t_p = 1762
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
        if pc == 1071499:  # 490: (DMP)
            nxt = 1071500
            try:
                m.write16(116, agcmem.cpu_of(22925))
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
        if pc == 1071502:  # 493: (PDDL)
            nxt = 1071503
            try:
                m.write16(116, agcmem.cpu_of(22927))
                m.write_raw(2097151, 0)
                t_p = 1764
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
        if pc == 1071504:  # 495: (PUSH)
            nxt = 1071505
            try:
                m.write16(116, agcmem.cpu_of(22929))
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
        if pc == 1071506:  # 497: (SL2)
            nxt = 1071507
            try:
                m.write16(116, agcmem.cpu_of(22931))
                m.write_raw(2097151, 0)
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
        if pc == 1071510:  # 502: (DLOAD)
            nxt = 1071511
            try:
                m.write16(116, agcmem.cpu_of(22934))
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
        if pc == 1071511:  # 503: (SL2)
            nxt = 1071512
            try:
                m.write16(116, agcmem.cpu_of(22935))
                m.write_raw(2097151, 0)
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
        if pc == 1071514:  # 506: (DLOAD)
            nxt = 1071515
            try:
                m.write16(116, agcmem.cpu_of(22939))
                m.write_raw(2097151, 0)
                t_p = 1764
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
        if pc == 1071516:  # 508: (DMP)
            nxt = 1071517
            try:
                m.write16(116, agcmem.cpu_of(22942))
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
        if pc == 1071519:  # 511: (PDDL)
            nxt = 1071520
            try:
                m.write16(116, agcmem.cpu_of(22944))
                m.write_raw(2097151, 0)
                t_p = 1762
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
        if pc == 1071521:  # 513: (PUSH)
            nxt = 1071522
            try:
                m.write16(116, agcmem.cpu_of(22946))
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
        if pc == 1071523:  # 515: (SL2)
            nxt = 1071524
            try:
                m.write16(116, agcmem.cpu_of(22948))
                m.write_raw(2097151, 0)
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
        if pc == 1071527:  # 519: (DLOAD)
            nxt = 1071528
            try:
                m.write16(116, agcmem.cpu_of(22951))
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
        if pc == 1071528:  # 520: (SL2)
            nxt = 1071529
            try:
                m.write16(116, agcmem.cpu_of(22952))
                m.write_raw(2097151, 0)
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
        return pc

def NOGOM2(m, pc):
    """Colossus237.ANGLFIND.NOGOM2"""
    while True:
        if pc == 22997:  # 602: INHINT
            nxt = 22998
            try:
                m.charge(1)
                m.effect('interrupts', 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 22998:  # 603: TC ZEROEROR
            nxt = 22999
            try:
                m.charge(1)
                m.write16(2, 1495)
                nxt = m.jump(m.addr(1722))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NOGIMLOC(m, pc):
    """Colossus237.GIMBAL_LOCK_AVOIDANCE.NOGIMLOC"""
    while True:
        if pc == 23006:  # 28: SET
            nxt = 23007
            try:
                m.write16(116, agcmem.cpu_of(23007))
                m.write_raw(2097151, 0)
                t_w = m.read16(62)
                t_on = ones.eq(ones.and16(t_w, 4), 4)
                m.write16(62, ones.or16(t_w, 4))
                nxt = 23008
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def WCALC(m, pc):
    """Colossus237.GIMBAL_LOCK_AVOIDANCE.WCALC"""
    while True:
        if pc == 23008:  # 30: LXC,1 DLOAD*
            nxt = 23009
            try:
                m.write16(116, agcmem.cpu_of(23009))
                m.write_raw(2097151, 1071584)
                t_p = 600
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(ones.corr15(m.read16(agcmem.cpu_of(t_p))))))
                nxt = 1071584
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23011:  # 33: SR4 CALL
            nxt = 23012
            try:
                m.write16(116, agcmem.cpu_of(23011))
                m.write_raw(2097151, 1071587)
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
        if pc == 23013:  # 36: DLOAD* VXSC
            nxt = 23014
            try:
                m.write16(116, agcmem.cpu_of(23014))
                m.write_raw(2097151, 1071589)
                t_p = nat.work(nat.sub(23033, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 23016:  # 39: MXV
            nxt = 23017
            try:
                m.write16(116, agcmem.cpu_of(23017))
                m.write_raw(2097151, 0)
                t_p = 23043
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
        if pc == 23018:  # 41: STODL  BRATE
            nxt = 23019
            try:
                m.write16(116, agcmem.cpu_of(23018))
                m.write_raw(2097151, 1071594)
                t_p = 1736
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23020:  # 43: DMP DDV*
            nxt = 23021
            try:
                m.write16(116, agcmem.cpu_of(23021))
                m.write_raw(2097151, 1071596)
                t_p = 23041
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
        if pc == 23023:  # 46: SR
            nxt = 23024
            try:
                m.write16(116, agcmem.cpu_of(23024))
                m.write_raw(2097151, 0)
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
        if pc == 23025:  # 48: STOVL  TM
            nxt = 23026
            try:
                m.write16(116, agcmem.cpu_of(23025))
                m.write_raw(2097151, 1071601)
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
        if pc == 23027:  # 50: VXSC
            nxt = 23028
            try:
                m.write16(116, agcmem.cpu_of(23028))
                m.write_raw(2097151, 0)
                t_p = 23061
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
        if pc == 23029:  # 52: STORE  BIASTEMP
            nxt = 23030
            try:
                m.write16(116, agcmem.cpu_of(23029))
                m.write_raw(2097151, 0)
                t_p = 1724
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23030:  # 54: SETGO
            nxt = 23031
            try:
                m.write16(116, agcmem.cpu_of(23032))
                m.write_raw(2097151, 0)
                t_w = m.read16(62)
                t_on = ones.eq(ones.and16(t_w, 2), 2)
                m.write16(62, ones.or16(t_w, 2))
                t_j = 23067
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                m.write16(117, m.read16(6))
                nxt = t_j
                raise _Out
                nxt = 23033
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1071584:  # 30: (DLOAD)
            nxt = 1071585
            try:
                m.write16(116, agcmem.cpu_of(23010))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(23033, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 1071587:  # 33: (CALL)
            nxt = 1071588
            try:
                m.write16(116, agcmem.cpu_of(23012))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(23013)))
                t_j = 22872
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
        if pc == 1071589:  # 36: (VXSC)
            nxt = 1071590
            try:
                m.write16(116, agcmem.cpu_of(23015))
                m.write_raw(2097151, 0)
                t_p = 1762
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
        if pc == 1071594:  # 41: (DLOAD)
            nxt = 1071595
            try:
                m.write16(116, agcmem.cpu_of(23019))
                m.write_raw(2097151, 0)
                t_p = 1780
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
        if pc == 1071596:  # 43: (DDV)
            nxt = 1071597
            try:
                m.write16(116, agcmem.cpu_of(23022))
                m.write_raw(2097151, 0)
                t_p = nat.work(nat.sub(23033, nat.val15(ones.corr15(m.read16(nat.add(m.read16(80), 38))))), m.read16(80), 45)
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
        if pc == 1071601:  # 48: (VLOAD)
            nxt = 1071602
            try:
                m.write16(116, agcmem.cpu_of(23026))
                m.write_raw(2097151, 0)
                t_p = 1736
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

def NEWANGL_40_aog(m, pc):
    """Colossus237.KALCMANU_STEERING.NEWANGL@aog"""
    while True:
        if pc == 23073:  # 45: STOVL  MIS +12D
            nxt = 23074
            try:
                m.write16(116, agcmem.cpu_of(23073))
                m.write_raw(2097151, 1071649)
                t_p = 1756
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23075:  # 47: STOVL  MIS +6D
            nxt = 23076
            try:
                m.write16(116, agcmem.cpu_of(23075))
                m.write_raw(2097151, 1071651)
                t_p = 1750
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23077:  # 49: STORE  MIS
            nxt = 23078
            try:
                m.write16(116, agcmem.cpu_of(23077))
                m.write_raw(2097151, 0)
                t_p = 1744
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23083:  # 55: STORE  NCDU
            nxt = 23084
            try:
                m.write16(116, agcmem.cpu_of(23083))
                m.write_raw(2097151, 0)
                t_p = 1718
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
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

def TIMECHK(m, pc):
    """Colossus237.KALCMANU_STEERING.TIMECHK"""
    while True:
        if pc == 23117:  # 95: EXTEND
            nxt = 23118
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 23118:  # 96: DCS TIME2
            nxt = 23119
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
        if pc == 23119:  # 97: DXCH TTEMP
            nxt = 23120
            try:
                m.charge(3)
                t_h = m.read16(m.addr(954))
                t_l = m.read16(nat.add(m.addr(954), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(954), t_a)
                m.write16(nat.add(m.addr(954), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23120:  # 98: EXTEND
            nxt = 23121
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 23121:  # 99: DCA TM
            nxt = 23122
            try:
                m.charge(3)
                t_h = m.read16(m.addr(974))
                t_l = m.read16(nat.add(m.addr(974), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23122:  # 100: DAS TTEMP
            nxt = 23123
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(954), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(954)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(954), 1), t_lo)
                m.write16(m.addr(954), t_hi)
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
        if pc == 23123:  # 101: CCS TTEMP
            nxt = 23124
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(954)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 23127
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 23126
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 23125
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23124:  # 102: TC Q
            nxt = 23125
            try:
                m.charge(1)
                t_e = m.addr(2)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1621)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23125:  # 103: TCF +2
            nxt = 23126
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1623))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23126:  # 104: TCF 2NDRETRN
            nxt = 23127
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1631))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23127:  # 105: CCS TTEMP +1
            nxt = 23128
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(955)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 23131
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 23130
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 23129
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23128:  # 106: TC Q
            nxt = 23129
            try:
                m.charge(1)
                t_e = m.addr(2)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1625)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23129:  # 107: TCF MANUOFF
            nxt = 23130
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1627))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23130:  # 108: COM
            nxt = 23131
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def MANUOFF(m, pc):
    """Colossus237.KALCMANU_STEERING.MANUOFF"""
    while True:
        if pc == 23131:  # 109: AD ONESEC +1
            nxt = 23132
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1669))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23132:  # 110: EXTEND
            nxt = 23133
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 23133:  # 111: BZMF 2NDRETRN
            nxt = 23134
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1631))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23134:  # 112: INCR Q
            nxt = 23135
            try:
                m.charge(2)
                m.write16(m.addr(2), ones.add16(m.read16(m.addr(2)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def f_2NDRETRN(m, pc):
    """Colossus237.KALCMANU_STEERING.2NDRETRN"""
    while True:
        if pc == 23135:  # 113: INCR Q
            nxt = 23136
            try:
                m.charge(2)
                m.write16(m.addr(2), ones.add16(m.read16(m.addr(2)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23136:  # 114: TC Q
            nxt = 23137
            try:
                m.charge(1)
                t_e = m.addr(2)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1633)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def MANUSTAT_40_aog(m, pc):
    """Colossus237.KALCMANU_STEERING.MANUSTAT@aog"""
    while True:
        if pc == 23141:  # 120: DAS TM
            nxt = 23142
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(974), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(974)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(974), 1), t_lo)
                m.write16(m.addr(974), t_hi)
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
        if pc == 23144:  # 124: DAS TM
            nxt = 23145
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(974), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(974)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(974), 1), t_lo)
                m.write16(m.addr(974), t_hi)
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

def HIGHGAIN_40_aog(m, pc):
    """Colossus237.KALCMANU_STEERING.HIGHGAIN@aog"""
    while True:
        if pc == 23156:  # 136: DXCH BRATE
            nxt = 23157
            try:
                m.charge(3)
                t_h = m.read16(m.addr(968))
                t_l = m.read16(nat.add(m.addr(968), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(968), t_a)
                m.write16(nat.add(m.addr(968), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23158:  # 138: DXCH BRATE +2
            nxt = 23159
            try:
                m.charge(3)
                t_h = m.read16(m.addr(970))
                t_l = m.read16(nat.add(m.addr(970), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(970), t_a)
                m.write16(nat.add(m.addr(970), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23160:  # 140: DXCH BRATE +4
            nxt = 23161
            try:
                m.charge(3)
                t_h = m.read16(m.addr(972))
                t_l = m.read16(nat.add(m.addr(972), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(972), t_a)
                m.write16(nat.add(m.addr(972), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 23170:  # 150: XCH NEXTIME
            nxt = 23171
            try:
                m.charge(2)
                t_k = m.read16(m.addr(953))
                t_r = m.read16(0)
                m.write16(m.addr(953), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def MANUCALL_40_aog(m, pc):
    """Colossus237.KALCMANU_STEERING.MANUCALL@aog"""
    while True:
        if pc == 23187:  # 169: ADS NEXTIME
            nxt = 23188
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(953)))
                m.write16(0, t_s)
                m.write16(m.addr(953), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TRIMONLY(m, pc):
    """Colossus237.P40-P47.TRIMONLY"""
    while True:
        if pc == 24629:  # 92: CS BIT1
            nxt = 24630
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24630:  # 93: TS MRKRTMP
            nxt = 24631
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(805), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 24632
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24631:  # 95: CAF ZERO
            nxt = 24632
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24632:  # 96: TS CNTR
            nxt = 24633
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(807), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 24634
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24633:  # 99: CAF ONE
            nxt = 24634
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24634:  # 100: TC WAITLIST
            nxt = 24635
            try:
                m.charge(1)
                m.write16(2, 1083)
                nxt = m.jump(m.addr(2656))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24637:  # 103: CCS MRKRTMP
            nxt = 24638
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(805)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 24641
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 24640
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 24639
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24638:  # 104: CAF 18SEC
            nxt = 24639
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1251)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24639:  # 105: TCF +2
            nxt = 24640
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1089))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24640:  # 106: CAF 5SEC
            nxt = 24641
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1536)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24641:  # 107: TC BANKCALL
            nxt = 24642
            try:
                m.charge(1)
                m.write16(2, 1090)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24643:  # 109: TC 2PHSCHNG
            nxt = 24644
            try:
                m.charge(1)
                m.write16(2, 1092)
                nxt = m.jump(m.addr(2737))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TST_2c_TRIM(m, pc):
    """Colossus237.P40-P47.TST,TRIM"""
    while True:
        if pc == 24820:  # 323: CAF BIT1
            nxt = 24821
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24821:  # 324: TCF TRIMONLY +1
            nxt = 24822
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

def IGNITION(m, pc):
    """Colossus237.P40-P47.IGNITION"""
    while True:
        if pc == 24940:  # 490: CAE CDUX
            nxt = 24941
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(26)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24942:  # 492: EXTEND
            nxt = 24943
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 24943:  # 493: DCA TIME2
            nxt = 24944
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
        if pc == 24945:  # 495: CS FLAGWRD5
            nxt = 24946
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(65))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24946:  # 496: MASK BIT7
            nxt = 24947
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2500))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def IGNITION_40_v97vcntr(m, pc):
    """Colossus237.P40-P47.IGNITION@v97vcntr"""
    while True:
        if pc == 24941:  # 491: TS OGAD
            nxt = 24942
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(808), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 24943
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DOTVCON_40_omegac(m, pc):
    """Colossus237.P40-P47.DOTVCON@omegac"""
    while True:
        if pc == 24970:  # 526: TS TVCPHASE
            nxt = 24971
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(940), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 24972
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 24972:  # 528: TS TVCEXPHS
            nxt = 24973
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(945), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 24974
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def IMPLBURN(m, pc):
    """Colossus237.P40-P47.IMPLBURN"""
    while True:
        if pc == 25007:  # 576: CS BIT13
            nxt = 25008
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2494))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25008:  # 577: MASK FLAGWRD6
            nxt = 25009
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(66))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25010:  # 580: TCR E7SETTER
            nxt = 25011
            try:
                m.charge(1)
                m.write16(2, 1459)
                nxt = m.jump(m.addr(1734))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25011:  # 583: EXTEND
            nxt = 25012
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 25012:  # 584: DCA TGO
            nxt = 25013
            try:
                m.charge(3)
                t_h = m.read16(m.addr(791))
                t_l = m.read16(nat.add(m.addr(791), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25014:  # 586: EXTEND
            nxt = 25015
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 25015:  # 587: DCA TIME2
            nxt = 25016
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
        if pc == 25017:  # 590: CAE TGO +1
            nxt = 25018
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(792)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25018:  # 591: TC WAITLIST
            nxt = 25019
            try:
                m.charge(1)
                m.write16(2, 1467)
                nxt = m.jump(m.addr(2656))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25021:  # 594: TC 2PHSCHNG
            nxt = 25022
            try:
                m.charge(1)
                m.write16(2, 1470)
                nxt = m.jump(m.addr(2737))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25025:  # 599: CS BIT9
            nxt = 25026
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2498))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25026:  # 600: MASK FLAGWRD2
            nxt = 25027
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(62))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25028:  # 603: TCR E6SETTER
            nxt = 25029
            try:
                m.charge(1)
                m.write16(2, 1477)
                nxt = m.jump(m.addr(1737))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25029:  # 606: CAF ZERO
            nxt = 25030
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25031:  # 609: TCF PREPTVC
            nxt = 25032
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1406))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def IMPLBURN_40_v97vcntr(m, pc):
    """Colossus237.P40-P47.IMPLBURN@v97vcntr"""
    while True:
        if pc == 25030:  # 607: TS V97VCNTR
            nxt = 25031
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(804), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 25032
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ENGINOFF(m, pc):
    """Colossus237.P40-P47.ENGINOFF"""
    while True:
        if pc == 25032:  # 613: TCR E6SETTER
            nxt = 25033
            try:
                m.charge(1)
                m.write16(2, 1481)
                nxt = m.jump(m.addr(1737))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25033:  # 615: CAE CSMMASS
            nxt = 25034
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(828)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25034:  # 616: TS MASSTMP
            nxt = 25035
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(946), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 25036
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25035:  # 617: TC 2PHSCHNG
            nxt = 25036
            try:
                m.charge(1)
                m.write16(2, 1484)
                nxt = m.jump(m.addr(2737))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P61_2e_4(m, pc):
    """Colossus237.P61-P67.P61·4"""
    while True:
        if pc == 26781:  # 82: ZL
            nxt = 26782
            try:
                m.charge(2)
                m.write16(1, 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26782:  # 83: CCS HEADSUP
            nxt = 26783
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(982)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 26786
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 26785
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 26784
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26783:  # 84: CA BIT14
            nxt = 26784
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2493)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26784:  # 85: NOOP
            nxt = 26785
            try:
                m.charge(1)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26785:  # 86: DXCH ROLLC
            nxt = 26786
            try:
                m.charge(3)
                t_h = m.read16(m.addr(973))
                t_l = m.read16(nat.add(m.addr(973), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(973), t_a)
                m.write16(nat.add(m.addr(973), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26786:  # 88: TC INTPRET
            nxt = 26787
            try:
                m.charge(1)
                m.write16(2, 1187)
                nxt = m.jump(m.addr(3078))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P62_2e_1(m, pc):
    """Colossus237.P61-P67.P62·1"""
    while True:
        if pc == 26850:  # 206: CA V06N61
            nxt = 26851
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1300)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26851:  # 213: TC BANKCALL
            nxt = 26852
            try:
                m.charge(1)
                m.write16(2, 1252)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26853:  # 215: TC -3
            nxt = 26854
            try:
                m.charge(1)
                m.write16(2, 1254)
                nxt = m.jump(m.addr(1250))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26854:  # 216: TC +2
            nxt = 26855
            try:
                m.charge(1)
                m.write16(2, 1255)
                nxt = m.jump(m.addr(1256))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26855:  # 217: TC -5
            nxt = 26856
            try:
                m.charge(1)
                m.write16(2, 1256)
                nxt = m.jump(m.addr(1250))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26856:  # 219: TC PHASCHNG
            nxt = 26857
            try:
                m.charge(1)
                m.write16(2, 1257)
                nxt = m.jump(m.addr(2753))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26858:  # 224: CCS HEADSUP
            nxt = 26859
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(982)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 26862
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 26861
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 26860
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26859:  # 225: CA BIT14
            nxt = 26860
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2493)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26860:  # 226: NOOP
            nxt = 26861
            try:
                m.charge(1)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26861:  # 227: TS ROLLC
            nxt = 26862
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(973), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26863
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26862:  # 228: CA ALFAPAD
            nxt = 26863
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(777)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26863:  # 229: ZL
            nxt = 26864
            try:
                m.charge(2)
                m.write16(1, 0)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26864:  # 230: DXCH ALFACOM
            nxt = 26865
            try:
                m.charge(3)
                t_h = m.read16(m.addr(899))
                t_l = m.read16(nat.add(m.addr(899), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(899), t_a)
                m.write16(nat.add(m.addr(899), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26865:  # 232: CA ONE
            nxt = 26866
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26866:  # 233: TS P63FLAG
            nxt = 26867
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(983), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26868
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26867:  # 235: CA V06N22
            nxt = 26868
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2533)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26868:  # 236: TS ENTRYVN
            nxt = 26869
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(691), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26870
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26869:  # 238: TC UPFLAG
            nxt = 26870
            try:
                m.charge(1)
                m.write16(2, 1270)
                nxt = m.jump(m.addr(2845))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26871:  # 243: CS CMDAPMOD
            nxt = 26872
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(960))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26872:  # 244: MASK ONE
            nxt = 26873
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26873:  # 245: EXTEND
            nxt = 26874
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 26874:  # 246: BZF P63.1
            nxt = 26875
            try:
                if ones.is_zero16(m.read16(0)):
                    m.charge(1)
                    nxt = m.jump(m.addr(1296))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26875:  # 249: TC P63
            nxt = 26876
            try:
                m.charge(1)
                m.write16(2, 1276)
                nxt = m.jump(m.addr(1286))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P63(m, pc):
    """Colossus237.P61-P67.P63"""
    while True:
        if pc == 26886:  # 293: TC NEWMODEX
            nxt = 26887
            try:
                m.charge(1)
                m.write16(2, 1287)
                nxt = m.jump(m.addr(2723))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26888:  # 296: TC BANKCALL
            nxt = 26889
            try:
                m.charge(1)
                m.write16(2, 1289)
                nxt = m.jump(m.addr(2413))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26890:  # 301: CA ENTCADR
            nxt = 26891
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1303)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26891:  # 306: TS POSEXIT
            nxt = 26892
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(980), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26893
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26892:  # 308: CA V06N64
            nxt = 26893
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1302)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26893:  # 310: TS ENTRYVN
            nxt = 26894
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(691), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26895
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26894:  # 312: CS ONE
            nxt = 26895
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 26895:  # 313: TS P63FLAG
            nxt = 26896
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(983), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26897
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def VECPOINT(m, pc):
    """Colossus237.R60,R62.VECPOINT"""
    while True:
        if pc == 27734:  # 198: STQ BOV
            nxt = 27735
            try:
                m.write16(116, agcmem.cpu_of(27735))
                m.write_raw(2097151, 1076310)
                t_p = 1736
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(agcmem.cpu_of(t_p), m.read16(nat.add(m.read16(80), 42)))
                nxt = 1076310
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1076310:  # 198: (BOV)
            nxt = 1076311
            try:
                m.write16(116, agcmem.cpu_of(27736))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 27737
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    t_j = 27737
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

def VECLEAR(m, pc):
    """Colossus237.R60,R62.VECLEAR"""
    while True:
        if pc == 27737:  # 201: AXC,2 RTB
            nxt = 27738
            try:
                m.write16(116, agcmem.cpu_of(27738))
                m.write_raw(2097151, 1076313)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.neg15(1744)))
                nxt = 1076313
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27740:  # 204: STCALL  25D
            nxt = 27741
            try:
                m.write16(116, agcmem.cpu_of(27740))
                m.write_raw(2097151, 1076316)
                t_p = nat.work(25, m.read16(80), 45)
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27742:  # 206: VLOAD VXM
            nxt = 27743
            try:
                m.write16(116, agcmem.cpu_of(27743))
                m.write_raw(2097151, 1076318)
                t_p = 1774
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
        if pc == 27745:  # 209: UNIT
            nxt = 27746
            try:
                m.write16(116, agcmem.cpu_of(27745))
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
        if pc == 27746:  # 210: STORE  28D
            nxt = 27747
            try:
                m.write16(116, agcmem.cpu_of(27746))
                m.write_raw(2097151, 0)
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
        if pc == 27747:  # 212: VXV UNIT
            nxt = 27748
            try:
                m.write16(116, agcmem.cpu_of(27748))
                m.write_raw(2097151, 1076323)
                t_p = 1768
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
        if pc == 27749:  # 214: BOV VCOMP
            nxt = 27750
            try:
                m.write16(116, agcmem.cpu_of(27750))
                m.write_raw(2097151, 1076325)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 1076325
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    t_j = 27822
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
        if pc == 27751:  # 216: STODL  COF
            nxt = 27752
            try:
                m.write16(116, agcmem.cpu_of(27751))
                m.write_raw(2097151, 1076327)
                t_p = 1762
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27753:  # 218: DSU BMN
            nxt = 27754
            try:
                m.write16(116, agcmem.cpu_of(27754))
                m.write_raw(2097151, 1076329)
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
        if pc == 27756:  # 221: VLOAD DOT
            nxt = 27757
            try:
                m.write16(116, agcmem.cpu_of(27757))
                m.write_raw(2097151, 1076332)
                t_p = 1768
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
        if pc == 27759:  # 224: SL1 ARCCOS
            nxt = 27760
            try:
                m.write16(116, agcmem.cpu_of(27759))
                m.write_raw(2097151, 1076335)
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
        if pc == 1076313:  # 201: (RTB)
            nxt = 1076314
            try:
                m.write16(116, agcmem.cpu_of(27739))
                m.write_raw(2097151, 0)
                m.write16(116, agcmem.cpu_of(27739))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 22782
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1076316:  # 204: (CALL)
            nxt = 1076317
            try:
                m.write16(116, agcmem.cpu_of(27741))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(27742)))
                t_j = 22789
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
        if pc == 1076318:  # 206: (VXM)
            nxt = 1076319
            try:
                m.write16(116, agcmem.cpu_of(27744))
                m.write_raw(2097151, 0)
                t_p = 1744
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
        if pc == 1076323:  # 212: (UNIT)
            nxt = 1076324
            try:
                m.write16(116, agcmem.cpu_of(27748))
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
        if pc == 1076325:  # 214: (VCOMP)
            nxt = 1076326
            try:
                m.write16(116, agcmem.cpu_of(27750))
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
        if pc == 1076327:  # 216: (DLOAD)
            nxt = 1076328
            try:
                m.write16(116, agcmem.cpu_of(27752))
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
        if pc == 1076329:  # 218: (BMN)
            nxt = 1076330
            try:
                m.write16(116, agcmem.cpu_of(27755))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 27822
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 27756
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1076332:  # 221: (DOT)
            nxt = 1076333
            try:
                m.write16(116, agcmem.cpu_of(27758))
                m.write_raw(2097151, 0)
                t_p = nat.work(28, m.read16(80), 45)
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
        if pc == 1076335:  # 224: (ARCCOS)
            nxt = 1076336
            try:
                m.write16(116, agcmem.cpu_of(27759))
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

def COMPMATX(m, pc):
    """Colossus237.R60,R62.COMPMATX"""
    while True:
        if pc == 27760:  # 225: CALL
            nxt = 27761
            try:
                m.write16(116, agcmem.cpu_of(27761))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(27762)))
                t_j = 22872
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
        if pc == 27762:  # 227: AXC,1 AXC,2
            nxt = 27763
            try:
                m.write16(116, agcmem.cpu_of(27763))
                m.write_raw(2097151, 1076338)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(1744)))
                nxt = 1076338
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27765:  # 230: CALL
            nxt = 27766
            try:
                m.write16(116, agcmem.cpu_of(27766))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(27767)))
                t_j = 22724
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
        if pc == 27767:  # 233: DLOAD ABS
            nxt = 27768
            try:
                m.write16(116, agcmem.cpu_of(27768))
                m.write_raw(2097151, 1076343)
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
        if pc == 27769:  # 235: DSU BMN
            nxt = 27770
            try:
                m.write16(116, agcmem.cpu_of(27770))
                m.write_raw(2097151, 1076345)
                t_p = 27851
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
        if pc == 27772:  # 240: DLOAD ABS
            nxt = 27773
            try:
                m.write16(116, agcmem.cpu_of(27773))
                m.write_raw(2097151, 1076348)
                t_p = 1768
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
        if pc == 27774:  # 242: DSU BPL
            nxt = 27775
            try:
                m.write16(116, agcmem.cpu_of(27775))
                m.write_raw(2097151, 1076350)
                t_p = 27853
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
        if pc == 27777:  # 246: VLOAD
            nxt = 27778
            try:
                m.write16(116, agcmem.cpu_of(27777))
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
        if pc == 27778:  # 247: STADR
            nxt = 27779
            try:
                m.write16(116, agcmem.cpu_of(27778))
                m.write_raw(2097151, 0)
                nxt = 27779
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27779:  # 248: STOVL  MIS +12D
            nxt = 27780
            try:
                m.write16(116, agcmem.cpu_of(27779))
                m.write_raw(2097151, 1076355)
                t_p = 1756
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27780:  # 249: STADR
            nxt = 27781
            try:
                m.write16(116, agcmem.cpu_of(27780))
                m.write_raw(2097151, 0)
                nxt = 27781
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27781:  # 250: STOVL  MIS +6
            nxt = 27782
            try:
                m.write16(116, agcmem.cpu_of(27781))
                m.write_raw(2097151, 1076357)
                t_p = 1750
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27782:  # 251: STADR
            nxt = 27783
            try:
                m.write16(116, agcmem.cpu_of(27782))
                m.write_raw(2097151, 0)
                nxt = 27783
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27783:  # 252: STOVL  MIS
            nxt = 27784
            try:
                m.write16(116, agcmem.cpu_of(27783))
                m.write_raw(2097151, 1076359)
                t_p = 1744
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27785:  # 254: BPL VCOMP
            nxt = 27786
            try:
                m.write16(116, agcmem.cpu_of(27786))
                m.write_raw(2097151, 1076361)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 27787
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1076361
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1076338:  # 227: (AXC)
            nxt = 1076339
            try:
                m.write16(116, agcmem.cpu_of(27764))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.neg15(1813)))
                nxt = 27765
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1076343:  # 233: (ABS)
            nxt = 1076344
            try:
                m.write16(116, agcmem.cpu_of(27768))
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
        if pc == 1076345:  # 235: (BMN)
            nxt = 1076346
            try:
                m.write16(116, agcmem.cpu_of(27771))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 27814
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 27772
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1076348:  # 240: (ABS)
            nxt = 1076349
            try:
                m.write16(116, agcmem.cpu_of(27773))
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
        if pc == 1076350:  # 242: (BPL)
            nxt = 1076351
            try:
                m.write16(116, agcmem.cpu_of(27776))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 27814
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 27777
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1076355:  # 248: (VLOAD)
            nxt = 1076356
            try:
                m.write16(116, agcmem.cpu_of(27779))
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
        if pc == 1076357:  # 250: (VLOAD)
            nxt = 1076358
            try:
                m.write16(116, agcmem.cpu_of(27781))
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
        if pc == 1076359:  # 252: (VLOAD)
            nxt = 1076360
            try:
                m.write16(116, agcmem.cpu_of(27784))
                m.write_raw(2097151, 0)
                t_p = 1750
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
        if pc == 1076361:  # 254: (VCOMP)
            nxt = 1076362
            try:
                m.write16(116, agcmem.cpu_of(27786))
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

def IGSAMEX(m, pc):
    """Colossus237.R60,R62.IGSAMEX"""
    while True:
        if pc == 27787:  # 257: VXV BMN
            nxt = 27788
            try:
                m.write16(116, agcmem.cpu_of(27788))
                m.write_raw(2097151, 1076363)
                t_p = 1768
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
        if pc == 27790:  # 263: VLOAD VCOMP
            nxt = 27791
            try:
                m.write16(116, agcmem.cpu_of(27791))
                m.write_raw(2097151, 1076366)
                t_p = 1768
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
        if pc == 27792:  # 265: STCALL  COF
            nxt = 27793
            try:
                m.write16(116, agcmem.cpu_of(27792))
                m.write_raw(2097151, 1076368)
                t_p = 1762
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1076363:  # 257: (BMN)
            nxt = 1076364
            try:
                m.write16(116, agcmem.cpu_of(27789))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 27794
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 27790
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1076366:  # 263: (VCOMP)
            nxt = 1076367
            try:
                m.write16(116, agcmem.cpu_of(27791))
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
        if pc == 1076368:  # 265: (CALL)
            nxt = 1076369
            try:
                m.write16(116, agcmem.cpu_of(27793))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(27794)))
                t_j = 27797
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

def U_3d_SCAXIS(m, pc):
    """Colossus237.R60,R62.U=SCAXIS"""
    while True:
        if pc == 27794:  # 267: VLOAD
            nxt = 27795
            try:
                m.write16(116, agcmem.cpu_of(27795))
                m.write_raw(2097151, 0)
                t_p = 1768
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
        if pc == 27796:  # 269: STORE  COF
            nxt = 27797
            try:
                m.write16(116, agcmem.cpu_of(27796))
                m.write_raw(2097151, 0)
                t_p = 1762
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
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

def CHEKAXIS(m, pc):
    """Colossus237.R60,R62.CHEKAXIS"""
    while True:
        if pc == 27797:  # 270: DLOAD ABS
            nxt = 27798
            try:
                m.write16(116, agcmem.cpu_of(27798))
                m.write_raw(2097151, 1076373)
                t_p = 1768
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
        if pc == 27799:  # 272: DSU BPL
            nxt = 27800
            try:
                m.write16(116, agcmem.cpu_of(27800))
                m.write_raw(2097151, 1076375)
                t_p = 27855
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
        if pc == 27802:  # 275: DLOAD GOTO
            nxt = 27803
            try:
                m.write16(116, agcmem.cpu_of(27803))
                m.write_raw(2097151, 1076378)
                t_p = 27859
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
        if pc == 1076373:  # 270: (ABS)
            nxt = 1076374
            try:
                m.write16(116, agcmem.cpu_of(27798))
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
        if pc == 1076375:  # 272: (BPL)
            nxt = 1076376
            try:
                m.write16(116, agcmem.cpu_of(27801))
                m.write_raw(2097151, 0)
                if ones.eq(ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1), 0):
                    t_j = 27805
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 27802
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1076378:  # 275: (GOTO)
            nxt = 1076379
            try:
                m.write16(116, agcmem.cpu_of(27804))
                m.write_raw(2097151, 0)
                t_j = 27807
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

def PICKANG1(m, pc):
    """Colossus237.R60,R62.PICKANG1"""
    while True:
        if pc == 27805:  # 279: DLOAD
            nxt = 27806
            try:
                m.write16(116, agcmem.cpu_of(27806))
                m.write_raw(2097151, 0)
                t_p = 27857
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

def COMPMFSN(m, pc):
    """Colossus237.R60,R62.COMPMFSN"""
    while True:
        if pc == 27807:  # 281: CALL
            nxt = 27808
            try:
                m.write16(116, agcmem.cpu_of(27808))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(27809)))
                t_j = 22872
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
        if pc == 27809:  # 283: AXC,1 AXC,2
            nxt = 27810
            try:
                m.write16(116, agcmem.cpu_of(27810))
                m.write_raw(2097151, 1076385)
                m.write16(nat.add(m.read16(80), 38), ones.ext16(ones.neg15(1744)))
                nxt = 1076385
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27812:  # 286: CALL
            nxt = 27813
            try:
                m.write16(116, agcmem.cpu_of(27813))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(27814)))
                t_j = 22724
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
        if pc == 1076385:  # 283: (AXC)
            nxt = 1076386
            try:
                m.write16(116, agcmem.cpu_of(27811))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 39), ones.ext16(ones.neg15(1813)))
                nxt = 27812
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PICKAXIS(m, pc):
    """Colossus237.R60,R62.PICKAXIS"""
    while True:
        if pc == 27822:  # 300: VLOAD DOT
            nxt = 27823
            try:
                m.write16(116, agcmem.cpu_of(27823))
                m.write_raw(2097151, 1076398)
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
        if pc == 27825:  # 303: BMN TLOAD
            nxt = 27826
            try:
                m.write16(116, agcmem.cpu_of(27826))
                m.write_raw(2097151, 1076401)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 27830
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 1076401
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27828:  # 306: GOTO
            nxt = 27829
            try:
                m.write16(116, agcmem.cpu_of(27829))
                m.write_raw(2097151, 0)
                t_p = 1736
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
        if pc == 1076398:  # 300: (DOT)
            nxt = 1076399
            try:
                m.write16(116, agcmem.cpu_of(27824))
                m.write_raw(2097151, 0)
                t_p = 1768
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
        if pc == 1076401:  # 303: (TLOAD)
            nxt = 1076402
            try:
                m.write16(116, agcmem.cpu_of(27827))
                m.write_raw(2097151, 0)
                t_p = nat.work(25, m.read16(80), 45)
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
        return pc

def ROT180(m, pc):
    """Colossus237.R60,R62.ROT180"""
    while True:
        if pc == 27830:  # 309: VLOAD VXV
            nxt = 27831
            try:
                m.write16(116, agcmem.cpu_of(27831))
                m.write_raw(2097151, 1076406)
                t_p = 1750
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
        if pc == 27833:  # 312: UNIT VXV
            nxt = 27834
            try:
                m.write16(116, agcmem.cpu_of(27833))
                m.write_raw(2097151, 1076409)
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
        if pc == 27835:  # 314: UNIT BOV
            nxt = 27836
            try:
                m.write16(116, agcmem.cpu_of(27835))
                m.write_raw(2097151, 1076411)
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
        if pc == 27837:  # 316: STODL  COF
            nxt = 27838
            try:
                m.write16(116, agcmem.cpu_of(27837))
                m.write_raw(2097151, 1076413)
                t_p = 1762
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27839:  # 318: DSU BMN
            nxt = 27840
            try:
                m.write16(116, agcmem.cpu_of(27840))
                m.write_raw(2097151, 1076415)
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
        if pc == 27842:  # 321: VLOAD
            nxt = 27843
            try:
                m.write16(116, agcmem.cpu_of(27843))
                m.write_raw(2097151, 0)
                t_p = 1762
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
        if pc == 1076406:  # 309: (VXV)
            nxt = 1076407
            try:
                m.write16(116, agcmem.cpu_of(27832))
                m.write_raw(2097151, 0)
                t_p = 27351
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
        if pc == 1076409:  # 312: (VXV)
            nxt = 1076410
            try:
                m.write16(116, agcmem.cpu_of(27834))
                m.write_raw(2097151, 0)
                t_p = 1768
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
        if pc == 1076411:  # 314: (BOV)
            nxt = 1076412
            try:
                m.write16(116, agcmem.cpu_of(27836))
                m.write_raw(2097151, 0)
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 3):
                    raise Hole('interp_case', 'BOV で OVFIND が -0')
                if ones.eq(ones.ccs_case(ones.corr15(m.read16(81))), 1):
                    nxt = 27837
                    raise _Out
                else:
                    m.write16(81, ones.ext16(ones.dabs15(ones.corr15(m.read16(81)))))
                    t_j = 27848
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
        if pc == 1076413:  # 316: (DLOAD)
            nxt = 1076414
            try:
                m.write16(116, agcmem.cpu_of(27838))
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
        if pc == 1076415:  # 318: (BMN)
            nxt = 1076416
            try:
                m.write16(116, agcmem.cpu_of(27841))
                m.write_raw(2097151, 0)
                if ones.eq(ones.tp_sign(ones.corr15(m.read16(108)), ones.corr15(m.read16(109)), ones.corr15(m.read16(110))), -1):
                    t_j = 27848
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 27842
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def XROT(m, pc):
    """Colossus237.R60,R62.XROT"""
    while True:
        if pc == 27844:  # 323: STODL  COF
            nxt = 27845
            try:
                m.write16(116, agcmem.cpu_of(27844))
                m.write_raw(2097151, 1076420)
                t_p = 1762
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 27846:  # 325: GOTO
            nxt = 27847
            try:
                m.write16(116, agcmem.cpu_of(27847))
                m.write_raw(2097151, 0)
                t_j = 27760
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
        if pc == 1076420:  # 323: (DLOAD)
            nxt = 1076421
            try:
                m.write16(116, agcmem.cpu_of(27845))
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
        return pc

def PICKX(m, pc):
    """Colossus237.R60,R62.PICKX"""
    while True:
        if pc == 27848:  # 327: VLOAD GOTO
            nxt = 27849
            try:
                m.write16(116, agcmem.cpu_of(27849))
                m.write_raw(2097151, 1076424)
                t_p = 27351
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
        if pc == 1076424:  # 327: (GOTO)
            nxt = 1076425
            try:
                m.write16(116, agcmem.cpu_of(27850))
                m.write_raw(2097151, 0)
                t_j = 27844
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

def HOLDATT(m, pc):
    """Colossus237.P20-P25.HOLDATT"""
    while True:
        if pc == 33592:  # 1574: VLOAD
            nxt = 33593
            try:
                m.write16(116, agcmem.cpu_of(33593))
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
        if pc == 33594:  # 1576: STOVL  SAVEPOS
            nxt = 33595
            try:
                m.write16(116, agcmem.cpu_of(33594))
                m.write_raw(2097151, 1082170)
                t_p = 1990
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33596:  # 1578: STORE  SAVEVEL
            nxt = 33597
            try:
                m.write16(116, agcmem.cpu_of(33596))
                m.write_raw(2097151, 0)
                t_p = 1996
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1082170:  # 1576: (VLOAD)
            nxt = 1082171
            try:
                m.write16(116, agcmem.cpu_of(33595))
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
        return pc

def CALCLEM(m, pc):
    """Colossus237.P20-P25.CALCLEM"""
    while True:
        if pc == 33597:  # 1579: DLOAD
            nxt = 33598
            try:
                m.write16(116, agcmem.cpu_of(33598))
                m.write_raw(2097151, 0)
                t_p = 1229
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
        if pc == 33599:  # 1581: STCALL  TDEC1
            nxt = 33600
            try:
                m.write16(116, agcmem.cpu_of(33599))
                m.write_raw(2097151, 1082175)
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
        if pc == 33601:  # 1583: VLOAD
            nxt = 33602
            try:
                m.write16(116, agcmem.cpu_of(33602))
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
        if pc == 33603:  # 1585: STOVL  DCDU
            nxt = 33604
            try:
                m.write16(116, agcmem.cpu_of(33603))
                m.write_raw(2097151, 1082179)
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
        if pc == 33605:  # 1587: VSU UNIT
            nxt = 33606
            try:
                m.write16(116, agcmem.cpu_of(33606))
                m.write_raw(2097151, 1082181)
                t_p = 1990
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
        if pc == 33607:  # 1589: STORE  SAVEPOS
            nxt = 33608
            try:
                m.write16(116, agcmem.cpu_of(33607))
                m.write_raw(2097151, 0)
                t_p = 1990
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33608:  # 1590: MXV VSL1
            nxt = 33609
            try:
                m.write16(116, agcmem.cpu_of(33609))
                m.write_raw(2097151, 1082184)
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
        if pc == 33610:  # 1592: STODL  POINTVSM
            nxt = 33611
            try:
                m.write16(116, agcmem.cpu_of(33610))
                m.write_raw(2097151, 1082186)
                t_p = 1774
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33612:  # 1594: STORE  P21TIME
            nxt = 33613
            try:
                m.write16(116, agcmem.cpu_of(33612))
                m.write_raw(2097151, 0)
                t_p = 1229
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33613:  # 1595: VLOAD
            nxt = 33614
            try:
                m.write16(116, agcmem.cpu_of(33614))
                m.write_raw(2097151, 0)
                t_p = 27351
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
        if pc == 33615:  # 1598: STCALL  SCAXIS
            nxt = 33616
            try:
                m.write16(116, agcmem.cpu_of(33615))
                m.write_raw(2097151, 1082191)
                t_p = 1768
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33617:  # 1600: STORE  CPHIX
            nxt = 33618
            try:
                m.write16(116, agcmem.cpu_of(33617))
                m.write_raw(2097151, 0)
                t_p = 731
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33618:  # 1601: VLOAD
            nxt = 33619
            try:
                m.write16(116, agcmem.cpu_of(33619))
                m.write_raw(2097151, 0)
                t_p = 33635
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
        if pc == 33620:  # 1603: STCALL  SCAXIS
            nxt = 33621
            try:
                m.write16(116, agcmem.cpu_of(33620))
                m.write_raw(2097151, 1082196)
                t_p = 1768
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 33622:  # 1605: STORE  PRAXIS
            nxt = 33623
            try:
                m.write16(116, agcmem.cpu_of(33622))
                m.write_raw(2097151, 0)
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
        if pc == 33623:  # 1606: BOFF
            nxt = 33624
            try:
                m.write16(116, agcmem.cpu_of(33625))
                m.write_raw(2097151, 0)
                t_w = m.read16(65)
                t_on = ones.eq(ones.and16(t_w, 512), 512)
                if ones.eq(t_on, 0):
                    t_j = 33629
                    m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                    m.write16(117, m.read16(6))
                    nxt = t_j
                    raise _Out
                nxt = 33626
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 1082175:  # 1581: (CALL)
            nxt = 1082176
            try:
                m.write16(116, agcmem.cpu_of(33600))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(33601)))
                t_j = 15919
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
        if pc == 1082179:  # 1585: (VLOAD)
            nxt = 1082180
            try:
                m.write16(116, agcmem.cpu_of(33604))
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
        if pc == 1082181:  # 1587: (UNIT)
            nxt = 1082182
            try:
                m.write16(116, agcmem.cpu_of(33606))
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
        if pc == 1082184:  # 1590: (VSL1)
            nxt = 1082185
            try:
                m.write16(116, agcmem.cpu_of(33609))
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
        if pc == 1082186:  # 1592: (DLOAD)
            nxt = 1082187
            try:
                m.write16(116, agcmem.cpu_of(33611))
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
        if pc == 1082191:  # 1598: (CALL)
            nxt = 1082192
            try:
                m.write16(116, agcmem.cpu_of(33616))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(33617)))
                t_j = 27734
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
        if pc == 1082196:  # 1603: (CALL)
            nxt = 1082197
            try:
                m.write16(116, agcmem.cpu_of(33621))
                m.write_raw(2097151, 0)
                m.write16(nat.add(m.read16(80), 42), ones.ext16(agcmem.cadr(33622)))
                t_j = 27734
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

def REDO5_2e_5_40_aog(m, pc):
    """Colossus237.SERVICER207.REDO5·5@aog"""
    while True:
        if pc == 36284:  # 289: DXCH AOG/PIP
            nxt = 36285
            try:
                m.charge(3)
                t_h = m.read16(m.addr(951))
                t_l = m.read16(nat.add(m.addr(951), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(951), t_a)
                m.write16(nat.add(m.addr(951), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 36286:  # 291: XCH AMG/PIP
            nxt = 36287
            try:
                m.charge(2)
                t_k = m.read16(m.addr(953))
                t_r = m.read16(0)
                m.write16(m.addr(953), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 36289:  # 294: DXCH ROLL/PIP
            nxt = 36290
            try:
                m.charge(3)
                t_h = m.read16(m.addr(954))
                t_l = m.read16(nat.add(m.addr(954), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(954), t_a)
                m.write16(nat.add(m.addr(954), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 36291:  # 296: XCH BETA/PIP
            nxt = 36292
            try:
                m.charge(2)
                t_k = m.read16(m.addr(956))
                t_r = m.read16(0)
                m.write16(m.addr(956), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NOSAVPIP_40_aog(m, pc):
    """Colossus237.SERVICER207.NOSAVPIP@aog"""
    while True:
        if pc == 36310:  # 320: TS CM/GYMDT
            nxt = 36311
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(981), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 36312
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc
