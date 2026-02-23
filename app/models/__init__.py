"""
Orchestrator for AD-HTC Full Cycle Simulation
"""

import numpy as np
from . import ad_model
from . import htc_model
from . import gas_cycle
from . import steam_cycle
from . import state_definitions as states
from .gas_cycle import air_h, air_s

def run_full_cycle(input_data):
    hom = input_data.get('homogenizer', {})
    ad_input = input_data.get('ad', {})
    htc_input = input_data.get('htc', {})
    comp_input = input_data.get('compressor', {})
    turb_input = input_data.get('turbine', {})

    # ----- Anaerobic Digestion -----
    ad = ad_model.AnaerobicDigestion(
        moisture_content=hom.get('moisture', 80),
        flow_rate=hom.get('flow', 1000),
        temperature=ad_input.get('temperature', 35),
        retention_time=ad_input.get('retention_time', 20)
    )
    ad_result = ad.calculate()

    # ----- Hydrothermal Carbonization -----
    htc = htc_model.HydrothermalCarbonization(
        moisture_content=hom.get('moisture', 80),
        flow_rate=hom.get('flow', 1000) * 0.5,
        temperature=htc_input.get('temperature', 220),
        pressure=htc_input.get('pressure', 25),
        residence_time=60,
        T_amb=25
    )
    htc_result = htc.calculate()

    # ----- Combine Fuels for Gas Cycle -----
    biogas_mass_flow = gas_cycle.biogas_mass_flow(
        ad_result['biogas_rate'],
        ad_result['methane_fraction']
    )
    volatiles_mass_flow = htc_result['volatiles_mass'] / 3600.0
    total_fuel_mass = biogas_mass_flow + volatiles_mass_flow

    total_energy_mj_per_h = ad_result['energy_content'] + htc_result['volatiles_energy']
    total_energy_kw = total_energy_mj_per_h * 1000 / 3600
    weighted_lhv = total_energy_kw / total_fuel_mass if total_fuel_mass > 0 else 0

    # ----- Gas Cycle -----
    air_mass_flow = 10.0
    gas = gas_cycle.GasCycle(
        T_amb=25 + 273.15,
        P_amb=1.0,
        pressure_ratio=comp_input.get('pressure_ratio', 10),
        compressor_eff=comp_input.get('efficiency', 85) / 100.0,
        turbine_eff=turb_input.get('efficiency', 90) / 100.0,
        air_mass_flow=air_mass_flow,
        combustor_pdrop=0.03
    )
    gas_result = gas.run(total_fuel_mass, weighted_lhv)

    # ----- Steam Cycle -----
    steam = steam_cycle.SteamCycle(
        p_boiler=40.0,
        T_boiler=400.0,
        eta_pump=0.85,
        T_approach=10
    )
    steam_result = steam.calculate(
        Q_htc_mj_per_h=htc_result['heat_demand'],
        T_htc=htc_input.get('temperature', 220)
    )

    # ----- Build state properties with gas cycle h and s -----
    gas_states = [
        {
            'point': states.STATE_GAS_COMP_IN,
            'T': round(gas.T1 - 273.15, 2),
            'p': round(gas.P1, 2),
            'h': round(air_h(gas.T1), 2),
            's': round(air_s(gas.T1, gas.P1), 3)
        },
        {
            'point': states.STATE_GAS_COMP_OUT,
            'T': round(gas.T2 - 273.15, 2),
            'p': round(gas.P2, 2),
            'h': round(air_h(gas.T2), 2),
            's': round(air_s(gas.T2, gas.P2), 3)
        },
        {
            'point': states.STATE_GAS_COMB_OUT,
            'T': round(gas.T3 - 273.15, 2),
            'p': round(gas.P3, 2),
            'h': round(air_h(gas.T3), 2),
            's': round(air_s(gas.T3, gas.P3), 3)
        },
        {
            'point': states.STATE_GAS_TURB_OUT,
            'T': round(gas.T4 - 273.15, 2),
            'p': round(gas.P4, 2),
            'h': round(air_h(gas.T4), 2),
            's': round(air_s(gas.T4, gas.P4), 3)
        }
    ]

    all_states = steam_result['state_properties'] + gas_states

    return {
        'ad': ad_result,
        'htc': htc_result,
        'gas': gas_result,
        'steam': steam_result,
        'state_properties': all_states
    }