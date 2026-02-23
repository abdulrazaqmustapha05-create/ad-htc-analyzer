class HydrothermalCarbonization:
    CP_DRY_BIOMASS = 1.5
    CP_WATER = 4.18
    REACTION_HEAT = 500
    BASE_HYDROCHAR_YIELD = 0.6
    YIELD_TEMP_COEFF = -0.001
    HYDROCHAR_HHV = 25000
    VOLATILES_LHV = 20000

    def __init__(self, moisture_content, flow_rate, temperature, pressure,
                 residence_time, T_amb=25):
        self.mc = moisture_content / 100.0
        self.flow_rate = flow_rate
        self.T = temperature
        self.P = pressure
        self.t_res = residence_time
        self.T_amb = T_amb

    def calculate(self):
        m_wet = self.flow_rate
        m_dry = m_wet * (1 - self.mc)
        m_water_in = m_wet * self.mc

        delta_T = self.T - 200
        yield_factor_temp = 1.0 + self.YIELD_TEMP_COEFF * delta_T
        time_factor = 1.0 - 0.2 * min(max((self.t_res - 30) / 90, 0), 1)
        hydrochar_yield = self.BASE_HYDROCHAR_YIELD * yield_factor_temp * time_factor
        hydrochar_yield = max(0.3, min(0.8, hydrochar_yield))

        m_hydrochar = m_dry * hydrochar_yield
        m_volatiles = m_dry - m_hydrochar
        m_water_out = m_water_in

        E_hydrochar = m_hydrochar * self.HYDROCHAR_HHV / 1000
        E_volatiles = m_volatiles * self.VOLATILES_LHV / 1000

        cp_mix = (1 - self.mc) * self.CP_DRY_BIOMASS + self.mc * self.CP_WATER
        Q_sensible = m_wet * cp_mix * (self.T - self.T_amb)
        Q_reaction = m_dry * self.REACTION_HEAT
        Q_total = (Q_sensible + Q_reaction) * 1.1 / 1000

        return {
            'hydrochar_mass': round(m_hydrochar, 2),
            'hydrochar_energy': round(E_hydrochar, 2),
            'volatiles_mass': round(m_volatiles, 2),
            'volatiles_energy': round(E_volatiles, 2),
            'heat_demand': round(Q_total, 2),
            'water_out': round(m_water_out, 2),
            'yield': round(hydrochar_yield, 3)
        }