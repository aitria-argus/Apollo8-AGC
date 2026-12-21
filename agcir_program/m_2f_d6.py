"""M/D6（IR から書き出した。言語だけを変えた写し）。"""

from agcir_runtime import agcmem, nat, ones
from agcir_runtime.machine import Hole
from . import _generic


class _Out(Exception):
    pass


def SEUDOPOO_40_dnlstadr(m, pc):
    """Colossus237.FRESH_START_AND_RESTART.SEUDOPOO@dnlstadr"""
    while True:
        if pc == 8309:  # 921: TS DNLSTCOD
            nxt = 8310
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(218), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 8311
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DOFSTART_40_dnlstadr(m, pc):
    """Colossus237.FRESH_START_AND_RESTART.DOFSTART@dnlstadr"""
    while True:
        if pc == 9481:  # 170: TS DNLSTCOD
            nxt = 9482
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(218), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 9483
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def STARTSUB(m, pc):
    """Colossus237.FRESH_START_AND_RESTART.STARTSUB"""
    while True:
        if pc == 9704:  # 453: CAF LDNPHAS1
            nxt = 9705
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1637)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9705:  # 454: TS DNTMGOTO
            nxt = 9706
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(221), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 9707
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9706:  # 459: CA POSMAX
            nxt = 9707
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2490)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9707:  # 460: TS TIME3
            nxt = 9708
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(22), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 9709
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9708:  # 461: AD MINUS2
            nxt = 9709
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(4045))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9709:  # 462: TS TIME4
            nxt = 9710
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(23), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 9711
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9710:  # 463: AD NEGONE
            nxt = 9711
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(4046))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9711:  # 464: TS TIME5
            nxt = 9712
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(24), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 9713
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DODOWNTM(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.DODOWNTM"""
    while True:
        if pc == 9945:  # 156: TS BANKRUPT
            nxt = 9946
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(14), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 9947
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9946:  # 157: EXTEND
            nxt = 9947
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 9947:  # 158: QXCH QRUPT
            nxt = 9948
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
        if pc == 9948:  # 159: CA BIT7
            nxt = 9949
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2500)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9949:  # 160: EXTEND
            nxt = 9950
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 9950:  # 161: WOR CHAN13
            nxt = 9951
            try:
                m.charge(2)
                t_v = ones.or16(m.read16(0), m.chan_read(m.addr(11)))
                m.write16(0, t_v)
                m.chan_write(m.addr(11), t_v)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9951:  # 162: TC DNTMGOTO
            nxt = 9952
            try:
                m.charge(1)
                m.write16(2, 1760)
                nxt = m.jump(m.addr(221))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DNPHASE1(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.DNPHASE1"""
    while True:
        if pc == 9952:  # 164: CA NEGONE
            nxt = 9953
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(4046)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9953:  # 165: TS SUBLIST
            nxt = 9954
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(223), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 9955
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9954:  # 166: TS DNECADR
            nxt = 9955
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(222), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 9956
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9955:  # 167: CA LDNPHAS2
            nxt = 9956
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1843)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9956:  # 168: TS DNTMGOTO
            nxt = 9957
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(221), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 9958
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9957:  # 169: TCF NEWLIST
            nxt = 9958
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1777))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DNPHASE2(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.DNPHASE2"""
    while True:
        if pc == 9958:  # 170: CCS DNECADR
            nxt = 9959
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(222)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 9962
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 9961
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 9960
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DODNADR(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.DODNADR"""
    while True:
        if pc == 9959:  # 171: TC FETCH2WD
            nxt = 9960
            try:
                m.charge(1)
                m.write16(2, 1768)
                nxt = m.jump(m.addr(1854))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9961:  # 173: TCF +1
            nxt = 9962
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1770))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9962:  # 175: CCS SUBLIST
            nxt = 9963
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(223)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 9966
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 9965
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 9964
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9963:  # 177: TCF NEXTINSL
            nxt = 9964
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1865))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CHKLIST(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.CHKLIST"""
    while True:
        if pc == 9965:  # 180: CA CTLIST
            nxt = 9966
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(220)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9966:  # 181: EXTEND
            nxt = 9967
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 9967:  # 182: BZMF NEWLIST
            nxt = 9968
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1777))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9968:  # 183: TCF NEXTINCL
            nxt = 9969
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1782))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NEWLIST(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.NEWLIST"""
    while True:
        if pc == 9969:  # 184: INDEX DNLSTCOD
            nxt = 9970
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(218))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 9970:  # 185: CA DNTABLE
            nxt = 9971
            try:
                t_r = m.reword(13538, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 9970)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1250)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9971:  # 186: TS CTLIST
            nxt = 9972
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(220), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 9973
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9972:  # 187: CS DNLSTCOD
            nxt = 9973
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(218))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9973:  # 188: TCF SENDID +3
            nxt = 9974
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1921))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NEXTINCL(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.NEXTINCL"""
    while True:
        if pc == 9974:  # 189: INDEX CTLIST
            nxt = 9975
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(220))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 9975:  # 190: CA 0
            nxt = 9976
            try:
                t_r = m.reword(12288, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 9975)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9976:  # 191: CCS A
            nxt = 9977
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 9980
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 9979
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 9978
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9977:  # 192: INCR CTLIST
            nxt = 9978
            try:
                m.charge(2)
                m.write16(m.addr(220), ones.add16(m.read16(m.addr(220)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9978:  # 193: TCF +4
            nxt = 9979
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1790))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9979:  # 194: XCH CTLIST
            nxt = 9980
            try:
                m.charge(2)
                t_k = m.read16(m.addr(220))
                t_r = m.read16(0)
                m.write16(m.addr(220), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9980:  # 195: COM
            nxt = 9981
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9981:  # 196: XCH CTLIST
            nxt = 9982
            try:
                m.charge(2)
                t_k = m.read16(m.addr(220))
                t_r = m.read16(0)
                m.write16(m.addr(220), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9982:  # 197: INCR A
            nxt = 9983
            try:
                m.charge(2)
                m.write16(m.addr(0), ones.add16(m.read16(m.addr(0)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9983:  # 198: TS DNECADR
            nxt = 9984
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(222), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 9985
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9984:  # 199: AD MINTIME2
            nxt = 9985
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1768))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9985:  # 200: CCS A
            nxt = 9986
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 9989
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 9988
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 9987
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9986:  # 201: TCF SETWO +1
            nxt = 9987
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
        if pc == 9988:  # 203: TCF SETWO +1
            nxt = 9989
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

def SETWO(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.SETWO"""
    while True:
        if pc == 9989:  # 204: TC WOZERO
            nxt = 9990
            try:
                m.charge(1)
                m.write16(2, 1798)
                nxt = m.jump(m.addr(1816))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9990:  # 205: CA DNECADR
            nxt = 9991
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(222)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9991:  # 206: AD MINB1314
            nxt = 9992
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1795))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9992:  # 207: EXTEND
            nxt = 9993
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 9993:  # 208: BZMF FETCH2WD
            nxt = 9994
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1854))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9994:  # 209: AD MINB12
            nxt = 9995
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(4040))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9995:  # 210: EXTEND
            nxt = 9996
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 9996:  # 211: BZMF DODNPTR
            nxt = 9997
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1820))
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

