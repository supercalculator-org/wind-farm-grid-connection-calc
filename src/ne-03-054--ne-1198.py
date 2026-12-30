# Auto-exported from items_workspaces/NE-1198.json -> implementation.python_code
# Calculator NE-1198 | slug ne-03-054--ne-1198 | https://www.supercalculator.top/calc/ne-03-054--ne-1198
# Standard ref: AUTH-NE-IEC61400
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math


def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs or {}
    u = units or {}
    steps = []

    def to_num(val, fallback):
        try:
            n = float(val)
        except (TypeError, ValueError):
            return fallback
        return n if math.isfinite(n) else fallback

    def pick(mapping, unit):
        if isinstance(unit, str) and unit in mapping:
            return mapping[unit]
        return 1.0

    F_WIND = {'m/s': 1.0, 'km/h': 1 / 3.6, 'mph': 0.44704, 'kn': 0.514444}
    F_RHO = {'kg/m3': 1.0, 'kg/m³': 1.0, 'g/cm3': 1000.0, 'lb/ft3': 16.018463}
    F_DIA = {'m': 1.0, 'cm': 0.01, 'mm': 0.001, 'ft': 0.3048}
    F_PWR = {'MW': 1.0, 'kW': 0.001, 'GW': 1000.0, 'W': 1e-06, 'hp': 0.0007457}
    F_TI = {'%': 1.0, 'pct': 1.0, 'ratio': 100.0, '': 1.0}
    TI_CLASS = {'A+': 0.18, 'A': 0.16, 'B': 0.14, 'C': 0.12}
    B_SLOPE = 5.6

    v_hub = to_num(inp.get('wind_speed_hub', 11), 11.0) * pick(F_WIND, u.get('wind_speed_hub', 'm/s'))
    rho = to_num(inp.get('air_density', 1.225), 1.225) * pick(F_RHO, u.get('air_density', 'kg/m3'))
    dia = to_num(inp.get('rotor_diameter', 240), 240.0) * pick(F_DIA, u.get('rotor_diameter', 'm'))
    cp_raw = to_num(inp.get('cp_power_coefficient', 0.47), 0.47)
    rated = to_num(inp.get('rated_power', 15), 15.0) * pick(F_PWR, u.get('rated_power', 'MW'))
    ti_meas_pct = to_num(inp.get('ti_measured', 12), 12.0) * pick(F_TI, u.get('ti_measured', '%'))
    cls_raw = inp.get('turbulence_class', 'B')
    cls_key = str(cls_raw if cls_raw is not None else 'B').strip()
    i_ref = TI_CLASS.get(cls_key, 0.14)

    v_safe = v_hub if v_hub > 0 else 0.0
    rho_safe = rho if rho > 0 else 0.0
    cp_safe = min(max(cp_raw, 0.05), 0.5925)
    rated_safe = rated if rated > 0 else 0.0

    steps.append({
        'step_no': 1,
        'key': 'normalization',
        'formula': 'x_SI = x_input × k_unit',
        'substituted': 'V_hub=' + format(v_safe, '.4f') + ' m/s, ρ=' + format(rho_safe, '.4f') + ' kg/m³, D=' + format(dia, '.3f') + ' m, C_p=' + format(cp_safe, '.4f') + ', P_rated=' + format(rated_safe, '.4f') + ' MW, TI_meas=' + format(ti_meas_pct, '.3f') + '%',
        'value': v_safe,
        'unit': 'm/s'
    })

    area = math.pi * dia * dia / 4.0
    steps.append({
        'step_no': 2,
        'key': 'swept_area_m2',
        'formula': 'A = π · D² / 4',
        'substituted': 'A = π × ' + format(dia, '.3f') + '² / 4',
        'value': area,
        'unit': 'm²'
    })

    aero_mw = 0.5 * rho_safe * area * cp_safe * math.pow(v_safe, 3) / 1e6
    steps.append({
        'step_no': 3,
        'key': 'aero_power_mw',
        'formula': 'P_aero = ½ ρ A C_p v³',
        'substituted': 'P_aero = 0.5 × ' + format(rho_safe, '.4f') + ' × ' + format(area, '.2f') + ' × ' + format(cp_safe, '.4f') + ' × ' + format(v_safe, '.3f') + '³ / 1e6',
        'value': aero_mw,
        'unit': 'MW'
    })

    out_mw = min(aero_mw, rated_safe)
    steps.append({
        'step_no': 4,
        'key': 'output_power_mw',
        'formula': 'P_out = min(P_aero, P_rated)',
        'substituted': 'P_out = min(' + format(aero_mw, '.4f') + ', ' + format(rated_safe, '.4f') + ')',
        'value': out_mw,
        'unit': 'MW'
    })

    cf = (out_mw / rated_safe) * 100.0 if rated_safe > 0 else 0.0
    steps.append({
        'step_no': 5,
        'key': 'capacity_factor_pct',
        'formula': 'CF = P_out / P_rated × 100%',
        'substituted': 'CF = ' + format(out_mw, '.4f') + ' / ' + format(rated_safe, '.4f') + ' × 100',
        'value': cf,
        'unit': '%'
    })

    sigma1 = i_ref * (0.75 * v_safe + B_SLOPE)
    steps.append({
        'step_no': 6,
        'key': 'sigma1_ms',
        'formula': 'σ₁ = I_ref × (0.75 V_hub + 5.6)',
        'substituted': 'σ₁ = ' + format(i_ref, '.3f') + ' × (0.75 × ' + format(v_safe, '.3f') + ' + 5.6)',
        'value': sigma1,
        'unit': 'm/s'
    })

    ti_design_pct = (sigma1 / v_safe) * 100.0 if v_safe > 0 else 0.0
    steps.append({
        'step_no': 7,
        'key': 'ti_design_pct',
        'formula': 'TI_design = σ₁ / V_hub × 100%',
        'substituted': 'TI_design = ' + format(sigma1, '.4f') + ' / ' + format(v_safe, '.3f') + ' × 100',
        'value': ti_design_pct,
        'unit': '%'
    })

    ratio = (ti_meas_pct / ti_design_pct) if ti_design_pct > 0 else 0.0
    steps.append({
        'step_no': 8,
        'key': 'turbulence_ratio',
        'formula': 'R = TI_measured / TI_design',
        'substituted': 'R = ' + format(ti_meas_pct, '.3f') + ' / ' + format(ti_design_pct, '.3f'),
        'value': ratio,
        'unit': '—'
    })

    status = 'safe'
    idx = 0
    if v_safe <= 0 or rated_safe <= 0 or not math.isfinite(ratio):
        status = 'critical'
        idx = 2
    elif ratio > 1.2:
        status = 'critical'
        idx = 2
    elif ratio > 1.0:
        status = 'warning'
        idx = 1

    steps.append({
        'step_no': 9,
        'key': 'threshold_judgement',
        'formula': 'R ≤ 1.0 → safe; 1.0 < R ≤ 1.2 → warning; R > 1.2 → critical',
        'substituted': 'R = ' + (format(ratio, '.4f') if math.isfinite(ratio) else 'NaN'),
        'value': idx,
        'unit': 'level'
    })

    return {
        'outputs': {
            'turbulence_ratio': round(ratio, 4),
            'sigma1_ms': round(sigma1, 4),
            'ti_design_pct': round(ti_design_pct, 3),
            'ti_measured_pct': round(ti_meas_pct, 3),
            'swept_area_m2': round(area, 2),
            'aero_power_mw': round(aero_mw, 4),
            'output_power_mw': round(out_mw, 4),
            'capacity_factor_pct': round(cf, 3)
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': idx
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'wind_speed_hub': 11, 'air_density': 1.225, 'rotor_diameter': 240, 'cp_power_coefficient': 0.47, 'rated_power': 15, 'turbulence_class': 'B', 'ti_measured': 11}, {'wind_speed_hub': 'm/s', 'air_density': 'kg/m3', 'rotor_diameter': 'm', 'rated_power': 'MW', 'ti_measured': '%'}), ensure_ascii=False, indent=2))
