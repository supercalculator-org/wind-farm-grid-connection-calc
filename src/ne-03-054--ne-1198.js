/* eslint-disable */
// Auto-exported from items_workspaces/NE-1198.json -> implementation.js_code
// Calculator NE-1198 | slug ne-03-054--ne-1198 | https://www.supercalculator.top/calc/ne-03-054--ne-1198
// Standard ref: AUTH-NE-IEC61400
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = inputs || {};
  const u = units || {};
  const steps = [];

  const toNum = (val, fallback) => {
    const n = typeof val === 'number' ? val : parseFloat(val);
    return Number.isFinite(n) ? n : fallback;
  };
  const pick = (map, unit) => {
    if (typeof unit === 'string' && Object.prototype.hasOwnProperty.call(map, unit)) {
      return map[unit];
    }
    return 1;
  };

  const F_WIND = { 'm/s': 1, 'km/h': 1 / 3.6, 'mph': 0.44704, 'kn': 0.514444 };
  const F_RHO = { 'kg/m3': 1, 'kg/m³': 1, 'g/cm3': 1000, 'lb/ft3': 16.018463 };
  const F_DIA = { 'm': 1, 'cm': 0.01, 'mm': 0.001, 'ft': 0.3048 };
  const F_PWR = { 'MW': 1, 'kW': 0.001, 'GW': 1000, 'W': 1e-6, 'hp': 0.0007457 };
  const F_TI = { '%': 1, 'pct': 1, 'ratio': 100, '': 1 };
  const TI_CLASS = { 'A+': 0.18, 'A': 0.16, 'B': 0.14, 'C': 0.12 };
  const B_SLOPE = 5.6;

  const vHub = toNum(inp.wind_speed_hub, 11) * pick(F_WIND, u.wind_speed_hub);
  const rho = toNum(inp.air_density, 1.225) * pick(F_RHO, u.air_density);
  const dia = toNum(inp.rotor_diameter, 240) * pick(F_DIA, u.rotor_diameter);
  const cpRaw = toNum(inp.cp_power_coefficient, 0.47);
  const rated = toNum(inp.rated_power, 15) * pick(F_PWR, u.rated_power);
  const tiMeasPct = toNum(inp.ti_measured, 12) * pick(F_TI, u.ti_measured);
  const clsRaw = (inp.turbulence_class === undefined || inp.turbulence_class === null) ? 'B' : inp.turbulence_class;
  const clsKey = String(clsRaw).trim();
  const iRef = Object.prototype.hasOwnProperty.call(TI_CLASS, clsKey) ? TI_CLASS[clsKey] : 0.14;

  const vSafe = vHub > 0 ? vHub : 0;
  const rhoSafe = rho > 0 ? rho : 0;
  const cpSafe = Math.min(Math.max(cpRaw, 0.05), 0.5925);
  const ratedSafe = rated > 0 ? rated : 0;

  steps.push({
    step_no: 1,
    key: 'normalization',
    formula: 'x_SI = x_input × k_unit',
    substituted: 'V_hub=' + vSafe.toFixed(4) + ' m/s, ρ=' + rhoSafe.toFixed(4) + ' kg/m³, D=' + dia.toFixed(3) + ' m, C_p=' + cpSafe.toFixed(4) + ', P_rated=' + ratedSafe.toFixed(4) + ' MW, TI_meas=' + tiMeasPct.toFixed(3) + '%',
    value: vSafe,
    unit: 'm/s'
  });

  const area = Math.PI * dia * dia / 4;
  steps.push({
    step_no: 2,
    key: 'swept_area_m2',
    formula: 'A = π · D² / 4',
    substituted: 'A = π × ' + dia.toFixed(3) + '² / 4',
    value: area,
    unit: 'm²'
  });

  const aeroMW = 0.5 * rhoSafe * area * cpSafe * Math.pow(vSafe, 3) / 1e6;
  steps.push({
    step_no: 3,
    key: 'aero_power_mw',
    formula: 'P_aero = ½ ρ A C_p v³',
    substituted: 'P_aero = 0.5 × ' + rhoSafe.toFixed(4) + ' × ' + area.toFixed(2) + ' × ' + cpSafe.toFixed(4) + ' × ' + vSafe.toFixed(3) + '³ / 1e6',
    value: aeroMW,
    unit: 'MW'
  });

  const outMW = Math.min(aeroMW, ratedSafe);
  steps.push({
    step_no: 4,
    key: 'output_power_mw',
    formula: 'P_out = min(P_aero, P_rated)',
    substituted: 'P_out = min(' + aeroMW.toFixed(4) + ', ' + ratedSafe.toFixed(4) + ')',
    value: outMW,
    unit: 'MW'
  });

  const cf = ratedSafe > 0 ? (outMW / ratedSafe) * 100 : 0;
  steps.push({
    step_no: 5,
    key: 'capacity_factor_pct',
    formula: 'CF = P_out / P_rated × 100%',
    substituted: 'CF = ' + outMW.toFixed(4) + ' / ' + ratedSafe.toFixed(4) + ' × 100',
    value: cf,
    unit: '%'
  });

  const sigma1 = iRef * (0.75 * vSafe + B_SLOPE);
  steps.push({
    step_no: 6,
    key: 'sigma1_ms',
    formula: 'σ₁ = I_ref × (0.75 V_hub + 5.6)',
    substituted: 'σ₁ = ' + iRef.toFixed(3) + ' × (0.75 × ' + vSafe.toFixed(3) + ' + 5.6)',
    value: sigma1,
    unit: 'm/s'
  });

  const tiDesignPct = vSafe > 0 ? (sigma1 / vSafe) * 100 : 0;
  steps.push({
    step_no: 7,
    key: 'ti_design_pct',
    formula: 'TI_design = σ₁ / V_hub × 100%',
    substituted: 'TI_design = ' + sigma1.toFixed(4) + ' / ' + vSafe.toFixed(3) + ' × 100',
    value: tiDesignPct,
    unit: '%'
  });

  const ratio = tiDesignPct > 0 ? tiMeasPct / tiDesignPct : 0;
  steps.push({
    step_no: 8,
    key: 'turbulence_ratio',
    formula: 'R = TI_measured / TI_design',
    substituted: 'R = ' + tiMeasPct.toFixed(3) + ' / ' + tiDesignPct.toFixed(3),
    value: ratio,
    unit: '—'
  });

  let status = 'safe';
  let idx = 0;
  if (vSafe <= 0 || ratedSafe <= 0 || !Number.isFinite(ratio)) {
    status = 'critical';
    idx = 2;
  } else if (ratio > 1.2) {
    status = 'critical';
    idx = 2;
  } else if (ratio > 1.0) {
    status = 'warning';
    idx = 1;
  }

  steps.push({
    step_no: 9,
    key: 'threshold_judgement',
    formula: 'R ≤ 1.0 → safe; 1.0 < R ≤ 1.2 → warning; R > 1.2 → critical',
    substituted: 'R = ' + (Number.isFinite(ratio) ? ratio.toFixed(4) : 'NaN'),
    value: idx,
    unit: 'level'
  });

  return {
    outputs: {
      turbulence_ratio: Number(ratio.toFixed(4)),
      sigma1_ms: Number(sigma1.toFixed(4)),
      ti_design_pct: Number(tiDesignPct.toFixed(3)),
      ti_measured_pct: Number(tiMeasPct.toFixed(3)),
      swept_area_m2: Number(area.toFixed(2)),
      aero_power_mw: Number(aeroMW.toFixed(4)),
      output_power_mw: Number(outMW.toFixed(4)),
      capacity_factor_pct: Number(cf.toFixed(3))
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };
