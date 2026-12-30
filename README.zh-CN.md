[English](README.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 1.69 kW 到 429,416 kW：同一台 5 MW 风机，4 组风速参数跑出 25.4 万倍差距

[![Domain](https://img.shields.io/badge/domain-New-Energy-%26-Storage-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-NE-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可通过上方三个已注册 DOI 引用或下载本仓库。

**110kV 升压站 · 低穿 625ms 标准包络下，风电场并网与电能质量算子的极端工况压力测试**

| 项目 | 值 |
| --- | --- |
| 内容类型 | `data_trend_report` (trend) |
| 所属领域 | New Energy & Storage / 新能源与储能 (`NE`) |
| 二级子类 | Wind Power Curve / 风电与功率曲线 (`NE-03`) |
| 关联算子 | 2 |
| 文章 ID | `TRD-03590` |
| 许可证 | MIT © TRANSCEND DATA LLC |

## 核心结论

> 风速从 1 m/s 抬到 50 m/s，理论捕获功率放大 254,141 倍；但 429,416 kW 是未限功率的理论气动功率，不是并网注入功率。

### 完整报告中的高频问题

- **为什么 429,416 kW 远超 5 MW 额定功率？**
- **625 ms 低穿和 500 ms 测试点矛盾吗？**
- **这 4 组数据能直接用于并网设计吗？**
- **如何复现这组结果？**

## 公式与参数对照表

### 输入参数

| 算子 | 入参键 | 类型 | 默认值 | 单位 | 允许单位 |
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

### 输出结果

| 算子 | 出参键 | 单位 | 精度 | 主输出 |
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

### 核心公式（摘自 src/ 分步计算）

| 算子 | 公式 |
| --- | --- |
| `e6-wind_power-04-001--ne-1873` | — |
| `ne-03-054--ne-1198` | — |

## 关联算子列表

下列算子均在 `src/` 中提供真实、零外部依赖的实现。

- **[风电场并网与电能质量 · 110kV 升压站 · 低穿 625ms 校核](https://www.supercalculator.top/zh-cn/calc/e6-wind_power-04-001--ne-1873)** — `NE-1873` / `e6-wind_power-04-001--ne-1873`
  - 输入参数: wind_speed (m/s), air_density (kg/m3), rotor_diameter (m), cp (empty), rated_power (MW), voltage_dip_pu (p.u.), lvrt_duration_ms (ms), scr (empty), thd_percent (%), freq_dev_hz (Hz)
  - 输出结果: p_theoretical_kw (kW), capacity_factor_percent (%), lvrt_margin_ms (ms), voltage_dip_percent (%), thd_ratio (empty), grid_strength_index (empty), overall_score (分), status_code (index)
  - 标准依据: `EXT6-GBT19963` · 源码: `src/e6-wind_power-04-001--ne-1873.js`, `src/e6-wind_power-04-001--ne-1873.py`
- **[海上 15MW 机组 · 湍流强度校核计算器](https://www.supercalculator.top/zh-cn/calc/ne-03-054--ne-1198)** — `NE-1198` / `ne-03-054--ne-1198`
  - 输入参数: wind_speed_hub (m/s), air_density (kg/m3), rotor_diameter (m), cp_power_coefficient (empty), rated_power (MW), turbulence_class (empty), ti_measured (%)
  - 输出结果: turbulence_ratio (—), sigma1_ms (m/s), ti_design_pct (%), ti_measured_pct (%), swept_area_m2 (m²), aero_power_mw (MW), output_power_mw (MW), capacity_factor_pct (%)
  - 标准依据: `AUTH-NE-IEC61400` · 源码: `src/ne-03-054--ne-1198.js`, `src/ne-03-054--ne-1198.py`

## 仓库结构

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

## 完整报告

- 完整报告 (数据对比报告): [https://www.supercalculator.top/zh-cn/insights/wind-farm-grid-power-quality-extreme-stress-test](https://www.supercalculator.top/zh-cn/insights/wind-farm-grid-power-quality-extreme-stress-test)

## 快速运行

```bash
# 用 sample_cases 串联运行全部算子
node src/run_all.js

# 单个算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/e6-wind_power-04-001--ne-1873.js"); console.log(calculate({"wind_speed":10,"air_density":1.225,"rotor_diameter":120,"cp":0.45,"rated_power":5,"voltage_dip_pu":0.2,"lvrt_duration_ms":500,"scr":5,"thd_percent":2,"freq_dev_hz":0.05}, {"wind_speed":"m/s","air_density":"kg/m3","rotor_diameter":"m","cp":"empty","rated_power":"MW","voltage_dip_pu":"p.u.","lvrt_duration_ms":"ms","scr":"empty","thd_percent":"%","freq_dev_hz":"Hz"}));'

# 单个算子（Python）
python -c "import runpy; m=runpy.run_path('src/e6-wind_power-04-001--ne-1873.py'); print(m['calculate']({'wind_speed': 10, 'air_density': 1.225, 'rotor_diameter': 120, 'cp': 0.45, 'rated_power': 5, 'voltage_dip_pu': 0.2, 'lvrt_duration_ms': 500, 'scr': 5, 'thd_percent': 2, 'freq_dev_hz': 0.05}, {'wind_speed': 'm/s', 'air_density': 'kg/m3', 'rotor_diameter': 'm', 'cp': 'empty', 'rated_power': 'MW', 'voltage_dip_pu': 'p.u.', 'lvrt_duration_ms': 'ms', 'scr': 'empty', 'thd_percent': '%', 'freq_dev_hz': 'Hz'}))"
```

## 引用与 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 许可证

MIT © TRANSCEND DATA LLC. 详见 LICENSE。
