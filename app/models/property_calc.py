import CoolProp.CoolProp as CP

FLUID = 'Water'
BAR_TO_PA = 1e5
KJ_PER_KG_TO_J_PER_KG = 1000
J_PER_KG_TO_KJ_PER_KG = 1e-3

def _to_pa(p_bar): return p_bar * BAR_TO_PA
def _to_bar(p_pa): return p_pa / BAR_TO_PA
def _to_k(T_c): return T_c + 273.15
def _to_c(T_k): return T_k - 273.15

def enthalpy_pT(p, T, unit='C'):
    p_pa = _to_pa(p)
    T_k = _to_k(T) if unit.upper() == 'C' else T
    h_jkg = CP.PropsSI('H', 'P', p_pa, 'T', T_k, FLUID)
    return h_jkg * J_PER_KG_TO_KJ_PER_KG

def entropy_pT(p, T, unit='C'):
    p_pa = _to_pa(p)
    T_k = _to_k(T) if unit.upper() == 'C' else T
    s_jkgK = CP.PropsSI('S', 'P', p_pa, 'T', T_k, FLUID)
    return s_jkgK * J_PER_KG_TO_KJ_PER_KG

def internal_energy_pT(p, T, unit='C'):
    p_pa = _to_pa(p)
    T_k = _to_k(T) if unit.upper() == 'C' else T
    u_jkg = CP.PropsSI('U', 'P', p_pa, 'T', T_k, FLUID)
    return u_jkg * J_PER_KG_TO_KJ_PER_KG

def specific_volume_pT(p, T, unit='C'):
    p_pa = _to_pa(p)
    T_k = _to_k(T) if unit.upper() == 'C' else T
    rho = CP.PropsSI('D', 'P', p_pa, 'T', T_k, FLUID)
    return 1.0 / rho

def temperature_ps(p, s, unit='C'):
    p_pa = _to_pa(p)
    s_jkgK = s * KJ_PER_KG_TO_J_PER_KG
    T_k = CP.PropsSI('T', 'P', p_pa, 'S', s_jkgK, FLUID)
    return _to_c(T_k) if unit.upper() == 'C' else T_k

def enthalpy_ps(p, s):
    p_pa = _to_pa(p)
    s_jkgK = s * KJ_PER_KG_TO_J_PER_KG
    h_jkg = CP.PropsSI('H', 'P', p_pa, 'S', s_jkgK, FLUID)
    return h_jkg * J_PER_KG_TO_KJ_PER_KG

def temperature_ph(p, h, unit='C'):
    p_pa = _to_pa(p)
    h_jkg = h * KJ_PER_KG_TO_J_PER_KG
    T_k = CP.PropsSI('T', 'P', p_pa, 'H', h_jkg, FLUID)
    return _to_c(T_k) if unit.upper() == 'C' else T_k

def saturation_temperature(p, unit='C'):
    p_pa = _to_pa(p)
    T_k = CP.PropsSI('T', 'P', p_pa, 'Q', 1, FLUID)
    return _to_c(T_k) if unit.upper() == 'C' else T_k

def saturation_pressure(T, unit='C'):
    T_k = _to_k(T) if unit.upper() == 'C' else T
    p_pa = CP.PropsSI('P', 'T', T_k, 'Q', 1, FLUID)
    return _to_bar(p_pa)

def enthalpy_sat_liquid(p):
    p_pa = _to_pa(p)
    h_jkg = CP.PropsSI('H', 'P', p_pa, 'Q', 0, FLUID)
    return h_jkg * J_PER_KG_TO_KJ_PER_KG

def enthalpy_sat_vapor(p):
    p_pa = _to_pa(p)
    h_jkg = CP.PropsSI('H', 'P', p_pa, 'Q', 1, FLUID)
    return h_jkg * J_PER_KG_TO_KJ_PER_KG

def entropy_sat_liquid(p):
    p_pa = _to_pa(p)
    s_jkgK = CP.PropsSI('S', 'P', p_pa, 'Q', 0, FLUID)
    return s_jkgK * J_PER_KG_TO_KJ_PER_KG

def entropy_sat_vapor(p):
    p_pa = _to_pa(p)
    s_jkgK = CP.PropsSI('S', 'P', p_pa, 'Q', 1, FLUID)
    return s_jkgK * J_PER_KG_TO_KJ_PER_KG

def latent_heat(p):
    p_pa = _to_pa(p)
    h_f_jkg = CP.PropsSI('H', 'P', p_pa, 'Q', 0, FLUID)
    h_g_jkg = CP.PropsSI('H', 'P', p_pa, 'Q', 1, FLUID)
    return (h_g_jkg - h_f_jkg) * J_PER_KG_TO_KJ_PER_KG

def enthalpy_px(p, x):
    if x < 0 or x > 1: raise ValueError("Quality must be between 0 and 1")
    p_pa = _to_pa(p)
    h_jkg = CP.PropsSI('H', 'P', p_pa, 'Q', x, FLUID)
    return h_jkg * J_PER_KG_TO_KJ_PER_KG

def entropy_px(p, x):
    if x < 0 or x > 1: raise ValueError("Quality must be between 0 and 1")
    p_pa = _to_pa(p)
    s_jkgK = CP.PropsSI('S', 'P', p_pa, 'Q', x, FLUID)
    return s_jkgK * J_PER_KG_TO_KJ_PER_KG

def quality_ph(p, h):
    p_pa = _to_pa(p)
    h_jkg = h * KJ_PER_KG_TO_J_PER_KG
    h_f_jkg = CP.PropsSI('H', 'P', p_pa, 'Q', 0, FLUID)
    h_g_jkg = CP.PropsSI('H', 'P', p_pa, 'Q', 1, FLUID)
    h_f = h_f_jkg * J_PER_KG_TO_KJ_PER_KG
    h_g = h_g_jkg * J_PER_KG_TO_KJ_PER_KG
    if h < h_f:
        return -2.0
    elif h > h_g:
        return -1.0
    else:
        return (h - h_f) / (h_g - h_f)

def phase(p, T, unit='C'):
    p_pa = _to_pa(p)
    T_k = _to_k(T) if unit.upper() == 'C' else T
    T_crit = CP.PropsSI('Tcrit', FLUID)
    p_crit = CP.PropsSI('Pcrit', FLUID)
    if T_k >= T_crit and p_pa >= p_crit:
        return 'supercritical'
    T_sat = CP.PropsSI('T', 'P', p_pa, 'Q', 1, FLUID)
    if abs(T_k - T_sat) < 0.01:
        return 'saturation'
    elif T_k < T_sat:
        return 'liquid'
    else:
        return 'vapor'

def critical_point():
    T_k = CP.PropsSI('Tcrit', FLUID)
    p_pa = CP.PropsSI('Pcrit', FLUID)
    return _to_c(T_k), _to_bar(p_pa)