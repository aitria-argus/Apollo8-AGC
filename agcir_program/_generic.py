"""INDEX が語を変えたときに実行する命令（IR から書き出した）。"""

from agcir_runtime import agcmem, nat, ones
from agcir_runtime.machine import Hole


class _Out(Exception):
    pass


def g_AD(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        m.write16(0, ones.add16(m.read16(0), m.read16(t_k)))
    except _Out:
        pass
    return nxt

def g_ADS(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        t_s = ones.add16(m.read16(0), m.read16(t_k))
        m.write16(0, t_s)
        m.write16(t_k, t_s)
    except _Out:
        pass
    return nxt

def g_AUG(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        m.write16(t_k, ones.aug16(m.read16(t_k)))
    except _Out:
        pass
    return nxt

def g_BZF(m, t_k, t_here):
    nxt = t_here + 1
    try:
        if ones.is_zero16(m.read16(0)):
            m.charge(1)
            nxt = m.jump(t_k)
            raise _Out
        else:
            m.charge(2)
    except _Out:
        pass
    return nxt

def g_BZMF(m, t_k, t_here):
    nxt = t_here + 1
    try:
        if nat.or_(ones.is_zero16(m.read16(0)), ones.is_neg16(m.read16(0))):
            m.charge(1)
            nxt = m.jump(t_k)
            raise _Out
        else:
            m.charge(2)
    except _Out:
        pass
    return nxt

def g_CA(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        m.write16(0, m.read16(t_k))
    except _Out:
        pass
    return nxt

def g_CCS(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        t_k = ones.corr15(m.read16(t_k))
        m.write16(0, ones.ext16(ones.dabs15(t_k)))
        t_c = ones.ccs_case(t_k)
        if ones.eq(t_c, 3):
            nxt = t_here + 4
            raise _Out
        else:
            if ones.eq(t_c, 2):
                nxt = t_here + 3
                raise _Out
            else:
                if ones.eq(t_c, 1):
                    nxt = t_here + 2
                    raise _Out
    except _Out:
        pass
    return nxt

def g_CS(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        m.write16(0, ones.neg16(m.read16(t_k)))
    except _Out:
        pass
    return nxt

def g_DAS(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(3)
        t_lo = ones.add16(m.read16(nat.add(t_k, 1)), m.read16(1))
        t_c = ones.overflow(t_lo)
        t_hi = ones.add16(m.read16(t_k), m.read16(0))
        if t_c:
            t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
        m.write16(nat.add(t_k, 1), t_lo)
        m.write16(t_k, t_hi)
        t_o = ones.overflow(t_hi)
        m.write16(0, 0)
        if t_o:
            m.write16(0, ones.plus_one16(t_o))
        m.write16(1, 0)
    except _Out:
        pass
    return nxt

def g_DCA(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(3)
        t_h = m.read16(t_k)
        t_l = m.read16(nat.add(t_k, 1))
        m.write16(0, t_h)
        m.write16(1, t_l)
    except _Out:
        pass
    return nxt

def g_DCS(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(3)
        t_h = ones.neg16(m.read16(t_k))
        t_l = ones.neg16(m.read16(nat.add(t_k, 1)))
        m.write16(0, t_h)
        m.write16(1, t_l)
    except _Out:
        pass
    return nxt

def g_DIM(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        m.write16(t_k, ones.dim16(m.read16(t_k)))
    except _Out:
        pass
    return nxt

def g_DV(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(6)
        t_q = ones.dv(ones.corr15(m.read16(0)), ones.corr15(m.read16(1)), ones.corr15(m.read16(t_k)))
        if ones.eq(t_q, -1):
            raise Hole('dv_range', '|被除数| ≥ |除数|（言語の定義の外）')
        m.write16(0, ones.ext16(ones.dv_q(t_q)))
        m.write16(1, ones.ext16(ones.dv_r(t_q)))
    except _Out:
        pass
    return nxt

def g_DXCH(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(3)
        t_h = m.read16(t_k)
        t_l = m.read16(nat.add(t_k, 1))
        t_a = m.read16(0)
        t_b = m.read16(1)
        m.write16(t_k, t_a)
        m.write16(nat.add(t_k, 1), t_b)
        m.write16(0, t_h)
        m.write16(1, t_l)
    except _Out:
        pass
    return nxt

def g_INCR(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        m.write16(t_k, ones.add16(m.read16(t_k), 1))
    except _Out:
        pass
    return nxt

def g_INDEX(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        m.idx = m.index_value(t_k)
    except _Out:
        pass
    return nxt

def g_LXCH(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        t_k = m.read16(t_k)
        t_r = m.read16(1)
        m.write16(t_k, t_r)
        m.write16(1, t_k)
    except _Out:
        pass
    return nxt

def g_MASK(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        m.write16(0, ones.and16(m.read16(0), m.read16(t_k)))
    except _Out:
        pass
    return nxt

def g_MP(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(3)
        t_x = m.read16(0)
        t_y = ones.corr15(m.read16(t_k))
        m.write16(0, ones.ext16(ones.mul16_hi(t_x, t_y)))
        m.write16(1, ones.ext16(ones.mul16_lo(t_x, t_y)))
    except _Out:
        pass
    return nxt

def g_MSU(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        m.write16(0, ones.ext16(ones.msu15(ones.corr15(m.read16(0)), ones.corr15(m.read16(t_k)))))
    except _Out:
        pass
    return nxt

def g_QXCH(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        t_k = m.read16(t_k)
        t_r = m.read16(2)
        m.write16(t_k, t_r)
        m.write16(2, t_k)
    except _Out:
        pass
    return nxt

def g_RAND(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        t_v = ones.and16(m.read16(0), m.chan_read(t_k))
        m.write16(0, t_v)
    except _Out:
        pass
    return nxt

def g_READ(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        m.write16(0, m.chan_read(t_k))
    except _Out:
        pass
    return nxt

def g_ROR(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        t_v = ones.or16(m.read16(0), m.chan_read(t_k))
        m.write16(0, t_v)
    except _Out:
        pass
    return nxt

def g_RXOR(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        t_v = ones.xor16(m.read16(0), m.chan_read(t_k))
        m.write16(0, t_v)
    except _Out:
        pass
    return nxt

def g_SU(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        m.write16(0, ones.add16(m.read16(0), ones.neg16(m.read16(t_k))))
    except _Out:
        pass
    return nxt

def g_TC(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(1)
        m.write16(2, agcmem.cpu_of(nat.add(t_here, 1)))
        nxt = m.jump(t_k)
        raise _Out
    except _Out:
        pass
    return nxt

def g_TCF(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(1)
        nxt = m.jump(t_k)
        raise _Out
    except _Out:
        pass
    return nxt

def g_TS(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        t_e = t_k
        if nat.eq(t_e, 0):
            if ones.overflow(m.read16(0)):
                nxt = t_here + 2
                raise _Out
        else:
            t_a = m.read16(0)
            t_ov = ones.overflow(t_a)
            m.write16(t_e, t_a)
            if t_ov:
                m.write16(0, ones.plus_one16(t_ov))
                nxt = t_here + 2
                raise _Out
    except _Out:
        pass
    return nxt

def g_WAND(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        t_v = ones.and16(m.read16(0), m.chan_read(t_k))
        m.write16(0, t_v)
        m.chan_write(t_k, t_v)
    except _Out:
        pass
    return nxt

def g_WOR(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        t_v = ones.or16(m.read16(0), m.chan_read(t_k))
        m.write16(0, t_v)
        m.chan_write(t_k, t_v)
    except _Out:
        pass
    return nxt

def g_WRITE(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        m.chan_write(t_k, m.read16(0))
    except _Out:
        pass
    return nxt

def g_XCH(m, t_k, t_here):
    nxt = t_here + 1
    try:
        m.charge(2)
        t_k = m.read16(t_k)
        t_r = m.read16(0)
        m.write16(t_k, t_r)
        m.write16(0, t_k)
    except _Out:
        pass
    return nxt


GENERIC = {
    'AD': g_AD,
    'ADS': g_ADS,
    'AUG': g_AUG,
    'BZF': g_BZF,
    'BZMF': g_BZMF,
    'CA': g_CA,
    'CCS': g_CCS,
    'CS': g_CS,
    'DAS': g_DAS,
    'DCA': g_DCA,
    'DCS': g_DCS,
    'DIM': g_DIM,
    'DV': g_DV,
    'DXCH': g_DXCH,
    'INCR': g_INCR,
    'INDEX': g_INDEX,
    'LXCH': g_LXCH,
    'MASK': g_MASK,
    'MP': g_MP,
    'MSU': g_MSU,
    'QXCH': g_QXCH,
    'RAND': g_RAND,
    'READ': g_READ,
    'ROR': g_ROR,
    'RXOR': g_RXOR,
    'SU': g_SU,
    'TC': g_TC,
    'TCF': g_TCF,
    'TS': g_TS,
    'WAND': g_WAND,
    'WOR': g_WOR,
    'WRITE': g_WRITE,
    'XCH': g_XCH,
}