def DODNCHAN(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.DODNCHAN"""
    while True:
        if pc == 9997:  # 213: TC 6
            nxt = 9998
            try:
                m.charge(1)
                t_e = m.addr(6)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1806)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 9998:  # 214: INDEX DNECADR
            nxt = 9999
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(222))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 9999:  # 215: INDEX 0 -4000
            nxt = 10000
            try:
                t_r = m.reword(18432, 0, 'index')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 9999)
                    raise _Out
                m.charge(2)
                m.idx = m.index_value(m.addr(-2048))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10000:  # 216: TS L
            nxt = 10001
            try:
                t_r = m.reword(22529, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 10000)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10002
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10001:  # 217: TC 6
            nxt = 10002
            try:
                m.charge(1)
                t_e = m.addr(6)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1810)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10002:  # 218: INDEX DNECADR
            nxt = 10003
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(222))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10003:  # 219: INDEX 0 -4001
            nxt = 10004
            try:
                t_r = m.reword(18431, 0, 'index')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 10003)
                    raise _Out
                m.charge(2)
                m.idx = m.index_value(m.addr(-2049))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10004:  # 220: TS DNECADR
            nxt = 10005
            try:
                t_r = m.reword(22750, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 10004)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(222), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10006
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10005:  # 221: CA NEGONE
            nxt = 10006
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(4046)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10006:  # 222: XCH DNECADR
            nxt = 10007
            try:
                m.charge(2)
                t_k = m.read16(m.addr(222))
                t_r = m.read16(0)
                m.write16(m.addr(222), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10007:  # 223: TCF DNTMEXIT
            nxt = 10008
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1876))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def WOZERO(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.WOZERO"""
    while True:
        if pc == 10008:  # 225: CS BIT7
            nxt = 10009
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(2500))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10009:  # 226: EXTEND
            nxt = 10010
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10010:  # 228: WAND CHAN13
            nxt = 10011
            try:
                m.charge(2)
                t_v = ones.and16(m.read16(0), m.chan_read(m.addr(11)))
                m.write16(0, t_v)
                m.chan_write(m.addr(11), t_v)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10011:  # 229: TC Q
            nxt = 10012
            try:
                m.charge(1)
                t_e = m.addr(2)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1820)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DODNPTR(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.DODNPTR"""
    while True:
        if pc == 10012:  # 231: INDEX DNECADR
            nxt = 10013
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(222))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10013:  # 232: RAW 0 0
            nxt = 10014
            try:
                t_r = m.reword(0, 0, 'tc')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 10013)
                    raise _Out
                m.charge(1)
                t_e = m.addr(0)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1822)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10014:  # 233: CCS A
            nxt = 10015
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 10018
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 10017
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 10016
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10015:  # 234: CA DNECADR
            nxt = 10016
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(222)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10016:  # 235: TCF DOSUBLST
            nxt = 10017
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1864))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10017:  # 237: XCH DNECADR
            nxt = 10018
            try:
                m.charge(2)
                t_k = m.read16(m.addr(222))
                t_r = m.read16(0)
                m.write16(m.addr(222), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10018:  # 238: TS SUBLIST
            nxt = 10019
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(223), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10020
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10019:  # 239: CAF ZERO
            nxt = 10020
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10020:  # 240: XCH TMINDEX
            nxt = 10021
            try:
                m.charge(2)
                t_k = m.read16(m.addr(222))
                t_r = m.read16(0)
                m.write16(m.addr(222), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SNAPLOOP(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.SNAPLOOP"""
    while True:
        if pc == 10021:  # 252: TS EBANK
            nxt = 10022
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(3), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10023
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10022:  # 253: MASK LOW8
            nxt = 10023
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2299))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10023:  # 254: EXTEND
            nxt = 10024
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10024:  # 255: INDEX A
            nxt = 10025
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10025:  # 257: DCA 1401
            nxt = 10026
            try:
                t_r = m.reword(13058, 1, 'dca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 10025)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(769))
                t_l = m.read16(nat.add(m.addr(769), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10026:  # 259: INDEX TMINDEX
            nxt = 10027
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(222))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10027:  # 260: DXCH DNTMBUFF
            nxt = 10028
            try:
                t_r = m.reword(21729, 0, 'dxch')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 10027)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(224))
                t_l = m.read16(nat.add(m.addr(224), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(224), t_a)
                m.write16(nat.add(m.addr(224), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10028:  # 261: INCR TMINDEX
            nxt = 10029
            try:
                m.charge(2)
                m.write16(m.addr(222), ones.add16(m.read16(m.addr(222)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10029:  # 262: INCR TMINDEX
            nxt = 10030
            try:
                m.charge(2)
                m.write16(m.addr(222), ones.add16(m.read16(m.addr(222)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SNAPAGN(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.SNAPAGN"""
    while True:
        if pc == 10030:  # 263: INCR SUBLIST
            nxt = 10031
            try:
                m.charge(2)
                m.write16(m.addr(223), ones.add16(m.read16(m.addr(223)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10031:  # 264: INDEX SUBLIST
            nxt = 10032
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(223))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10032:  # 265: RAW 0 0
            nxt = 10033
            try:
                t_r = m.reword(0, 0, 'tc')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 10032)
                    raise _Out
                m.charge(1)
                t_e = m.addr(0)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1841)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10033:  # 266: CCS A
            nxt = 10034
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 10037
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 10036
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 10035
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10034:  # 267: TCF SNAPLOOP
            nxt = 10035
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
        if pc == 10036:  # 269: TS SUBLIST
            nxt = 10037
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(223), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10038
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10037:  # 270: CA NEGONE
            nxt = 10038
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(4046)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10038:  # 271: TS DNECADR
            nxt = 10039
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(222), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10040
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10039:  # 272: XCH SUBLIST
            nxt = 10040
            try:
                m.charge(2)
                t_k = m.read16(m.addr(223))
                t_r = m.read16(0)
                m.write16(m.addr(223), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10040:  # 273: TS EBANK
            nxt = 10041
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(3), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10042
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10041:  # 274: MASK LOW8
            nxt = 10042
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2299))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10042:  # 275: EXTEND
            nxt = 10043
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10043:  # 276: INDEX A
            nxt = 10044
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10044:  # 279: DCA 1401
            nxt = 10045
            try:
                t_r = m.reword(13058, 1, 'dca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 10044)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(769))
                t_l = m.read16(nat.add(m.addr(769), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SNAPEND(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.SNAPEND"""
    while True:
        if pc == 10045:  # 281: TCF DNTMEXIT
            nxt = 10046
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1876))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def FETCH2WD(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.FETCH2WD"""
    while True:
        if pc == 10046:  # 283: CA DNECADR
            nxt = 10047
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(222)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10047:  # 284: TS EBANK
            nxt = 10048
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(3), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10049
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10048:  # 285: MASK LOW8
            nxt = 10049
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2299))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10049:  # 286: TS L
            nxt = 10050
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10051
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10050:  # 287: CA DNADRDCR
            nxt = 10051
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1772)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10051:  # 288: ADS DNECADR
            nxt = 10052
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(222)))
                m.write16(0, t_s)
                m.write16(m.addr(222), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10052:  # 289: EXTEND
            nxt = 10053
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10053:  # 290: INDEX L
            nxt = 10054
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(1))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10054:  # 292: DCA 1400
            nxt = 10055
            try:
                t_r = m.reword(13057, 1, 'dca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 10054)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(768))
                t_l = m.read16(nat.add(m.addr(768), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10055:  # 294: TCF DNTMEXIT
            nxt = 10056
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1876))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DOSUBLST(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.DOSUBLST"""
    while True:
        if pc == 10056:  # 296: TS SUBLIST
            nxt = 10057
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(223), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10058
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def NEXTINSL(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.NEXTINSL"""
    while True:
        if pc == 10057:  # 297: INDEX SUBLIST
            nxt = 10058
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(223))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10058:  # 298: RAW 0 0
            nxt = 10059
            try:
                t_r = m.reword(0, 0, 'tc')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 10058)
                    raise _Out
                m.charge(1)
                t_e = m.addr(0)
                if nat.lt(t_e, 8):
                    t_t = m.read16(t_e)
                    m.write16(2, nat.add(t_e, 1))
                    nxt = m.jump(t_t)
                    raise _Out
                else:
                    m.write16(2, 1867)
                    nxt = m.jump(t_e)
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10059:  # 299: CCS A
            nxt = 10060
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 10063
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 10062
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 10061
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10060:  # 300: INCR SUBLIST
            nxt = 10061
            try:
                m.charge(2)
                m.write16(m.addr(223), ones.add16(m.read16(m.addr(223)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10061:  # 301: TCF +4
            nxt = 10062
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1873))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10062:  # 302: TS SUBLIST
            nxt = 10063
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(223), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10064
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10063:  # 303: CA NEGONE
            nxt = 10064
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(4046)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10064:  # 304: XCH SUBLIST
            nxt = 10065
            try:
                m.charge(2)
                t_k = m.read16(m.addr(223))
                t_r = m.read16(0)
                m.write16(m.addr(223), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10065:  # 305: INCR A
            nxt = 10066
            try:
                m.charge(2)
                m.write16(m.addr(0), ones.add16(m.read16(m.addr(0)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10066:  # 306: TS DNECADR
            nxt = 10067
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(222), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10068
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10067:  # 307: TCF SETWO +2
            nxt = 10068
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
        return pc

def DNTMEXIT(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.DNTMEXIT"""
    while True:
        if pc == 10068:  # 311: EXTEND
            nxt = 10069
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10069:  # 312: WRITE DNTM1
            nxt = 10070
            try:
                m.charge(2)
                m.chan_write(m.addr(28), m.read16(0))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10070:  # 313: CA L
            nxt = 10071
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TMEXITL(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.TMEXITL"""
    while True:
        if pc == 10071:  # 314: EXTEND
            nxt = 10072
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10072:  # 315: WRITE DNTM2
            nxt = 10073
            try:
                m.charge(2)
                m.chan_write(m.addr(29), m.read16(0))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TMRESUME(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.TMRESUME"""
    while True:
        if pc == 10073:  # 316: TCF RESUME
            nxt = 10074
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

def DNDUMPI(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.DNDUMPI"""
    while True:
        if pc == 10074:  # 375: CA ZERO
            nxt = 10075
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10075:  # 376: TS DUMPLOC
            nxt = 10076
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(222), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10077
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10076:  # 377: TC SENDID
            nxt = 10077
            try:
                m.charge(1)
                m.write16(2, 1885)
                nxt = m.jump(m.addr(1918))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10077:  # 378: CA LDNDUMP1
            nxt = 10078
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1892)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10078:  # 379: TS DNTMGOTO
            nxt = 10079
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(221), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10080
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10079:  # 380: CA TIME1
            nxt = 10080
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(21)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10080:  # 381: XCH L
            nxt = 10081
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
        if pc == 10081:  # 382: CA DUMPLOC
            nxt = 10082
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(222)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10082:  # 383: TCF DNTMEXIT
            nxt = 10083
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1876))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DNDUMP(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.DNDUMP"""
    while True:
        if pc == 10085:  # 388: CA TWO
            nxt = 10086
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2505)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10086:  # 389: ADS DUMPLOC
            nxt = 10087
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(222)))
                m.write16(0, t_s)
                m.write16(m.addr(222), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10087:  # 390: MASK LOW8
            nxt = 10088
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2299))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10088:  # 391: CCS A
            nxt = 10089
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 10092
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 10091
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 10090
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10089:  # 392: TCF DNDUMP2
            nxt = 10090
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1906))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10090:  # 393: CA DUMPLOC
            nxt = 10091
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(222)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10091:  # 394: MASK DUMPCNT
            nxt = 10092
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(219))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10092:  # 395: MASK PRIO34
            nxt = 10093
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(4025))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10093:  # 396: CCS A
            nxt = 10094
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 10097
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 10096
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 10095
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10094:  # 397: TCF DNPHASE1
            nxt = 10095
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1760))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10095:  # 399: TCF DNDUMPI +2
            nxt = 10096
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1884))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DNDUMP1(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.DNDUMP1"""
    while True:
        if pc == 10096:  # 401: CA LDNDUMP
            nxt = 10097
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1891)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10097:  # 402: TS DNTMGOTO
            nxt = 10098
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(221), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10099
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def DNDUMP2(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.DNDUMP2"""
    while True:
        if pc == 10098:  # 404: CA DUMPLOC
            nxt = 10099
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(222)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10099:  # 405: TS EBANK
            nxt = 10100
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(3), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10101
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10100:  # 406: MASK LOW8
            nxt = 10101
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2299))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10101:  # 407: TS Q
            nxt = 10102
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(2), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10103
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10102:  # 408: CA NEG0
            nxt = 10103
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2507)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10103:  # 409: TS L
            nxt = 10104
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10105
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10104:  # 410: INDEX Q
            nxt = 10105
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(2))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10105:  # 412: MASK 1401
            nxt = 10106
            try:
                t_r = m.reword(29441, 0, 'mask')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 10105)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(769))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10106:  # 413: XCH L
            nxt = 10107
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
        if pc == 10107:  # 414: INDEX Q
            nxt = 10108
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(2))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10108:  # 415: MASK 1400
            nxt = 10109
            try:
                t_r = m.reword(29440, 0, 'mask')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 10108)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(768))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10109:  # 417: TCF DNTMEXIT
            nxt = 10110
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1876))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def SENDID(m, pc):
    """Colossus237.DOWN-TELEMETRY_PROGRAM.SENDID"""
    while True:
        if pc == 10110:  # 420: EXTEND
            nxt = 10111
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 10111:  # 421: QXCH DNTMGOTO
            nxt = 10112
            try:
                m.charge(2)
                t_k = m.read16(m.addr(221))
                t_r = m.read16(2)
                m.write16(m.addr(221), t_r)
                m.write16(2, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10112:  # 422: CAF ERASID
            nxt = 10113
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2535)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10113:  # 424: TS L
            nxt = 10114
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 10115
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10114:  # 426: TC WOZERO
            nxt = 10115
            try:
                m.charge(1)
                m.write16(2, 1923)
                nxt = m.jump(m.addr(1816))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10115:  # 427: CAF LOWIDCOD
            nxt = 10116
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1024)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 10116:  # 428: XCH L
            nxt = 10117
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
        if pc == 10117:  # 429: TCF DNTMEXIT
            nxt = 10118
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1876))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P61_2e_2_40_dnlstadr(m, pc):
    """Colossus237.P61-P67.P61·2@dnlstadr"""
    while True:
        if pc == 26831:  # 168: TS DNLSTCOD
            nxt = 26832
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(218), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 26833
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def LDLOOP72_40_dnlstadr(m, pc):
    """Colossus237.UPDATE_PROGRAM.LDLOOP72@dnlstadr"""
    while True:
        if pc == 28585:  # 481: TS DNLSTCOD
            nxt = 28586
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(218), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 28587
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc
