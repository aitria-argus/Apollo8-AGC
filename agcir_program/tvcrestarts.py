"""TVCRESTARTS（IR から書き出した。言語だけを変えた写し）。"""

from agcir_runtime import agcmem, nat, ones
from agcir_runtime.machine import Hole
from . import _generic


class _Out(Exception):
    pass


def REDOTVC(m, pc):
    """Colossus237.TVCRESTARTS.REDOTVC"""
    while True:
        if pc == 19061:  # 116: LXCH BANKRUPT
            nxt = 19062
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
        if pc == 19062:  # 118: EXTEND
            nxt = 19063
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19063:  # 119: QXCH QRUPT
            nxt = 19064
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
        return pc

def EXECPHS(m, pc):
    """Colossus237.TVCRESTARTS.EXECPHS"""
    while True:
        if pc == 19064:  # 121: CCS TVCEXPHS
            nxt = 19065
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(945)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 19068
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 19067
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 19066
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19065:  # 122: TCF +2
            nxt = 19066
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1659))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19066:  # 123: TCF TVCDAPHS
            nxt = 19067
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1663))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19067:  # 125: CAF NINE
            nxt = 19068
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2268)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19068:  # 126: TC WAITLIST
            nxt = 19069
            try:
                m.charge(1)
                m.write16(2, 1661)
                nxt = m.jump(m.addr(2656))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TVCDAPHS(m, pc):
    """Colossus237.TVCRESTARTS.TVCDAPHS"""
    while True:
        if pc == 19071:  # 131: CS OCT37776
            nxt = 19072
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(4032))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19072:  # 132: MASK TVCPHASE
            nxt = 19073
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(940))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19073:  # 133: CCS A
            nxt = 19074
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 19077
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 19076
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 19075
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19074:  # 134: TCF FINCOPY
            nxt = 19075
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1709))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19075:  # 135: TCF ENABL1
            nxt = 19076
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1669))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19076:  # 136: TCF TRIM/CMD
            nxt = 19077
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1713))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ENABL1(m, pc):
    """Colossus237.TVCRESTARTS.ENABL1"""
    while True:
        if pc == 19077:  # 139: CAF BIT8
            nxt = 19078
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2499)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19078:  # 140: EXTEND
            nxt = 19079
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19079:  # 141: WOR CHAN12
            nxt = 19080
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
        if pc == 19080:  # 142: CAF TVCADDR
            nxt = 19081
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1724)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19081:  # 143: TS T5LOC
            nxt = 19082
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(714), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19083
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19082:  # 144: CAF TVCADDR +4
            nxt = 19083
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1728)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19083:  # 145: TS TIME5
            nxt = 19084
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(24), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19085
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19084:  # 147: TCF RESUME
            nxt = 19085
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

