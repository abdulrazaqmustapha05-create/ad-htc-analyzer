import numpy as np

class AnaerobicDigestion:
    def __init__(self, moisture_content, flow_rate, temperature, retention_time,
                 vs_ts_ratio=0.9, methane_yield_ref=0.35, T_ref=35,
                 Ea=50000, k_ref=0.2):
        self.mc = moisture_content / 100.0
        self.flow_rate = flow_rate
        self.temperature = temperature
        self.retention_time = retention_time
        self.vs_ts_ratio = vs_ts_ratio
        self.methane_yield_ref = methane_yield_ref
        self.T_ref = T_ref + 273.15
        self.Ea = Ea
        self.k_ref = k_ref

    def calculate(self):
        ts_in = self.flow_rate * (1 - self.mc)
        vs_in = ts_in * self.vs_ts_ratio
        fs_in = ts_in - vs_in

        T_k = self.temperature + 273.15
        R = 8.314
        temp_factor = np.exp((self.Ea / R) * (1/self.T_ref - 1/T_k))

        k = self.k_ref * temp_factor
        vs_destruction = 1 - np.exp(-k * self.retention_time)

        methane_yield_actual = self.methane_yield_ref * vs_destruction
        methane_rate = vs_in * methane_yield_actual

        methane_fraction = 0.55
        co2_fraction = 1 - methane_fraction
        biogas_rate = methane_rate / methane_fraction

        methane_lhv = 36.0
        energy_content = methane_rate * methane_lhv

        vs_destroyed_mass = vs_in * vs_destruction
        digestate_mass = self.flow_rate - vs_destroyed_mass

        return {
            'biogas_rate': round(biogas_rate, 2),
            'methane_fraction': round(methane_fraction, 3),
            'co2_fraction': round(co2_fraction, 3),
            'methane_rate': round(methane_rate, 2),
            'energy_content': round(energy_content, 2),
            'digestate_mass': round(digestate_mass, 2),
            'vs_destruction': round(vs_destruction, 3)
        }