**English** | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 1.69 kW to 429,416 kW: One 5 MW Turbine, Four Wind Cases, a 254,000× Spread

[![Domain](https://img.shields.io/badge/domain-New-Energy-%26-Storage-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-NE-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite or download this repository using the three registered DOIs above.

**Extreme-condition stress test of the wind farm grid-connection and power-quality calculator at a 110 kV booster station with a 625 ms LVRT envelope**

| Field | Value |
| --- | --- |
| Content type | `data_trend_report` (trend) |
| Domain | New Energy & Storage / 新能源与储能 (`NE`) |
| Sub-category | Wind Power Curve / 风电与功率曲线 (`NE-03`) |
| Calculators | 2 |
| Article ID | `TRD-03590` |
| License | MIT © TRANSCEND DATA LLC |

## Key takeaways

> Raising wind speed from 1 to 50 m/s multiplies theoretical captured power by 254,141×. The 429,416 kW figure is uncapped aerodynamic power, not grid injection.

### Questions answered in the full report

- **Why is 429,416 kW far above the 5 MW rating?**
- **Does the 625 ms LVRT envelope conflict with the 500 ms test point?**
- **Can these four cases be used directly for grid design?**
- **How can I reproduce the results?**

## Formula & parameter matrix

### Inputs

| Calculator | Input key | Type | Default | Unit | Allowed units |
| --- | --- | --- | ---: | --- | --- |
| `e6-wind_power-04-001--ne-1873` | `wind_speed` | number | 10 | m/s | m/s, km/h, mph |
| `e6-wind_power-04-001--ne-1873` | `air_density` | number | 1.225 | kg/m3 | kg/m3, g/cm3, lb/ft3 |
| `e6-wind_power-04-001--ne-1873` | `rotor_diameter` | number | 120 | m | m, ft |
| `e6-wind_power-04-001--ne-1873` | `cp` | number | 0.45 | empty | empty |
| `e6-wind_power-04-001--ne-1873` | `rated_power` | number | 5 | MW | MW, kW, W |
| `e6-wind_power-04-001--ne-1873` | `voltage_dip_pu` | number | 0.2 | p.u. | p.u., % |
| `e6-wind_power-04-001--ne-1873` | `lvrt_duration_ms` | number | 625 | ms | ms, s |
| `e6-wind_power-04-001--ne-1873` | `scr` | number | 5 | empty | empty |
| `e6-wind_power-04-001--ne-1873` | `thd_percent` | number | 2 | % | %, p.u. |
| `e6-wind_power-04-001--ne-1873` | `freq_dev_hz` | number | 0.05 | Hz | Hz, mHz |
| `ne-03-054--ne-1198` | `wind_speed_hub` | number | 11 | m/s | m/s, km/h, mph, kn |
| `ne-03-054--ne-1198` | `air_density` | number | 1.225 | kg/m3 | kg/m3, g/cm3, lb/ft3 |
| `ne-03-054--ne-1198` | `rotor_diameter` | number | 240 | m | m, cm, mm, ft |
| `ne-03-054--ne-1198` | `cp_power_coefficient` | number | 0.47 | empty | empty |
| `ne-03-054--ne-1198` | `rated_power` | number | 15 | MW | MW, kW, GW, W, hp |
| `ne-03-054--ne-1198` | `turbulence_class` | select | B | empty | empty |
| `ne-03-054--ne-1198` | `ti_measured` | number | 12 | % | %, ratio |

### Outputs

| Calculator | Output key | Unit | Precision | Primary |
| --- | --- | --- | ---: | :---: |
| `e6-wind_power-04-001--ne-1873` | `p_theoretical_kw` | kW | 2 | ✓ |
| `e6-wind_power-04-001--ne-1873` | `capacity_factor_percent` | % | 2 |  |
| `e6-wind_power-04-001--ne-1873` | `lvrt_margin_ms` | ms | 1 |  |
| `e6-wind_power-04-001--ne-1873` | `voltage_dip_percent` | % | 1 |  |
| `e6-wind_power-04-001--ne-1873` | `thd_ratio` | empty | 4 |  |
| `e6-wind_power-04-001--ne-1873` | `grid_strength_index` | empty | 2 |  |
| `e6-wind_power-04-001--ne-1873` | `overall_score` | 分 | 1 |  |
| `e6-wind_power-04-001--ne-1873` | `status_code` | index | 0 |  |
| `ne-03-054--ne-1198` | `turbulence_ratio` | — | 3 | ✓ |
| `ne-03-054--ne-1198` | `sigma1_ms` | m/s | 3 |  |
| `ne-03-054--ne-1198` | `ti_design_pct` | % | 2 |  |
| `ne-03-054--ne-1198` | `ti_measured_pct` | % | 2 |  |
| `ne-03-054--ne-1198` | `swept_area_m2` | m² | 1 |  |
| `ne-03-054--ne-1198` | `aero_power_mw` | MW | 3 |  |
| `ne-03-054--ne-1198` | `output_power_mw` | MW | 3 |  |
| `ne-03-054--ne-1198` | `capacity_factor_pct` | % | 2 |  |

### Core formulas (extracted from src/ steps)

| Calculator | Formula |
| --- | --- |
| `e6-wind_power-04-001--ne-1873` | — |
| `ne-03-054--ne-1198` | — |

## Related calculators

Every calculator below is a real, dependency-free implementation in `src/`.

- **[Wind Farm Grid Connection & Power Quality — 110 kV Booster Station, LVRT 625 ms](https://www.supercalculator.top/calc/e6-wind_power-04-001--ne-1873)** — `NE-1873` / `e6-wind_power-04-001--ne-1873`
  - Inputs: wind_speed (m/s), air_density (kg/m3), rotor_diameter (m), cp (empty), rated_power (MW), voltage_dip_pu (p.u.), lvrt_duration_ms (ms), scr (empty), thd_percent (%), freq_dev_hz (Hz)
  - Outputs: p_theoretical_kw (kW), capacity_factor_percent (%), lvrt_margin_ms (ms), voltage_dip_percent (%), thd_ratio (empty), grid_strength_index (empty), overall_score (分), status_code (index)
  - Standard ref: `EXT6-GBT19963` · Source: `src/e6-wind_power-04-001--ne-1873.js`, `src/e6-wind_power-04-001--ne-1873.py`
- **[Offshore 15MW Wind Turbine · Turbulence Intensity Verification Calculator](https://www.supercalculator.top/calc/ne-03-054--ne-1198)** — `NE-1198` / `ne-03-054--ne-1198`
  - Inputs: wind_speed_hub (m/s), air_density (kg/m3), rotor_diameter (m), cp_power_coefficient (empty), rated_power (MW), turbulence_class (empty), ti_measured (%)
  - Outputs: turbulence_ratio (—), sigma1_ms (m/s), ti_design_pct (%), ti_measured_pct (%), swept_area_m2 (m²), aero_power_mw (MW), output_power_mw (MW), capacity_factor_pct (%)
  - Standard ref: `AUTH-NE-IEC61400` · Source: `src/ne-03-054--ne-1198.js`, `src/ne-03-054--ne-1198.py`

## Repository layout

```text
1-69-kw-to-429-416-one-5-mw-turbine-four-wind-cases-a-254-000-spread/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## Full report

- Full report (data comparison report): [https://www.supercalculator.top/insights/wind-farm-grid-power-quality-extreme-stress-test](https://www.supercalculator.top/insights/wind-farm-grid-power-quality-extreme-stress-test)

## Quick run

```bash
# Run all calculators against their sample_cases
node src/run_all.js

# Single calculator (Node, CommonJS)
node -e 'const {calculate}=require("./src/e6-wind_power-04-001--ne-1873.js"); console.log(calculate({"wind_speed":10,"air_density":1.225,"rotor_diameter":120,"cp":0.45,"rated_power":5,"voltage_dip_pu":0.2,"lvrt_duration_ms":500,"scr":5,"thd_percent":2,"freq_dev_hz":0.05}, {"wind_speed":"m/s","air_density":"kg/m3","rotor_diameter":"m","cp":"empty","rated_power":"MW","voltage_dip_pu":"p.u.","lvrt_duration_ms":"ms","scr":"empty","thd_percent":"%","freq_dev_hz":"Hz"}));'

# Single calculator (Python)
python -c "import runpy; m=runpy.run_path('src/e6-wind_power-04-001--ne-1873.py'); print(m['calculate']({'wind_speed': 10, 'air_density': 1.225, 'rotor_diameter': 120, 'cp': 0.45, 'rated_power': 5, 'voltage_dip_pu': 0.2, 'lvrt_duration_ms': 500, 'scr': 5, 'thd_percent': 2, 'freq_dev_hz': 0.05}, {'wind_speed': 'm/s', 'air_density': 'kg/m3', 'rotor_diameter': 'm', 'cp': 'empty', 'rated_power': 'MW', 'voltage_dip_pu': 'p.u.', 'lvrt_duration_ms': 'ms', 'scr': 'empty', 'thd_percent': '%', 'freq_dev_hz': 'Hz'}))"
```

## Citation & DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## License

MIT © TRANSCEND DATA LLC. See LICENSE.
