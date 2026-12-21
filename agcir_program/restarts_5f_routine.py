"""RESTARTS_ROUTINE（IR から書き出した。言語だけを変えた写し）。"""

from agcir_runtime import agcmem, nat, ones
from agcir_runtime.machine import Hole
from . import _generic


class _Out(Exception):
    pass


def ITSINDIR(m, pc):
    """Colossus237.RESTARTS_ROUTINE.ITSINDIR"""
    while True:
        if pc == 2807:  # 93: LXCH GOLOC +1
            nxt = 2808
            try:
                m.charge(2)
                t_k = m.read16(m.addr(454))
                t_r = m.read16(1)
                m.write16(m.addr(454), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2808:  # 94: LXCH BB
            nxt = 2809
            try:
                m.charge(2)
                t_k = m.read16(m.addr(6))
                t_r = m.read16(1)
                m.write16(m.addr(6), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2809:  # 96: NDX A
            nxt = 2810
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 2810:  # 97: CA 1
            nxt = 2811
            try:
                t_r = m.reword(12289, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 2810)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2811:  # 99: LXCH BB
            nxt = 2812
            try:
                m.charge(2)
                t_k = m.read16(m.addr(6))
                t_r = m.read16(1)
                m.write16(m.addr(6), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2812:  # 100: LXCH GOLOC +1
            nxt = 2813
            try:
                m.charge(2)
                t_k = m.read16(m.addr(454))
                t_r = m.read16(1)
                m.write16(m.addr(454), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2813:  # 102: TCF FINDTIME
            nxt = 2814
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1915))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ITSLGCL1(m, pc):
    """Colossus237.RESTARTS_ROUTINE.ITSLGCL1"""
    while True:
        if pc == 2814:  # 212: LXCH GOLOC +1
            nxt = 2815
            try:
                m.charge(2)
                t_k = m.read16(m.addr(454))
                t_r = m.read16(1)
                m.write16(m.addr(454), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2815:  # 213: LXCH BB
            nxt = 2816
            try:
                m.charge(2)
                t_k = m.read16(m.addr(6))
                t_r = m.read16(1)
                m.write16(m.addr(6), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2816:  # 214: LXCH GOLOC +1
            nxt = 2817
            try:
                m.charge(2)
                t_k = m.read16(m.addr(454))
                t_r = m.read16(1)
                m.write16(m.addr(454), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2817:  # 216: EXTEND
            nxt = 2818
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 2818:  # 217: NDX A
            nxt = 2819
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(0))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 2819:  # 218: DCA 0
            nxt = 2820
            try:
                t_r = m.reword(12289, 1, 'dca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 2819)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(0))
                t_l = m.read16(nat.add(m.addr(0), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2820:  # 220: LXCH GOLOC +1
            nxt = 2821
            try:
                m.charge(2)
                t_k = m.read16(m.addr(454))
                t_r = m.read16(1)
                m.write16(m.addr(454), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2821:  # 221: LXCH BB
            nxt = 2822
            try:
                m.charge(2)
                t_k = m.read16(m.addr(6))
                t_r = m.read16(1)
                m.write16(m.addr(6), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2822:  # 222: LXCH GOLOC +1
            nxt = 2823
            try:
                m.charge(2)
                t_k = m.read16(m.addr(454))
                t_r = m.read16(1)
                m.write16(m.addr(454), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 2823:  # 224: TCF ITSLGCL2
            nxt = 2824
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1985))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def RESTARTS(m, pc):
    """Colossus237.RESTARTS_ROUTINE.RESTARTS"""
    while True:
        if pc == 5968:  # 25: CA MPAC +5
            nxt = 5969
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(113)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5969:  # 26: DOUBLE
            nxt = 5970
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5970:  # 27: TS TEMP2G
            nxt = 5971
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(109), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 5972
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5971:  # 29: CA PHS2CADR
            nxt = 5972
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2034)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5972:  # 30: TS TEMPSWCH
            nxt = 5973
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(111), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 5974
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5973:  # 32: CA RTRNCADR
            nxt = 5974
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1903)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5974:  # 33: TS GOLOC +2
            nxt = 5975
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(455), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 5976
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5975:  # 35: CA TEMPPHS
            nxt = 5976
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(108)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5976:  # 36: MASK OCT1400
            nxt = 5977
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2532))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5977:  # 37: CCS A
            nxt = 5978
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 5981
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 5980
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 5979
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5978:  # 38: TCF ITSAVAR
            nxt = 5979
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1891))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def GETPART2(m, pc):
    """Colossus237.RESTARTS_ROUTINE.GETPART2"""
    while True:
        if pc == 5979:  # 40: CCS TEMPPHS
            nxt = 5980
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(108)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 5983
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 5982
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 5981
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5980:  # 41: CCS A
            nxt = 5981
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 5984
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 5983
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 5982
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5981:  # 42: TCF ITSATBL
            nxt = 5982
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
        if pc == 5982:  # 44: CA PRIO14
            nxt = 5983
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2545)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5983:  # 45: TC FINDVAC
            nxt = 5984
            try:
                m.charge(1)
                m.write16(2, 1888)
                nxt = m.jump(m.addr(2594))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5986:  # 49: TC RTRNCADR
            nxt = 5987
            try:
                m.charge(1)
                m.write16(2, 1891)
                nxt = m.jump(m.addr(1903))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ITSAVAR(m, pc):
    """Colossus237.RESTARTS_ROUTINE.ITSAVAR"""
    while True:
        if pc == 5987:  # 51: MASK OCT1400
            nxt = 5988
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2532))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5988:  # 52: CCS A
            nxt = 5989
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 5992
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 5991
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 5990
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5989:  # 53: TCF ITSLIKEB
            nxt = 5990
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1932))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5990:  # 55: EXTEND
            nxt = 5991
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 5991:  # 56: NDX TEMP2G
            nxt = 5992
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(109))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 5992:  # 57: DCA PHSNAME1
            nxt = 5993
            try:
                t_r = m.reword(13087, 1, 'dca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 5992)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(798))
                t_l = m.read16(nat.add(m.addr(798), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5993:  # 58: DXCH GOLOC
            nxt = 5994
            try:
                m.charge(3)
                t_h = m.read16(m.addr(453))
                t_l = m.read16(nat.add(m.addr(453), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(453), t_a)
                m.write16(nat.add(m.addr(453), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5994:  # 60: CA TEMPPHS
            nxt = 5995
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(108)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5995:  # 61: MASK OCT7
            nxt = 5996
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2510))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5996:  # 62: AD MINUS2
            nxt = 5997
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(4045))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5997:  # 63: CCS A
            nxt = 5998
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 6001
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 6000
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 5999
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 5998:  # 64: TCF ITSLNGCL
            nxt = 5999
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2006))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def RTRNCADR(m, pc):
    """Colossus237.RESTARTS_ROUTINE.RTRNCADR"""
    while True:
        if pc == 5999:  # 67: TC SWRETURN
            nxt = 6000
            try:
                m.charge(1)
                m.write16(2, 1904)
                nxt = m.jump(m.addr(2424))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6000:  # 68: TCF ITSAWAIT
            nxt = 6001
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
        if pc == 6001:  # 70: TCF ITSAJOB
            nxt = 6002
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1943))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ITSAWAIT(m, pc):
    """Colossus237.RESTARTS_ROUTINE.ITSAWAIT"""
    while True:
        if pc == 6002:  # 72: CA WTLTCADR
            nxt = 6003
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2038)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6003:  # 73: TS GOLOC -1
            nxt = 6004
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(452), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6005
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6004:  # 75: NDX TEMP2G
            nxt = 6005
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(109))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6005:  # 76: CA PHSPRDT1
            nxt = 6006
            try:
                t_r = m.reword(12844, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 6005)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(556)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def TIMETEST(m, pc):
    """Colossus237.RESTARTS_ROUTINE.TIMETEST"""
    while True:
        if pc == 6006:  # 77: CCS A
            nxt = 6007
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 6010
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 6009
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 6008
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6007:  # 78: INCR A
            nxt = 6008
            try:
                m.charge(2)
                m.write16(m.addr(0), ones.add16(m.read16(m.addr(0)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6008:  # 79: TCF FINDTIME
            nxt = 6009
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1915))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6009:  # 81: TCF ITSINDIR
            nxt = 6010
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2807))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6010:  # 83: TCF IMEDIATE
            nxt = 6011
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1930))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def FINDTIME(m, pc):
    """Colossus237.RESTARTS_ROUTINE.FINDTIME"""
    while True:
        if pc == 6011:  # 112: COM
            nxt = 6012
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6012:  # 113: TS L
            nxt = 6013
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(1), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6014
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6013:  # 114: NDX TEMP2G
            nxt = 6014
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(109))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6014:  # 115: CS TBASE1
            nxt = 6015
            try:
                t_r = m.reword(16939, 0, 'cs')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 6014)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(555))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6015:  # 116: EXTEND
            nxt = 6016
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6016:  # 118: SU TIME1
            nxt = 6017
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), ones.neg16(m.read16(m.addr(21)))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6017:  # 119: CCS A
            nxt = 6018
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 6021
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 6020
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 6019
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6018:  # 120: COM
            nxt = 6019
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6019:  # 121: AD OCT37776
            nxt = 6020
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(4032))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6020:  # 122: AD ONE
            nxt = 6021
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6021:  # 123: AD L
            nxt = 6022
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6022:  # 124: CCS A
            nxt = 6023
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 6026
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 6025
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 6024
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6023:  # 125: CA ZERO
            nxt = 6024
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2508)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6024:  # 126: TCF +2
            nxt = 6025
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1930))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6025:  # 127: TCF +1
            nxt = 6026
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1930))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def IMEDIATE(m, pc):
    """Colossus237.RESTARTS_ROUTINE.IMEDIATE"""
    while True:
        if pc == 6026:  # 128: AD ONE
            nxt = 6027
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(2506))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6027:  # 129: TC GOLOC -1
            nxt = 6028
            try:
                m.charge(1)
                m.write16(2, 1932)
                nxt = m.jump(m.addr(452))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ITSLIKEB(m, pc):
    """Colossus237.RESTARTS_ROUTINE.ITSLIKEB"""
    while True:
        if pc == 6028:  # 130: CA RTRNCADR
            nxt = 6029
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1903)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6029:  # 131: TS TEMPSWCH
            nxt = 6030
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(111), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6031
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6030:  # 133: CA PRT2CADR
            nxt = 6031
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2035)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6031:  # 134: TS GOLOC +2
            nxt = 6032
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(455), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6033
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6032:  # 136: CA TEMPPHS
            nxt = 6033
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(108)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6033:  # 137: MASK OCT177
            nxt = 6034
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(3107))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6034:  # 138: TS TEMPPHS
            nxt = 6035
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(108), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6036
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6035:  # 140: EXTEND
            nxt = 6036
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6036:  # 141: NDX TEMP2G
            nxt = 6037
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(109))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6037:  # 142: DCA PHSNAME1
            nxt = 6038
            try:
                t_r = m.reword(13087, 1, 'dca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 6037)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(798))
                t_l = m.read16(nat.add(m.addr(798), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6038:  # 143: DXCH GOLOC
            nxt = 6039
            try:
                m.charge(3)
                t_h = m.read16(m.addr(453))
                t_l = m.read16(nat.add(m.addr(453), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(453), t_a)
                m.write16(nat.add(m.addr(453), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ITSAJOB(m, pc):
    """Colossus237.RESTARTS_ROUTINE.ITSAJOB"""
    while True:
        if pc == 6039:  # 145: NDX TEMP2G
            nxt = 6040
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(109))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6040:  # 146: CA PHSPRDT1
            nxt = 6041
            try:
                t_r = m.reword(12844, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 6040)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(556)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CHKNOVAC(m, pc):
    """Colossus237.RESTARTS_ROUTINE.CHKNOVAC"""
    while True:
        if pc == 6041:  # 147: TS GOLOC -1
            nxt = 6042
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(452), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6043
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6042:  # 148: EXTEND
            nxt = 6043
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6043:  # 149: BZMF ITSNOVAC
            nxt = 6044
            try:
                if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
                    m.charge(1)
                    nxt = m.jump(m.addr(1951))
                    raise _Out
                else:
                    m.charge(2)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6044:  # 151: CAF FVACCADR
            nxt = 6045
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2037)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6045:  # 152: XCH GOLOC -1
            nxt = 6046
            try:
                m.charge(2)
                t_k = m.read16(m.addr(452))
                t_r = m.read16(0)
                m.write16(m.addr(452), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6046:  # 153: TC GOLOC -1
            nxt = 6047
            try:
                m.charge(1)
                m.write16(2, 1951)
                nxt = m.jump(m.addr(452))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ITSNOVAC(m, pc):
    """Colossus237.RESTARTS_ROUTINE.ITSNOVAC"""
    while True:
        if pc == 6047:  # 155: CAF NOVACADR
            nxt = 6048
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2039)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6048:  # 156: XCH GOLOC -1
            nxt = 6049
            try:
                m.charge(2)
                t_k = m.read16(m.addr(452))
                t_r = m.read16(0)
                m.write16(m.addr(452), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6049:  # 157: COM
            nxt = 6050
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(0)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6050:  # 158: TC GOLOC -1
            nxt = 6051
            try:
                m.charge(1)
                m.write16(2, 1955)
                nxt = m.jump(m.addr(452))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ITSATBL(m, pc):
    """Colossus237.RESTARTS_ROUTINE.ITSATBL"""
    while True:
        if pc == 6051:  # 160: TS CYR
            nxt = 6052
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(16), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6053
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6052:  # 161: CCS CYR
            nxt = 6053
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(16)))
                m.write16(m.addr(16), ones.ext16(t_k))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 6056
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 6055
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 6054
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6053:  # 162: TCF +1
            nxt = 6054
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1958))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6054:  # 163: TCF ITSEVEN
            nxt = 6055
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2020))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6055:  # 165: CA RTRNCADR
            nxt = 6056
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1903)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6056:  # 166: TS GOLOC +2
            nxt = 6057
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(455), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6058
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6057:  # 169: CA TEMPPHS
            nxt = 6058
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(108)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6058:  # 170: TS SR
            nxt = 6059
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(17), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6060
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6059:  # 171: AD SR
            nxt = 6060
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
        if pc == 6060:  # 172: NDX TEMP2G
            nxt = 6061
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(109))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6061:  # 173: AD SIZETAB +1
            nxt = 6062
            try:
                t_r = m.reword(25601, 0, 'ad')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 6061)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(1025))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6062:  # 174: TS POINTER
            nxt = 6063
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(110), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6064
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def CONTBL2(m, pc):
    """Colossus237.RESTARTS_ROUTINE.CONTBL2"""
    while True:
        if pc == 6063:  # 176: EXTEND
            nxt = 6064
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6064:  # 177: NDX POINTER
            nxt = 6065
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(110))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6065:  # 178: DCA CADRTAB
            nxt = 6066
            try:
                t_r = m.reword(13314, 1, 'dca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 6065)
                    raise _Out
                m.charge(3)
                t_h = m.read16(m.addr(1025))
                t_l = m.read16(nat.add(m.addr(1025), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6066:  # 180: LXCH GOLOC +1
            nxt = 6067
            try:
                m.charge(2)
                t_k = m.read16(m.addr(454))
                t_r = m.read16(1)
                m.write16(m.addr(454), t_r)
                m.write16(1, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6067:  # 182: CCS A
            nxt = 6068
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 6071
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 6070
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 6069
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6068:  # 183: INCR A
            nxt = 6069
            try:
                m.charge(2)
                m.write16(m.addr(0), ones.add16(m.read16(m.addr(0)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6069:  # 184: TCF ITSAJOB2
            nxt = 6070
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2016))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6070:  # 186: INCR A
            nxt = 6071
            try:
                m.charge(2)
                m.write16(m.addr(0), ones.add16(m.read16(m.addr(0)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6071:  # 187: TS GOLOC
            nxt = 6072
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(453), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6073
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6072:  # 189: CA WTLTCADR
            nxt = 6073
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2038)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6073:  # 190: TS GOLOC -1
            nxt = 6074
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(452), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6075
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6074:  # 192: CA GOLOC +1
            nxt = 6075
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(454)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6075:  # 193: MASK BIT10
            nxt = 6076
            try:
                m.charge(2)
                m.write16(0, ones.and16(m.read16(0), m.read16(m.addr(2497))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6076:  # 194: CCS A
            nxt = 6077
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(0)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 6080
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 6079
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 6078
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6077:  # 197: TCF ITSWTLST
            nxt = 6078
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2011))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6078:  # 199: NDX POINTER
            nxt = 6079
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(110))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6079:  # 200: CA PRDTTAB
            nxt = 6080
            try:
                t_r = m.reword(13312, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 6079)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1024)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6080:  # 202: TCF ITSLGCL1
            nxt = 6081
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2814))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ITSLGCL2(m, pc):
    """Colossus237.RESTARTS_ROUTINE.ITSLGCL2"""
    while True:
        if pc == 6081:  # 234: DXCH LONGTIME
            nxt = 6082
            try:
                m.charge(3)
                t_h = m.read16(m.addr(607))
                t_l = m.read16(nat.add(m.addr(607), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(607), t_a)
                m.write16(nat.add(m.addr(607), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6082:  # 236: EXTEND
            nxt = 6083
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6083:  # 237: DCS TIME2
            nxt = 6084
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
        if pc == 6084:  # 238: DAS LONGTIME
            nxt = 6085
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(607), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(607)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(607), 1), t_lo)
                m.write16(m.addr(607), t_hi)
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
        if pc == 6085:  # 239: EXTEND
            nxt = 6086
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6086:  # 240: DCA LONGBASE
            nxt = 6087
            try:
                m.charge(3)
                t_h = m.read16(m.addr(605))
                t_l = m.read16(nat.add(m.addr(605), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6087:  # 241: DAS LONGTIME
            nxt = 6088
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(607), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(607)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(607), 1), t_lo)
                m.write16(m.addr(607), t_hi)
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
        if pc == 6088:  # 243: CCS LONGTIME
            nxt = 6089
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(607)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 6092
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 6091
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 6090
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6089:  # 244: TCF LONGCLCL
            nxt = 6090
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2001))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6090:  # 245: TCF +2
            nxt = 6091
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1996))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6091:  # 246: TCF IMEDIATE -3
            nxt = 6092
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
        if pc == 6092:  # 247: CCS LONGTIME +1
            nxt = 6093
            try:
                m.charge(2)
                t_k = ones.corr15(m.read16(m.addr(608)))
                m.write16(0, ones.ext16(ones.dabs15(t_k)))
                t_c = ones.ccs_case(t_k)
                if ones.eq(t_c, 3):
                    nxt = 6096
                    raise _Out
                else:
                    if ones.eq(t_c, 2):
                        nxt = 6095
                        raise _Out
                    else:
                        if ones.eq(t_c, 1):
                            nxt = 6094
                            raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6093:  # 248: TCF LONGCLCL
            nxt = 6094
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2001))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6094:  # 249: NOOP
            nxt = 6095
            try:
                m.charge(1)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6095:  # 250: TCF IMEDIATE -3
            nxt = 6096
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
        if pc == 6096:  # 251: TCF IMEDIATE
            nxt = 6097
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1930))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def LONGCLCL(m, pc):
    """Colossus237.RESTARTS_ROUTINE.LONGCLCL"""
    while True:
        if pc == 6097:  # 253: CA LGCLCADR
            nxt = 6098
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2036)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6098:  # 254: TS GOLOC -1
            nxt = 6099
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(452), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6100
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6099:  # 256: EXTEND
            nxt = 6100
            try:
                m.charge(1)
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6100:  # 257: DCA LONGTIME
            nxt = 6101
            try:
                m.charge(3)
                t_h = m.read16(m.addr(607))
                t_l = m.read16(nat.add(m.addr(607), 1))
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6101:  # 258: TC GOLOC -1
            nxt = 6102
            try:
                m.charge(1)
                m.write16(2, 2006)
                nxt = m.jump(m.addr(452))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ITSLNGCL(m, pc):
    """Colossus237.RESTARTS_ROUTINE.ITSLNGCL"""
    while True:
        if pc == 6102:  # 260: CA WTLTCADR
            nxt = 6103
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(2038)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6103:  # 261: TS GOLOC -1
            nxt = 6104
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(452), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6105
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6104:  # 263: NDX TEMP2G
            nxt = 6105
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(109))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6105:  # 264: CS PHSPRDT1
            nxt = 6106
            try:
                t_r = m.reword(16940, 0, 'cs')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 6105)
                    raise _Out
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(556))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6106:  # 266: TCF ITSLGCL1
            nxt = 6107
            try:
                m.charge(1)
                nxt = m.jump(m.addr(2814))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ITSWTLST(m, pc):
    """Colossus237.RESTARTS_ROUTINE.ITSWTLST"""
    while True:
        if pc == 6107:  # 268: CS GOLOC +1
            nxt = 6108
            try:
                m.charge(2)
                m.write16(0, ones.neg16(m.read16(m.addr(454))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6108:  # 269: TS GOLOC +1
            nxt = 6109
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(454), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6110
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6109:  # 271: NDX POINTER
            nxt = 6110
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(110))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6110:  # 272: CA PRDTTAB
            nxt = 6111
            try:
                t_r = m.reword(13312, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 6110)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1024)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6111:  # 274: TCF TIMETEST
            nxt = 6112
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1910))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ITSAJOB2(m, pc):
    """Colossus237.RESTARTS_ROUTINE.ITSAJOB2"""
    while True:
        if pc == 6112:  # 276: XCH GOLOC
            nxt = 6113
            try:
                m.charge(2)
                t_k = m.read16(m.addr(453))
                t_r = m.read16(0)
                m.write16(m.addr(453), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6113:  # 278: NDX POINTER
            nxt = 6114
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(110))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6114:  # 279: CA PRDTTAB
            nxt = 6115
            try:
                t_r = m.reword(13312, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 6114)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1024)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6115:  # 281: TCF CHKNOVAC
            nxt = 6116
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

