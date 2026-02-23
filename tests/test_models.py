"""
Unit tests for thermodynamic models.
"""

import pytest
from app.models import ad_model, htc_model, gas_cycle, steam_cycle, property_calc

# ----- AD Model Tests -----
def test_ad_model_basic():
    ad = ad_model.AnaerobicDigestion(80, 1000, 35, 20)
    result = ad.calculate()
    assert 'biogas_rate' in result
    assert result['biogas_rate'] > 0
    assert 0.4 <= result['methane_fraction'] <= 0.7

def test_ad_model_edge_cases():
    # Very low moisture
    ad = ad_model.AnaerobicDigestion(10, 1000, 35, 20)
    result = ad.calculate()
    assert result['biogas_rate'] > 0
    # Very high moisture
    ad = ad_model.AnaerobicDigestion(95, 1000, 35, 20)
    result = ad.calculate()
    assert result['biogas_rate'] > 0

# ----- HTC Model Tests -----
def test_htc_model_basic():
    htc = htc_model.HydrothermalCarbonization(70, 500, 220, 25, 60)
    result = htc.calculate()
    assert 'hydrochar_mass' in result
    assert result['hydrochar_mass'] > 0
    assert result['heat_demand'] > 0

def test_htc_yield_range():
    htc = htc_model.HydrothermalCarbonization(70, 500, 180, 20, 30)
    result = htc.calculate()
    assert 0.3 <= result['yield'] <= 0.8

# ----- Gas Cycle Tests -----
def test_gas_cycle_basic():
    gas = gas_cycle.GasCycle(
        T_amb=25+273.15,
        P_amb=1.0,
        pressure_ratio=10,
        compressor_eff=0.85,
        turbine_eff=0.90,
        air_mass_flow=10.0
    )
    # Use a realistic fuel mass flow (0.1 kg/s)
    fuel_mass = 0.1   # kg/s
    fuel_lhv = 40000   # kJ/kg
    result = gas.run(fuel_mass, fuel_lhv)

    # Check that all expected keys are present
    expected_keys = ['T2', 'T3', 'T4', 'P2', 'P3', 'W_c', 'W_t', 'W_net', 'efficiency']
    for key in expected_keys:
        assert key in result, f"Missing key: {key}"

    # Verify that temperatures are physically plausible (positive, not extreme)
    assert 0 < result['T2'] < 1000, f"T2 out of range: {result['T2']}"
    assert 0 < result['T3'] < 2000, f"T3 out of range: {result['T3']}"
    assert 0 < result['T4'] < 1500, f"T4 out of range: {result['T4']}"

    # Efficiency should be between 0% and 100%
    assert 0 <= result['efficiency'] <= 100, f"Efficiency out of range: {result['efficiency']}"
# ----- Steam Cycle Tests -----
def test_steam_cycle_basic():
    steam = steam_cycle.SteamCycle(
        p_boiler=40.0,
        T_boiler=400.0,
        eta_pump=0.85,
        T_approach=10
    )
    result = steam.calculate(Q_htc_mj_per_h=5000, T_htc=220)
    assert result['steam_flow_rate'] > 0
    assert result['pump_power'] > 0
    assert len(result['state_properties']) == 4

# ----- Property Calculator Tests -----
def test_property_calc_saturation():
    T_sat = property_calc.saturation_temperature(40.0)
    assert 240 < T_sat < 260  # approx 250°C at 40 bar
    p_sat = property_calc.saturation_pressure(250)
    assert 35 < p_sat < 45

def test_property_calc_enthalpy():
    h = property_calc.enthalpy_pT(40, 400)
    assert 3100 < h < 3300  # superheated steam