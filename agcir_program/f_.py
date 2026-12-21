"""（IR から書き出した。言語だけを変えた写し）。"""

from agcir_runtime import agcmem, nat, ones
from agcir_runtime.machine import Hole
from . import _generic


class _Out(Exception):
    pass


def INITVEL4_40_rinit(m, pc):
    """Colossus237.P34-P35,_P74-P75.INITVEL4@rinit"""
    while True:
        if pc == 13412:  # 1198: STODL  VIPRIME
            nxt = 13413
            try:
                m.write16(116, agcmem.cpu_of(13412))
                m.write_raw(2097151, 1061988)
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
        return pc

def MOVEACSM_40_rrectcsm(m, pc):
    """Colossus237.INTEGRATION_INITIALIZATION.MOVEACSM@rrectcsm"""
    while True:
        if pc == 15790:  # 332: TS RRECTCSM
            nxt = 15791
            try:
                t_r = m.reword(23404, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 15790)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(876), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 15792
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def MOVEALEM_40_rrectcsm(m, pc):
    """Colossus237.INTEGRATION_INITIALIZATION.MOVEALEM@rrectcsm"""
    while True:
        if pc == 15833:  # 388: TS RRECTLEM
            nxt = 15834
            try:
                t_r = m.reword(23446, 0, 'ts')
                if t_r is not None:
                    nxt = _generic.GENERIC[t_r[0]](m, t_r[1], 15833)
                    raise _Out
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(918), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 15835
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def S40_2e_8_40_csteer(m, pc):
    """Colossus237.P40-P47.S40·8@csteer"""
    while True:
        if pc == 18537:  # 1580: STORE  VGPREV
            nxt = 18538
            try:
                m.write16(116, agcmem.cpu_of(18537))
                m.write_raw(2097151, 0)
                t_p = 2000
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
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

def NOTYET_40_cm_5f_flags(m, pc):
    """Colossus237.CM_ENTRY_DIGITAL_AUTOPILOT.NOTYET@cm_flags"""
    while True:
        if pc == 21393:  # 213: ADS CM/FLAGS
            nxt = 21394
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
        return pc

def RCSATT_40_holdflag(m, pc):
    """Colossus237.RCS-CSM_DIGITAL_AUTOPILOT.RCSATT@holdflag"""
    while True:
        if pc == 21586:  # 55: TS HOLDFLAG
            nxt = 21587
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(730), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21588
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def ZEROJET_40_spndx(m, pc):
    """Colossus237.RCS-CSM_DIGITAL_AUTOPILOT.ZEROJET@spndx"""
    while True:
        if pc == 21903:  # 621: TS SPNDX
            nxt = 21904
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(838), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 21905
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def MANUSTAT_40_holdflag(m, pc):
    """Colossus237.KALCMANU_STEERING.MANUSTAT@holdflag"""
    while True:
        if pc == 23147:  # 127: TS HOLDFLAG
            nxt = 23148
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(730), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 23149
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def P40TTOG_40_dvtotal(m, pc):
    """Colossus237.P40-P47.P40TTOG@dvtotal"""
    while True:
        if pc == 24619:  # 80: STORE  DVTOTAL
            nxt = 24620
            try:
                m.write16(116, agcmem.cpu_of(24619))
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
        return pc