def ITSEVEN(m, pc):
    """Colossus237.RESTARTS_ROUTINE.ITSEVEN"""
    while True:
        if pc == 6116:  # 283: CA TEMPSWCH
            nxt = 6117
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(111)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6117:  # 284: TS GOLOC +2
            nxt = 6118
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(455), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6119
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6118:  # 286: NDX TEMP2G
            nxt = 6119
            try:
                m.charge(2)
                m.idx = m.index_value(m.addr(109))
            except _Out:
                pass
            m.hold = True
            pc = m.between(nxt)
            continue
        if pc == 6119:  # 287: CA SIZETAB
            nxt = 6120
            try:
                t_r = m.reword(13312, 0, 'ca')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 6119)
                    raise _Out
                m.charge(2)
                m.write16(0, m.read16(m.addr(1024)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6120:  # 288: AD TEMPPHS
            nxt = 6121
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(108))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6121:  # 289: AD TEMPPHS
            nxt = 6122
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(108))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6122:  # 290: AD TEMPPHS
            nxt = 6123
            try:
                m.charge(2)
                m.write16(0, ones.add16(m.read16(0), m.read16(m.addr(108))))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6123:  # 291: TS POINTER
            nxt = 6124
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(110), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6125
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6124:  # 293: TCF CONTBL2
            nxt = 6125
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1967))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def PHSPART2(m, pc):
    """Colossus237.RESTARTS_ROUTINE.PHSPART2"""
    while True:
        if pc == 6125:  # 295: CA THREE
            nxt = 6126
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(3212)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6126:  # 296: ADS POINTER
            nxt = 6127
            try:
                m.charge(2)
                t_s = ones.add16(m.read16(0), m.read16(m.addr(110)))
                m.write16(0, t_s)
                m.write16(m.addr(110), t_s)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6127:  # 298: CA RTRNCADR
            nxt = 6128
            try:
                m.charge(2)
                m.write16(0, m.read16(m.addr(1903)))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6128:  # 299: TS GOLOC +2
            nxt = 6129
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(455), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 6130
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 6129:  # 301: TCF CONTBL2
            nxt = 6130
            try:
                m.charge(1)
                nxt = m.jump(m.addr(1967))
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc
