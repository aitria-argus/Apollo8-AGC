"""PINBALL_NOUN_TABLES（IR から書き出した。言語だけを変えた写し）。"""

from agcir_runtime import agcmem, nat, ones
from agcir_runtime.machine import Hole
from . import _generic


class _Out(Exception):
    pass


def LODNNTAB(m, pc):
    """Colossus237.PINBALL_NOUN_TABLES.LODNNTAB"""
    while True:
        if pc == 38962:  # 118: DXCH IDAD2TEM
            nxt = 38963
            try:
                m.charge(3)
                t_h = m.read16(m.addr(105))
                t_l = m.read16(nat.add(m.addr(105), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(105), t_a)
                m.write16(nat.add(m.addr(105), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38963:  # 119: INDEX NOUNREG
            nxt = 38964
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(514))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 38964:  # 120: CAF NNADTAB
            nxt = 38965
            try:
                t_r = m.reword(13403, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 38964)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1115)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38965:  # 121: TS NNADTEM
            nxt = 38966
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(102), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 38967
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38966:  # 122: INDEX NOUNREG
            nxt = 38967
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(514))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 38967:  # 123: CAF NNTYPTAB
            nxt = 38968
            try:
                t_r = m.reword(13503, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 38967)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1215)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38968:  # 124: TS NNTYPTEM
            nxt = 38969
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(103), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 38970
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38969:  # 125: CS NOUNREG
            nxt = 38970
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(514))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38970:  # 126: AD MIXCON
            nxt = 38971
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2518))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38971:  # 127: EXTEND
            nxt = 38972
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 38972:  # 128: BZMF LODMIXNN
            nxt = 38973
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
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
        if pc == 38973:  # 129: CAF ONE
            nxt = 38974
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2506)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38974:  # 130: TS MIXBR
            nxt = 38975
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(96), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 38976
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38975:  # 131: TC LODNLV
            nxt = 38976
            try:
                m.charge(1)
                m.write16(2, 1088)
                nxt = m.jump(m.addr(1102))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def LODMIXNN(m, pc):
    """Colossus237.PINBALL_NOUN_TABLES.LODMIXNN"""
    while True:
        if pc == 38976:  # 132: CAF TWO
            nxt = 38977
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2505)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38977:  # 133: TS MIXBR
            nxt = 38978
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(96), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 38979
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38978:  # 134: INDEX NOUNREG
            nxt = 38979
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(514))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 38979:  # 135: CAF RUTMXTAB -40D
            nxt = 38980
            try:
                t_r = m.reword(13823, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 38979)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1535)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38980:  # 136: TS RUTMXTEM
            nxt = 38981
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(107), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 38982
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38981:  # 137: CAF LOW10
            nxt = 38982
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2535)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38982:  # 138: MASK NNADTEM
            nxt = 38983
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(102))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38983:  # 139: TS Q
            nxt = 38984
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(2), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 38985
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38984:  # 140: INDEX A
            nxt = 38985
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 38985:  # 141: CAF IDADDTAB
            nxt = 38986
            try:
                t_r = m.reword(13683, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 38985)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1395)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38986:  # 142: TS IDAD1TEM
            nxt = 38987
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(104), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 38988
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38987:  # 143: EXTEND
            nxt = 38988
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 38988:  # 144: INDEX Q
            nxt = 38989
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(2))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 38989:  # 145: DCA IDADDTAB +1
            nxt = 38990
            try:
                t_r = m.reword(13685, 1, 'dca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 38989)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(1396))
                t_l = m.read16(nat.add(m.addr(1396), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def LODNLV(m, pc):
    """Colossus237.PINBALL_NOUN_TABLES.LODNLV"""
    while True:
        if pc == 38990:  # 146: DXCH IDAD2TEM
            nxt = 38991
            try:
                m.charge(3)
                t_h = m.read16(m.addr(105))
                t_l = m.read16(nat.add(m.addr(105), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(105), t_a)
                m.write16(nat.add(m.addr(105), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38991:  # 147: DXCH Z
            nxt = 38992
            try:
                m.charge(3)
                m.write16(5, 1104)
                t_e = m.addr(5)
                if nat.eq(t_e, 5):
                    t_a = m.read16(0)
                    t_l = m.read16(1)
                    t_b = m.read16(6)
                    m.write16(6, t_l)
                    m.write16(0, 1104)
                    m.write16(1, t_b)
                    nxt = m.jump(ones.and16(t_a, 4095))
                    raise _Out
                else:
                    t_h = m.read16(t_e)
                    t_l = m.read16(nat.add(t_e, 1))
                    t_a = m.read16(0)
                    t_b = m.read16(1)
                    m.write16(t_e, t_a)
                    m.write16(nat.add(t_e, 1), t_b)
                    m.write16(0, t_h)
                    m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def GTSFOUT(m, pc):
    """Colossus237.PINBALL_NOUN_TABLES.GTSFOUT"""
    while True:
        if pc == 38992:  # 154: DXCH SFTEMP1
            nxt = 38993
            try:
                m.charge(3)
                t_h = m.read16(m.addr(83))
                t_l = m.read16(nat.add(m.addr(83), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(83), t_a)
                m.write16(nat.add(m.addr(83), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38993:  # 155: EXTEND
            nxt = 38994
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 38994:  # 156: INDEX A
            nxt = 38995
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 38995:  # 157: DCA SFOUTAB
            nxt = 38996
            try:
                t_r = m.reword(13644, 1, 'dca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 38995)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(1355))
                t_l = m.read16(nat.add(m.addr(1355), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SFCOM(m, pc):
    """Colossus237.PINBALL_NOUN_TABLES.SFCOM"""
    while True:
        if pc == 38996:  # 158: DXCH SFTEMP1
            nxt = 38997
            try:
                m.charge(3)
                t_h = m.read16(m.addr(83))
                t_l = m.read16(nat.add(m.addr(83), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(83), t_a)
                m.write16(nat.add(m.addr(83), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38997:  # 159: DXCH Z
            nxt = 38998
            try:
                m.charge(3)
                m.write16(5, 1110)
                t_e = m.addr(5)
                if nat.eq(t_e, 5):
                    t_a = m.read16(0)
                    t_l = m.read16(1)
                    t_b = m.read16(6)
                    m.write16(6, t_l)
                    m.write16(0, 1110)
                    m.write16(1, t_b)
                    nxt = m.jump(ones.and16(t_a, 4095))
                    raise _Out
                else:
                    t_h = m.read16(t_e)
                    t_l = m.read16(nat.add(t_e, 1))
                    t_a = m.read16(0)
                    t_b = m.read16(1)
                    m.write16(t_e, t_a)
                    m.write16(nat.add(t_e, 1), t_b)
                    m.write16(0, t_h)
                    m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def GTSFIN(m, pc):
    """Colossus237.PINBALL_NOUN_TABLES.GTSFIN"""
    while True:
        if pc == 38998:  # 164: DXCH SFTEMP1
            nxt = 38999
            try:
                m.charge(3)
                t_h = m.read16(m.addr(83))
                t_l = m.read16(nat.add(m.addr(83), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(83), t_a)
                m.write16(nat.add(m.addr(83), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 38999:  # 165: EXTEND
            nxt = 39000
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 39000:  # 166: INDEX A
            nxt = 39001
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 39001:  # 167: DCA SFINTAB
            nxt = 39002
            try:
                t_r = m.reword(13604, 1, 'dca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 39001)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(1315))
                t_l = m.read16(nat.add(m.addr(1315), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 39002:  # 168: TCF SFCOM
            nxt = 39003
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
        return pc