def IGNITION_40_cphix(m, pc):
    """Colossus237.P40-P47.IGNITION@cphix"""
    while True:
        if pc == 24944:  # 494: DXCH TEVENT
            nxt = 24945
            try:
                m.charge(3)
                t_h = m.read16(m.addr(734))
                t_l = m.read16(nat.add(m.addr(734), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(734), t_a)
                m.write16(nat.add(m.addr(734), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def IMPLBURN_40_lat_5f_spl(m, pc):
    """Colossus237.P40-P47.IMPLBURN@lat_spl"""
    while True:
        if pc == 25013:  # 585: DXCH TIG
            nxt = 25014
            try:
                m.charge(3)
                t_h = m.read16(m.addr(778))
                t_l = m.read16(nat.add(m.addr(778), 1))
                t_a = m.read16(0)
                t_b = m.read16(1)
                m.write16(m.addr(778), t_a)
                m.write16(nat.add(m.addr(778), 1), t_b)
                m.write16(0, t_h)
                m.write16(1, t_l)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 25016:  # 588: DAS TIG
            nxt = 25017
            try:
                m.charge(3)
                t_lo = ones.add16(m.read16(nat.add(m.addr(778), 1)), m.read16(1))
                t_c = ones.overflow(t_lo)
                t_hi = ones.add16(m.read16(m.addr(778)), m.read16(0))
                if t_c:
                    t_hi = ones.add16(t_hi, ones.plus_one16(t_c))
                m.write16(nat.add(m.addr(778), 1), t_lo)
                m.write16(m.addr(778), t_hi)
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

def NBPOSPL_40_azimuth(m, pc):
    """Colossus237.IMU_CALIBRATION_AND_ALIGNMENT.NBPOSPL@azimuth"""
    while True:
        if pc == 31776:  # 65: TS ZERONDX1
            nxt = 31777
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(941), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 31778
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 31806:  # 96: INCR NDXCTR
            nxt = 31807
            try:
                m.charge(2)
                m.write16(m.addr(785), ones.add16(m.read16(m.addr(785)), 1))
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def RSTGTS1_40_azimuth(m, pc):
    """Colossus237.IMU_CALIBRATION_AND_ALIGNMENT.RSTGTS1@azimuth"""
    while True:
        if pc == 32048:  # 490: TS GTSWTLT1
            nxt = 32049
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(933), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 32050
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32055:  # 497: TS ZERONDX1
            nxt = 32056
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(941), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 32057
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32063:  # 505: STOVL  ALX1S
            nxt = 32064
            try:
                m.write16(116, agcmem.cpu_of(32063))
                m.write_raw(2097151, 1080639)
                t_p = 1324
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
                m.write16(4, agcmem.fbank_reg(t_j, m.read16(4)))
                nxt = t_j
                raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 32076:  # 519: TS ERECTIME
            nxt = 32077
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(934), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 32078
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def MATRXJOB_40_polynum(m, pc):
    """Colossus237.P11.MATRXJOB@polynum"""
    while True:
        if pc == 32905:  # 304: STORE  SATRLRT
            nxt = 32906
            try:
                m.write16(116, agcmem.cpu_of(32905))
                m.write_raw(2097151, 0)
                t_p = 1728
                m.write16(3, agcmem.ebank_reg(t_p, m.read16(3)))
                m.write16(4, agcmem.fbank_reg(t_p, m.read16(4)))
                m.write16(78, agcmem.cpu_of(t_p))
                m.write16(2, agcmem.cpu_of(3096))
                t_j = 3331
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

def MATRXJOB_40_gdt_5f_2(m, pc):
    """Colossus237.P11.MATRXJOB@gdt_2"""
    while True:
        if pc == 32912:  # 313: DXCH AVGEXIT
            nxt = 32913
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
        return pc

def MATRXJOB_40_tbase1(m, pc):
    """Colossus237.P11.MATRXJOB@tbase1"""
    while True:
        if pc == 32919:  # 324: TS TBASE5
            nxt = 32920
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(563), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 32921
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def REDO5_2e_5_40_tbase1(m, pc):
    """Colossus237.SERVICER207.REDO5·5@tbase1"""
    while True:
        if pc == 36281:  # 286: TS TBASE6
            nxt = 36282
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(565), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 36283
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc

def REDO5_2e_5_40_temproll(m, pc):
    """Colossus237.SERVICER207.REDO5·5@temproll"""
    while True:
        if pc == 36301:  # 308: XCH XPIPBUF
            nxt = 36302
            try:
                m.charge(2)
                t_k = m.read16(m.addr(859))
                t_r = m.read16(0)
                m.write16(m.addr(859), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 36302:  # 309: TS XOLDBUF
            nxt = 36303
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(862), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 36304
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 36304:  # 312: XCH YPIPBUF
            nxt = 36305
            try:
                m.charge(2)
                t_k = m.read16(m.addr(860))
                t_r = m.read16(0)
                m.write16(m.addr(860), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 36305:  # 313: TS YOLDBUF
            nxt = 36306
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(863), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 36307
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 36307:  # 316: XCH ZPIPBUF
            nxt = 36308
            try:
                m.charge(2)
                t_k = m.read16(m.addr(861))
                t_r = m.read16(0)
                m.write16(m.addr(861), t_r)
                m.write16(0, t_k)
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        if pc == 36308:  # 317: TS ZOLDBUF
            nxt = 36309
            try:
                m.charge(2)
                t_a = m.read16(0)
                t_ov = ones.overflow(t_a)
                m.write16(m.addr(864), t_a)
                if t_ov:
                    m.write16(0, ones.plus_one16(t_ov))
                    nxt = 36310
                    raise _Out
            except _Out:
                pass
            m.idx = 0
            m.hold = False
            pc = m.between(nxt)
            continue
        return pc
