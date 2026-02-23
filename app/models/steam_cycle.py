from . import property_calc as prop
from . import state_definitions as states

class SteamCycle:
    def __init__(self, p_boiler, T_boiler=None, T_superheat=0, eta_pump=0.85, T_approach=10):
        self.p_boiler = p_boiler
        if T_boiler is not None:
            self.T_boiler = T_boiler
        else:
            T_sat = prop.saturation_temperature(p_boiler)
            self.T_boiler = T_sat + T_superheat
        self.eta_pump = eta_pump
        self.T_approach = T_approach

    def calculate(self, Q_htc_mj_per_h, T_htc):
        Q_htc_kw = Q_htc_mj_per_h * 1000 / 3600.0
        T_cond = T_htc + self.T_approach
        p_cond = prop.saturation_pressure(T_cond)

        # State 1: pump inlet (sat liquid at p_cond)
        T1 = T_cond; p1 = p_cond
        h1 = prop.enthalpy_sat_liquid(p1); s1 = prop.entropy_sat_liquid(p1)

        # State 3: boiler outlet
        p3 = self.p_boiler; T3 = self.T_boiler
        h3 = prop.enthalpy_pT(p3, T3); s3 = prop.entropy_pT(p3, T3)

        # State 2: pump outlet
        s2s = s1
        h2s = prop.enthalpy_ps(p3, s2s)
        h2 = h1 + (h2s - h1) / self.eta_pump
        try:
            T2 = prop.temperature_ph(p3, h2)
        except:
            T2 = T1

        # State 4: throttle outlet
        h4 = h3; p4 = p_cond
        x4 = prop.quality_ph(p4, h4)
        if x4 < -1.5:
            T4 = prop.temperature_ph(p4, h4)
            phase4 = 'subcooled liquid'
            s4 = prop.entropy_pT(p4, T4)
        elif x4 < 0:
            T4 = prop.temperature_ph(p4, h4)
            phase4 = 'superheated vapor'
            s4 = prop.entropy_pT(p4, T4)
        elif 0 <= x4 <= 1:
            T4 = prop.saturation_temperature(p4)
            phase4 = 'two-phase'
            s4 = prop.entropy_px(p4, x4)
        else:
            T4 = prop.temperature_ph(p4, h4)
            phase4 = 'unknown'
            s4 = prop.entropy_pT(p4, T4)

        q_hx = h4 - h1
        m_dot = Q_htc_kw / q_hx
        W_pump = m_dot * (h2 - h1)
        Q_boiler = m_dot * (h3 - h2)

        state_props = [
            {'point': states.STATE_STEAM_PUMP_IN, 'p': round(p1,2), 'T': round(T1,2), 'h': round(h1,2), 's': round(s1,3), 'phase': 'saturated liquid'},
            {'point': states.STATE_STEAM_PUMP_OUT, 'p': round(p3,2), 'T': round(T2,2), 'h': round(h2,2), 's': round(s2s,3), 'phase': 'compressed liquid'},
            {'point': states.STATE_STEAM_BOILER_OUT, 'p': round(p3,2), 'T': round(T3,2), 'h': round(h3,2), 's': round(s3,3), 'phase': 'superheated vapor'},
            {'point': states.STATE_STEAM_TURBINE_OUT, 'p': round(p4,2), 'T': round(T4,2), 'h': round(h4,2), 's': round(s4,3), 'phase': phase4}
        ]

        return {
            'steam_flow_rate': round(m_dot, 3),
            'pump_power': round(W_pump, 2),
            'boiler_heat_input': round(Q_boiler * 3.6, 2),
            'hx_duty': round(Q_htc_mj_per_h, 2),
            'state_properties': state_props,
            'steam_flow_rate_kg_per_h': round(m_dot * 3600, 2)
        }