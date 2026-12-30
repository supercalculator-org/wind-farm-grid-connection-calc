---
name: 1-69-kw-to-429-416-one-5-mw-turbine-four-wind-cases-a-254-000-spread
description: 'Data comparison report: 1.69 kW to 429,416 kW: One 5 MW Turbine, Four Wind Cases, a 254,000× Spread. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '1.69 kW to 429,416 kW: One 5 MW Turbine, Four Wind Cases, a 254,000× Spread'
  - 'wind farm grid connection'
  - 'power quality'
  - 'LVRT'
  - '110 kV booster station'
  - 'wind power curve'
  - 'e6-wind_power-04-001--ne-1873'
  - 'ne-03-054--ne-1198'
---

# 1.69 kW to 429,416 kW: One 5 MW Turbine, Four Wind Cases, a 254,000× Spread

[![Domain](https://img.shields.io/badge/domain-New-Energy-%26-Storage-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-NE-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

Extreme-condition stress test of the wind farm grid-connection and power-quality calculator at a 110 kV booster station with a 625 ms LVRT envelope

Domain: **New Energy & Storage / 新能源与储能** (`NE`), sub-category `NE-03` (Wind Power Curve). Article `TRD-03590`, key `wind-farm-grid-power-quality-extreme-stress-test`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `NE-1873` — Wind Farm Grid Connection & Power Quality — 110 kV Booster Station, LVRT 625 ms

- Slug: `e6-wind_power-04-001--ne-1873` · Site: https://www.supercalculator.top/calc/e6-wind_power-04-001--ne-1873 · Standard: `EXT6-GBT19963`
- Source: `src/e6-wind_power-04-001--ne-1873.js` / `src/e6-wind_power-04-001--ne-1873.py`
- Inputs:
  - `wind_speed` (number, default `10`, unit `m/s`, allowed: m/s / km/h / mph)
  - `air_density` (number, default `1.225`, unit `kg/m3`, allowed: kg/m3 / g/cm3 / lb/ft3)
  - `rotor_diameter` (number, default `120`, unit `m`, allowed: m / ft)
  - `cp` (number, default `0.45`, unit `empty`, allowed: empty)
  - `rated_power` (number, default `5`, unit `MW`, allowed: MW / kW / W)
  - `voltage_dip_pu` (number, default `0.2`, unit `p.u.`, allowed: p.u. / %)
  - `lvrt_duration_ms` (number, default `625`, unit `ms`, allowed: ms / s)
  - `scr` (number, default `5`, unit `empty`, allowed: empty)
  - `thd_percent` (number, default `2`, unit `%`, allowed: % / p.u.)
  - `freq_dev_hz` (number, default `0.05`, unit `Hz`, allowed: Hz / mHz)
- Outputs:
  - `p_theoretical_kw` (unit `kW`, precision 2, PRIMARY)
  - `capacity_factor_percent` (unit `%`, precision 2)
  - `lvrt_margin_ms` (unit `ms`, precision 1)
  - `voltage_dip_percent` (unit `%`, precision 1)
  - `thd_ratio` (unit `empty`, precision 4)
  - `grid_strength_index` (unit `empty`, precision 2)
  - `overall_score` (unit `分`, precision 1)
  - `status_code` (unit `index`, precision 0)

### `NE-1198` — Offshore 15MW Wind Turbine · Turbulence Intensity Verification Calculator

- Slug: `ne-03-054--ne-1198` · Site: https://www.supercalculator.top/calc/ne-03-054--ne-1198 · Standard: `AUTH-NE-IEC61400`
- Source: `src/ne-03-054--ne-1198.js` / `src/ne-03-054--ne-1198.py`
- Inputs:
  - `wind_speed_hub` (number, default `11`, unit `m/s`, allowed: m/s / km/h / mph / kn)
  - `air_density` (number, default `1.225`, unit `kg/m3`, allowed: kg/m3 / g/cm3 / lb/ft3)
  - `rotor_diameter` (number, default `240`, unit `m`, allowed: m / cm / mm / ft)
  - `cp_power_coefficient` (number, default `0.47`, unit `empty`, allowed: empty)
  - `rated_power` (number, default `15`, unit `MW`, allowed: MW / kW / GW / W / hp)
  - `turbulence_class` (select, default `B`, unit `empty`, allowed: empty)
  - `ti_measured` (number, default `12`, unit `%`, allowed: % / ratio)
- Outputs:
  - `turbulence_ratio` (unit `—`, precision 3, PRIMARY)
  - `sigma1_ms` (unit `m/s`, precision 3)
  - `ti_design_pct` (unit `%`, precision 2)
  - `ti_measured_pct` (unit `%`, precision 2)
  - `swept_area_m2` (unit `m²`, precision 1)
  - `aero_power_mw` (unit `MW`, precision 3)
  - `output_power_mw` (unit `MW`, precision 3)
  - `capacity_factor_pct` (unit `%`, precision 2)

## When to use

- Answering quantitative questions in New Energy & Storage / Wind Power Curve, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/e6-wind_power-04-001--ne-1873.js"); console.log(calculate({"wind_speed":10,"air_density":1.225,"rotor_diameter":120,"cp":0.45,"rated_power":5,"voltage_dip_pu":0.2,"lvrt_duration_ms":500,"scr":5,"thd_percent":2,"freq_dev_hz":0.05}, {"wind_speed":"m/s","air_density":"kg/m3","rotor_diameter":"m","cp":"empty","rated_power":"MW","voltage_dip_pu":"p.u.","lvrt_duration_ms":"ms","scr":"empty","thd_percent":"%","freq_dev_hz":"Hz"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/e6-wind_power-04-001--ne-1873.py'); print(m['calculate']({'wind_speed': 10, 'air_density': 1.225, 'rotor_diameter': 120, 'cp': 0.45, 'rated_power': 5, 'voltage_dip_pu': 0.2, 'lvrt_duration_ms': 500, 'scr': 5, 'thd_percent': 2, 'freq_dev_hz': 0.05}, {'wind_speed': 'm/s', 'air_density': 'kg/m3', 'rotor_diameter': 'm', 'cp': 'empty', 'rated_power': 'MW', 'voltage_dip_pu': 'p.u.', 'lvrt_duration_ms': 'ms', 'scr': 'empty', 'thd_percent': '%', 'freq_dev_hz': 'Hz'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/wind-farm-grid-power-quality-extreme-stress-test
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC
