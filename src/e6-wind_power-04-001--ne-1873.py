# Auto-exported from items_workspaces/NE-1873.json -> implementation.python_code
# Calculator NE-1873 | slug e6-wind_power-04-001--ne-1873 | https://www.supercalculator.top/calc/e6-wind_power-04-001--ne-1873
# Standard ref: EXT6-GBT19963
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs or {}
    u = units or {}

    def num(v, d):
        try:
            if v is None or v == '':
                return d
            n = float(v)
            if math.isnan(n) or math.isinf(n):
                return d
            return n
        except (TypeError, ValueError):
            return d

    def unit_of(k, d):
        val = u.get(k, d)
        return val if val not in (None, '') else d

    ws_unit = unit_of('wind_speed', 'm/s')
    ws_factor = 1 / 3.6 if ws_unit == 'km/h' else (0.44704 if ws_unit == 'mph' else 1)
    wind_speed = num(inp.get('wind_speed'), 10) * ws_factor

    rho_unit = unit_of('air_density', 'kg/m3')
    rho_factor = 1000 if rho_unit == 'g/cm3' else (16.0185 if rho_unit == 'lb/ft3' else 1)
    air_density = num(inp.get('air_density'), 1.225) * rho_factor

    d_unit = unit_of('rotor_diameter', 'm')
    d_factor = 0.3048 if d_unit == 'ft' else 1
    rotor_diameter = num(inp.get('rotor_diameter'), 120) * d_factor

    cp = num(inp.get('cp'), 0.45)

    p_unit = unit_of('rated_power', 'MW')
    p_factor = 0.001 if p_unit == 'kW' else (1e-6 if p_unit == 'W' else 1)
    rated_power = num(inp.get('rated_power'), 5) * p_factor

    v_unit = unit_of('voltage_dip_pu', 'p.u.')
    v_factor = 0.01 if v_unit == '%' else 1
    voltage_dip = num(inp.get('voltage_dip_pu'), 0.2) * v_factor

    t_unit = unit_of('lvrt_duration_ms', 'ms')
    t_factor = 1000 if t_unit == 's' else 1
    lvrt_duration = num(inp.get('lvrt_duration_ms'), 625) * t_factor

    scr = num(inp.get('scr'), 5)

    thd_unit = unit_of('thd_percent', '%')
    thd_factor = 100 if thd_unit == 'p.u.' else 1
    thd_percent = num(inp.get('thd_percent'), 2) * thd_factor

    f_unit = unit_of('freq_dev_hz', 'Hz')
    f_factor = 0.001 if f_unit == 'mHz' else 1
    freq_dev = num(inp.get('freq_dev_hz'), 0.05) * f_factor

    safe_rho = air_density if air_density > 0 else 1.225
    safe_d = rotor_diameter if rotor_diameter > 0 else 120
    safe_cp = min(max(cp, 0), 0.593)
    safe_v = max(wind_speed, 0)
    safe_rated = rated_power if rated_power > 0 else 5

    area = math.pi * math.pow(safe_d / 2, 2)
    p_w = 0.5 * safe_rho * area * safe_cp * math.pow(safe_v, 3)
    p_kw = p_w / 1000
    cf = (p_kw / (safe_rated * 1000)) * 100
    lvrt_margin = 625 - lvrt_duration
    dip_percent = voltage_dip * 100
    thd_ratio = thd_percent / 100
    grid_strength = scr

    score = 100
    if lvrt_margin < 0:
        score -= 40
    elif lvrt_margin < 50:
        score -= 15
    if voltage_dip < 0.2:
        score -= 30
    elif voltage_dip < 0.3:
        score -= 10
    if thd_percent > 5:
        score -= 25
    elif thd_percent > 3:
        score -= 10
    if scr < 2:
        score -= 25
    elif scr < 3:
        score -= 10
    if abs(freq_dev) > 0.5:
        score -= 20
    elif abs(freq_dev) > 0.2:
        score -= 8
    score = max(0, min(100, score))

    status = 'safe'
    triggered = 0
    if lvrt_margin < 0 or voltage_dip < 0.2 or thd_percent > 5 or scr < 2 or abs(freq_dev) > 0.5:
        status = 'critical'
        triggered = 2
    elif lvrt_margin < 50 or thd_percent > 3 or scr < 3 or abs(freq_dev) > 0.2:
        status = 'warning'
        triggered = 1

    steps = [
        {'step_no': 1, 'key': 'wind_speed', 'formula': 'v_SI = v × k_unit', 'substituted': 'v = ' + format(wind_speed, '.3f') + ' m/s', 'value': wind_speed, 'unit': 'm/s'},
        {'step_no': 2, 'key': 'air_density', 'formula': 'rho_SI = rho × k_unit', 'substituted': 'rho = ' + format(air_density, '.4f') + ' kg/m3', 'value': air_density, 'unit': 'kg/m3'},
        {'step_no': 3, 'key': 'rotor_diameter', 'formula': 'D_SI = D × k_unit', 'substituted': 'D = ' + format(rotor_diameter, '.2f') + ' m', 'value': rotor_diameter, 'unit': 'm'},
        {'step_no': 4, 'key': 'swept_area', 'formula': 'A = pi × (D/2)^2', 'substituted': 'A = pi × (' + format(safe_d / 2, '.2f') + ')^2 = ' + format(area, '.2f') + ' m2', 'value': area, 'unit': 'm2'},
        {'step_no': 5, 'key': 'p_theoretical_kw', 'formula': 'P = 0.5 × rho × A × Cp × v^3', 'substituted': 'P = 0.5 × ' + format(safe_rho, '.4f') + ' × ' + format(area, '.2f') + ' × ' + format(safe_cp, '.3f') + ' × ' + format(math.pow(safe_v, 3), '.1f') + ' = ' + format(p_kw, '.2f') + ' kW', 'value': p_kw, 'unit': 'kW'},
        {'step_no': 6, 'key': 'capacity_factor_percent', 'formula': 'CF = P / P_rated × 100%', 'substituted': 'CF = ' + format(p_kw, '.2f') + ' / ' + format(safe_rated * 1000, '.0f') + ' × 100% = ' + format(cf, '.2f') + '%', 'value': cf, 'unit': '%'},
        {'step_no': 7, 'key': 'lvrt_margin_ms', 'formula': 'dt = 625 - t_LVRT', 'substituted': 'dt = 625 - ' + format(lvrt_duration, '.1f') + ' = ' + format(lvrt_margin, '.1f') + ' ms', 'value': lvrt_margin, 'unit': 'ms'},
        {'step_no': 8, 'key': 'overall_score', 'formula': 'S = 100 - sum(penalty)', 'substituted': 'S = ' + format(score, '.1f') + ' 分', 'value': score, 'unit': '分'}
    ]

    return {
        'outputs': {
            'p_theoretical_kw': p_kw,
            'capacity_factor_percent': cf,
            'lvrt_margin_ms': lvrt_margin,
            'voltage_dip_percent': dip_percent,
            'thd_ratio': thd_ratio,
            'grid_strength_index': grid_strength,
            'overall_score': score,
            'status_code': triggered
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': triggered
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'wind_speed': 10, 'air_density': 1.225, 'rotor_diameter': 120, 'cp': 0.45, 'rated_power': 5, 'voltage_dip_pu': 0.2, 'lvrt_duration_ms': 500, 'scr': 5, 'thd_percent': 2, 'freq_dev_hz': 0.05}, {'wind_speed': 'm/s', 'air_density': 'kg/m3', 'rotor_diameter': 'm', 'cp': 'empty', 'rated_power': 'MW', 'voltage_dip_pu': 'p.u.', 'lvrt_duration_ms': 'ms', 'scr': 'empty', 'thd_percent': '%', 'freq_dev_hz': 'Hz'}), ensure_ascii=False, indent=2))
