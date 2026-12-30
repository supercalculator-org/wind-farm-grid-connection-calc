/* eslint-disable */
// Auto-exported from items_workspaces/NE-1873.json -> implementation.js_code
// Calculator NE-1873 | slug e6-wind_power-04-001--ne-1873 | https://www.supercalculator.top/calc/e6-wind_power-04-001--ne-1873
// Standard ref: EXT6-GBT19963
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = inputs || {};
  const u = units || {};
  const num = (v, d) => {
    const n = Number(v);
    return (v === undefined || v === null || v === '' || isNaN(n)) ? d : n;
  };
  const unitOf = (k, d) => (u[k] !== undefined && u[k] !== null && u[k] !== '') ? u[k] : d;

  const wsUnit = unitOf('wind_speed', 'm/s');
  const wsFactor = wsUnit === 'km/h' ? 1 / 3.6 : (wsUnit === 'mph' ? 0.44704 : 1);
  const windSpeed = num(inp.wind_speed, 10) * wsFactor;

  const rhoUnit = unitOf('air_density', 'kg/m3');
  const rhoFactor = rhoUnit === 'g/cm3' ? 1000 : (rhoUnit === 'lb/ft3' ? 16.0185 : 1);
  const airDensity = num(inp.air_density, 1.225) * rhoFactor;

  const dUnit = unitOf('rotor_diameter', 'm');
  const dFactor = dUnit === 'ft' ? 0.3048 : 1;
  const rotorDiameter = num(inp.rotor_diameter, 120) * dFactor;

  const cp = num(inp.cp, 0.45);

  const pUnit = unitOf('rated_power', 'MW');
  const pFactor = pUnit === 'kW' ? 0.001 : (pUnit === 'W' ? 1e-6 : 1);
  const ratedPower = num(inp.rated_power, 5) * pFactor;

  const vUnit = unitOf('voltage_dip_pu', 'p.u.');
  const vFactor = vUnit === '%' ? 0.01 : 1;
  const voltageDip = num(inp.voltage_dip_pu, 0.2) * vFactor;

  const tUnit = unitOf('lvrt_duration_ms', 'ms');
  const tFactor = tUnit === 's' ? 1000 : 1;
  const lvrtDuration = num(inp.lvrt_duration_ms, 625) * tFactor;

  const scr = num(inp.scr, 5);

  const thdUnit = unitOf('thd_percent', '%');
  const thdFactor = thdUnit === 'p.u.' ? 100 : 1;
  const thdPercent = num(inp.thd_percent, 2) * thdFactor;

  const fUnit = unitOf('freq_dev_hz', 'Hz');
  const fFactor = fUnit === 'mHz' ? 0.001 : 1;
  const freqDev = num(inp.freq_dev_hz, 0.05) * fFactor;

  const safeRho = airDensity > 0 ? airDensity : 1.225;
  const safeD = rotorDiameter > 0 ? rotorDiameter : 120;
  const safeCp = Math.min(Math.max(cp, 0), 0.593);
  const safeV = Math.max(windSpeed, 0);
  const safeRated = ratedPower > 0 ? ratedPower : 5;

  const area = Math.PI * Math.pow(safeD / 2, 2);
  const pW = 0.5 * safeRho * area * safeCp * Math.pow(safeV, 3);
  const pKW = pW / 1000;
  const cf = (pKW / (safeRated * 1000)) * 100;
  const lvrtMargin = 625 - lvrtDuration;
  const dipPercent = voltageDip * 100;
  const thdRatio = thdPercent / 100;
  const gridStrength = scr;

  let score = 100;
  if (lvrtMargin < 0) score -= 40;
  else if (lvrtMargin < 50) score -= 15;
  if (voltageDip < 0.2) score -= 30;
  else if (voltageDip < 0.3) score -= 10;
  if (thdPercent > 5) score -= 25;
  else if (thdPercent > 3) score -= 10;
  if (scr < 2) score -= 25;
  else if (scr < 3) score -= 10;
  if (Math.abs(freqDev) > 0.5) score -= 20;
  else if (Math.abs(freqDev) > 0.2) score -= 8;
  score = Math.max(0, Math.min(100, score));

  let status = 'safe';
  let triggered = 0;
  if (lvrtMargin < 0 || voltageDip < 0.2 || thdPercent > 5 || scr < 2 || Math.abs(freqDev) > 0.5) {
    status = 'critical';
    triggered = 2;
  } else if (lvrtMargin < 50 || thdPercent > 3 || scr < 3 || Math.abs(freqDev) > 0.2) {
    status = 'warning';
    triggered = 1;
  }

  const steps = [
    { step_no: 1, key: 'wind_speed', formula: 'v_SI = v × k_unit', substituted: 'v = ' + windSpeed.toFixed(3) + ' m/s', value: windSpeed, unit: 'm/s' },
    { step_no: 2, key: 'air_density', formula: 'rho_SI = rho × k_unit', substituted: 'rho = ' + airDensity.toFixed(4) + ' kg/m3', value: airDensity, unit: 'kg/m3' },
    { step_no: 3, key: 'rotor_diameter', formula: 'D_SI = D × k_unit', substituted: 'D = ' + rotorDiameter.toFixed(2) + ' m', value: rotorDiameter, unit: 'm' },
    { step_no: 4, key: 'swept_area', formula: 'A = pi × (D/2)^2', substituted: 'A = pi × (' + (safeD / 2).toFixed(2) + ')^2 = ' + area.toFixed(2) + ' m2', value: area, unit: 'm2' },
    { step_no: 5, key: 'p_theoretical_kw', formula: 'P = 0.5 × rho × A × Cp × v^3', substituted: 'P = 0.5 × ' + safeRho.toFixed(4) + ' × ' + area.toFixed(2) + ' × ' + safeCp.toFixed(3) + ' × ' + Math.pow(safeV, 3).toFixed(1) + ' = ' + pKW.toFixed(2) + ' kW', value: pKW, unit: 'kW' },
    { step_no: 6, key: 'capacity_factor_percent', formula: 'CF = P / P_rated × 100%', substituted: 'CF = ' + pKW.toFixed(2) + ' / ' + (safeRated * 1000).toFixed(0) + ' × 100% = ' + cf.toFixed(2) + '%', value: cf, unit: '%' },
    { step_no: 7, key: 'lvrt_margin_ms', formula: 'dt = 625 - t_LVRT', substituted: 'dt = 625 - ' + lvrtDuration.toFixed(1) + ' = ' + lvrtMargin.toFixed(1) + ' ms', value: lvrtMargin, unit: 'ms' },
    { step_no: 8, key: 'overall_score', formula: 'S = 100 - sum(penalty)', substituted: 'S = ' + score.toFixed(1) + ' 分', value: score, unit: '分' }
  ];

  return {
    outputs: {
      p_theoretical_kw: pKW,
      capacity_factor_percent: cf,
      lvrt_margin_ms: lvrtMargin,
      voltage_dip_percent: dipPercent,
      thd_ratio: thdRatio,
      grid_strength_index: gridStrength,
      overall_score: score,
      status_code: triggered
    },
    steps: steps,
    status: status,
    triggered_threshold_index: triggered
  };
}

module.exports = { calculate };