def ENABL2(m, pc):
    """Colossus237.TVCRESTARTS.ENABL2"""
    while True:
        if pc == 19085:  # 150: LXCH BANKRUPT
            nxt = 19086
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
        if pc == 19086:  # 152: CAF BIT2
            nxt = 19087
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2505)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19087:  # 153: EXTEND
            nxt = 19088
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19088:  # 154: WOR CHAN12
            nxt = 19089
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
        if pc == 19089:  # 155: CAF TVCADDR +2
            nxt = 19090
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1726)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19090:  # 156: TS T5LOC
            nxt = 19091
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(714), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19092
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19091:  # 157: CAF OCT37776
            nxt = 19092
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(4032)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19092:  # 158: TS TIME5
            nxt = 19093
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(24), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19094
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19093:  # 160: TCF NOQRSM
            nxt = 19094
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2708))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CMDSOUT(m, pc):
    """Colossus237.TVCRESTARTS.CMDSOUT"""
    while True:
        if pc == 19094:  # 163: LXCH BANKRUPT
            nxt = 19095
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
        if pc == 19095:  # 164: EXTEND
            nxt = 19096
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19096:  # 165: QXCH QRUPT
            nxt = 19097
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
        if pc == 19097:  # 168: CS ZERO
            nxt = 19098
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2508))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19098:  # 169: AD PCMD
            nxt = 19099
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(921))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19099:  # 170: TS TVCPITCH
            nxt = 19100
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(44), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19101
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19100:  # 171: CS ZERO
            nxt = 19101
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2508))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19101:  # 172: AD YCMD
            nxt = 19102
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(922))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19102:  # 173: TS TVCYAW
            nxt = 19103
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(43), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19104
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19103:  # 175: CAF PRIO6
            nxt = 19104
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2541)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19104:  # 176: EXTEND
            nxt = 19105
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19105:  # 177: WOR CHAN14
            nxt = 19106
            try:
                m.charge(2)
                t_v = ones.or16(m.read16(0), m.chan_read(m.addr(12)))
                m.write16(0, t_v)
                m.chan_write(m.addr(12), t_v)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PHSCHK2(m, pc):
    """Colossus237.TVCRESTARTS.PHSCHK2"""
    while True:
        if pc == 19106:  # 179: CS TVCPHASE
            nxt = 19107
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(940))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19107:  # 180: EXTEND
            nxt = 19108
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19108:  # 181: BZMF +3
            nxt = 19109
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1703))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19109:  # 182: TC POSTJUMP
            nxt = 19110
            try:
                m.charge(1)
                m.write16(2, 1702)
                nxt = m.jump(m.addr(2428))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CHKSTRK(m, pc):
    """Colossus237.TVCRESTARTS.CHKSTRK"""
    while True:
        if pc == 19111:  # 185: CCS STROKER
            nxt = 19112
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(908)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 19115
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 19114
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 19113
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19112:  # 186: TCF TSTINITJ
            nxt = 19113
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1717))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19113:  # 187: TCF +2
            nxt = 19114
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1707))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19114:  # 188: TCF TSTINITJ
            nxt = 19115
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1717))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19115:  # 190: TC POSTJUMP
            nxt = 19116
            try:
                m.charge(1)
                m.write16(2, 1708)
                nxt = m.jump(m.addr(2428))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def FINCOPY(m, pc):
    """Colossus237.TVCRESTARTS.FINCOPY"""
    while True:
        if pc == 19117:  # 195: INDEX TVCPHASE
            nxt = 19118
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(940))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19118:  # 196: CAF TVCCADR
            nxt = 19119
            try:
                t_r = m.reword(14012, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19118)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1724)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19119:  # 197: TCR ISWCALL
            nxt = 19120
            try:
                m.charge(1)
                m.write16(2, 1712)
                nxt = m.jump(m.addr(2463))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19120:  # 198: TCF ENABL1
            nxt = 19121
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1669))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TRIM_2f_CMD(m, pc):
    """Colossus237.TVCRESTARTS.TRIM/CMD"""
    while True:
        if pc == 19121:  # 201: EXTEND
            nxt = 19122
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19122:  # 202: DCA PACTOFF
            nxt = 19123
            try:
                m.charge(3)
                t_h = m.read16(m.addr(789))
                t_l = m.read16(nat.add(m.addr(789), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19123:  # 203: DXCH PCMD
            nxt = 19124
            try:
                m.charge(3)
                t_h = m.read16(m.addr(921))
                t_l = m.read16(nat.add(m.addr(921), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(921), t_a)
                m.write16(nat.add(m.addr(921), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19124:  # 204: TCF ENABL1
            nxt = 19125
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1669))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TSTINITJ(m, pc):
    """Colossus237.TVCRESTARTS.TSTINITJ"""
    while True:
        if pc == 19125:  # 207: CAF ZERO
            nxt = 19126
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19126:  # 208: TS STROKER
            nxt = 19127
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(908), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 19128
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19127:  # 211: TCF CHKSTRK +4
            nxt = 19128
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1707))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def EXRSTRT(m, pc):
    """Colossus237.TVCRESTARTS.EXRSTRT"""
    while True:
        if pc == 19128:  # 213: INDEX TVCEXPHS
            nxt = 19129
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(945))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19129:  # 214: CAF TVCEXADR
            nxt = 19130
            try:
                t_r = m.reword(14016, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19129)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1728)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 19130:  # 215: INDEX A
            nxt = 19131
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 19131:  # 216: TCF 0
            nxt = 19132
            try:
                t_r = m.reword(4096, 0, 'tcf')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 19131)
                    raise _Out
                m.charge(1)
                nxt = m.jump(m.addr(0))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc
