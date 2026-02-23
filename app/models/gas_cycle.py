import numpy as np

R_AIR = 0.287

def air_cp(T):
    T_k = T
    cp_R = (3.653 - 1.337e-3 * T_k + 3.294e-6 * T_k**2
            - 1.913e-9 * T_k**3 + 0.2763e-12 * T_k**4)
    cp = cp_R * R_AIR
    return cp

def air_gamma(T):
    cp = air_cp(T)
    return cp / (cp - R_AIR)

def compressor_inlet_isen(T1, P1, P2, gamma):
    return T1 * (P2 / P1) ** ((gamma - 1) / gamma)

def turbine_inlet_isen(T3, P3, P4, gamma):
    return T3 * (P4 / P3) ** ((gamma - 1) / gamma)

def air_h(T):
    T0 = 298.15
    return air_cp(T) * (T - T0)

def air_s(T, P):
    T0 = 298.15
    P0 = 1.01325
    cp = air_cp(T)
    return cp * np.log(T / T0) - R_AIR * np.log(P / P0)

class GasCycle:
    def __init__(self, T_amb, P_amb, pressure_ratio, compressor_eff, turbine_eff,
                 air_mass_flow, combustor_pdrop=0.03):
        self.T1 = T_amb
        self.P1 = P_amb
        self.P2 = P_amb * pressure_ratio
        self.pr = pressure_ratio
        self.eta_c = compressor_eff
        self.eta_t = turbine_eff
        self.m_dot_air = air_mass_flow
        self.dp_comb = combustor_pdrop

        self.T2 = None; self.T2s = None; self.T3 = None; self.T4 = None; self.T4s = None
        self.P3 = self.P2 * (1 - self.dp_comb)
        self.P4 = self.P1
        self.W_c = None; self.W_t = None; self.W_net = None; self.eta_cycle = None
        self.h5 = self.s5 = self.h6 = self.s6 = self.h7 = self.s7 = self.h8 = self.s8 = None

    def run(self, fuel_mass_flow, fuel_LHV):
        # Compressor
        gamma1 = air_gamma(self.T1)
        self.T2s = compressor_inlet_isen(self.T1, self.P1, self.P2, gamma1)
        self.T2 = self.T1 + (self.T2s - self.T1) / self.eta_c
        cp_avg_c = (air_cp(self.T1) + air_cp(self.T2)) / 2
        self.W_c = self.m_dot_air * cp_avg_c * (self.T2 - self.T1)

        # State 5
        self.h5 = air_h(self.T1)
        self.s5 = air_s(self.T1, self.P1)

        # State 6
        self.h6 = air_h(self.T2)
        self.s6 = air_s(self.T2, self.P2)

        # Combustor
        self.P3 = self.P2 * (1 - self.dp_comb)
        T3_guess = 1200.0
        max_iter = 50; tol = 1.0
        for _ in range(max_iter):
            cp_avg = (air_cp(self.T2) + air_cp(T3_guess)) / 2
            delta_h = cp_avg * (T3_guess - self.T2)
            delta_h_req = fuel_mass_flow * fuel_LHV / self.m_dot_air
            err = delta_h - delta_h_req
            if abs(err) < tol:
                break
            ddelta_dT = cp_avg
            T3_guess -= err / ddelta_dT
        self.T3 = T3_guess

        # State 7
        self.h7 = air_h(self.T3)
        self.s7 = air_s(self.T3, self.P3)

        # Turbine
        gamma3 = air_gamma(self.T3)
        self.T4s = turbine_inlet_isen(self.T3, self.P3, self.P4, gamma3)
        self.T4 = self.T3 - self.eta_t * (self.T3 - self.T4s)
        cp_avg_t = (air_cp(self.T3) + air_cp(self.T4)) / 2
        self.W_t = self.m_dot_air * cp_avg_t * (self.T3 - self.T4)

        # State 8
        self.h8 = air_h(self.T4)
        self.s8 = air_s(self.T4, self.P4)

        # Net work and efficiency
        self.W_net = self.W_t - self.W_c
        fuel_power = fuel_mass_flow * fuel_LHV
        self.eta_cycle = self.W_net / fuel_power if fuel_power > 0 else 0.0

        return {
            'T2': round(self.T2 - 273.15, 2),
            'T3': round(self.T3 - 273.15, 2),
            'T4': round(self.T4 - 273.15, 2),
            'P2': round(self.P2, 2),
            'P3': round(self.P3, 2),
            'W_c': round(self.W_c, 2),
            'W_t': round(self.W_t, 2),
            'W_net': round(self.W_net, 2),
            'efficiency': round(self.eta_cycle * 100, 2),
            'h5': round(self.h5, 2), 's5': round(self.s5, 3),
            'h6': round(self.h6, 2), 's6': round(self.s6, 3),
            'h7': round(self.h7, 2), 's7': round(self.s7, 3),
            'h8': round(self.h8, 2), 's8': round(self.s8, 3)
        }

def biogas_mass_flow(biogas_rate_m3h, methane_fraction):
    M_CH4 = 16.04; M_CO2 = 44.01
    T_std = 15 + 273.15; P_std = 101325; R_univ = 8314
    rho_CH4 = P_std * M_CH4 / (R_univ * T_std)
    rho_CO2 = P_std * M_CO2 / (R_univ * T_std)
    rho_biogas = methane_fraction * rho_CH4 + (1 - methane_fraction) * rho_CO2
    return biogas_rate_m3h * rho_biogas / 3600

def biogas_LHV(methane_fraction):
    LHV_CH4_vol = 36000
    LHV_biogas_vol = methane_fraction * LHV_CH4_vol
    T_std = 15 + 273.15; P_std = 101325; R_univ = 8314
    M_CH4 = 16.04; M_CO2 = 44.01
    rho_CH4 = P_std * M_CH4 / (R_univ * T_std)
    rho_CO2 = P_std * M_CO2 / (R_univ * T_std)
    rho_biogas = methane_fraction * rho_CH4 + (1 - methane_fraction) * rho_CO2
    return LHV_biogas_vol / rho_biogas