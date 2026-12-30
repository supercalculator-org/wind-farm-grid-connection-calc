[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語** | [Français](README.fr.md) | [Español](README.es.md)

# 1.69 kW から 429,416 kW へ：同じ 5 MW 風車が 4 組の風速条件で 25.4 万倍の差

[![Domain](https://img.shields.io/badge/domain-New-Energy-%26-Storage-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-NE-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 上記の 3 つの登録済み DOI から本リポジトリの引用・ダウンロードができます。

**110kV 昇圧変電所・低電圧ライドスルー 625ms 包絡線における風力発電所連系と電力品質の極端条件ストレステスト**

| 項目 | 値 |
| --- | --- |
| コンテンツ種別 | `data_trend_report` (trend) |
| 分野 | New Energy & Storage / 新能源与储能 (`NE`) |
| サブカテゴリ | Wind Power Curve / 风电与功率曲线 (`NE-03`) |
| 関連計算ツール | 2 |
| 記事 ID | `TRD-03590` |
| ライセンス | MIT © TRANSCEND DATA LLC |

## 主な結論

> 風速 1 m/s から 50 m/s へ上げると、理論捕捉出力は 254,141 倍に。429,416 kW は定格制限前の理論空力出力であり、連系注入電力ではない。

### 本レポートで回答するよくある質問

- **なぜ 429,416 kW は 5 MW 定格を大きく超えるのですか？**
- **625 ms の LVRT 包絡線と 500 ms の試験点は矛盾しませんか？**
- **この 4 ケースはそのまま連系設計に使えますか？**
- **結果を再現するには？**

## 数式・パラメータ対応表

### 入力パラメータ

| 計算ツール | 入力キー | 型 | 既定値 | 単位 | 許容単位 |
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

### 出力結果

| 計算ツール | 出力キー | 単位 | 精度 | 主出力 |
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

### 主要数式（src/ の steps から抽出）

| 計算ツール | 数式 |
| --- | --- |
| `e6-wind_power-04-001--ne-1873` | — |
| `ne-03-054--ne-1198` | — |

## 関連計算ツール一覧

以下の計算ツールは `src/` に外部依存なしの実装として収録されています。

- **[風力発電所の系統連系と電力品質 · 110kV昇圧変電所 · LVRT 625ms 判定](https://www.supercalculator.top/ja/calc/e6-wind_power-04-001--ne-1873)** — `NE-1873` / `e6-wind_power-04-001--ne-1873`
  - 入力パラメータ: wind_speed (m/s), air_density (kg/m3), rotor_diameter (m), cp (empty), rated_power (MW), voltage_dip_pu (p.u.), lvrt_duration_ms (ms), scr (empty), thd_percent (%), freq_dev_hz (Hz)
  - 出力結果: p_theoretical_kw (kW), capacity_factor_percent (%), lvrt_margin_ms (ms), voltage_dip_percent (%), thd_ratio (empty), grid_strength_index (empty), overall_score (分), status_code (index)
  - 準拠規格: `EXT6-GBT19963` · ソース: `src/e6-wind_power-04-001--ne-1873.js`, `src/e6-wind_power-04-001--ne-1873.py`
- **[洋上 15MW 風車・乱流強度照査オンライン計算機](https://www.supercalculator.top/ja/calc/ne-03-054--ne-1198)** — `NE-1198` / `ne-03-054--ne-1198`
  - 入力パラメータ: wind_speed_hub (m/s), air_density (kg/m3), rotor_diameter (m), cp_power_coefficient (empty), rated_power (MW), turbulence_class (empty), ti_measured (%)
  - 出力結果: turbulence_ratio (—), sigma1_ms (m/s), ti_design_pct (%), ti_measured_pct (%), swept_area_m2 (m²), aero_power_mw (MW), output_power_mw (MW), capacity_factor_pct (%)
  - 準拠規格: `AUTH-NE-IEC61400` · ソース: `src/ne-03-054--ne-1198.js`, `src/ne-03-054--ne-1198.py`

## リポジトリ構成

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

## 完全レポート

- 完全レポート (データ比較レポート): [https://www.supercalculator.top/ja/insights/wind-farm-grid-power-quality-extreme-stress-test](https://www.supercalculator.top/ja/insights/wind-farm-grid-power-quality-extreme-stress-test)

## クイック実行

```bash
# sample_cases で全計算ツールを連続実行
node src/run_all.js

# 単一計算ツール（Node、CommonJS）
node -e 'const {calculate}=require("./src/e6-wind_power-04-001--ne-1873.js"); console.log(calculate({"wind_speed":10,"air_density":1.225,"rotor_diameter":120,"cp":0.45,"rated_power":5,"voltage_dip_pu":0.2,"lvrt_duration_ms":500,"scr":5,"thd_percent":2,"freq_dev_hz":0.05}, {"wind_speed":"m/s","air_density":"kg/m3","rotor_diameter":"m","cp":"empty","rated_power":"MW","voltage_dip_pu":"p.u.","lvrt_duration_ms":"ms","scr":"empty","thd_percent":"%","freq_dev_hz":"Hz"}));'

# 単一計算ツール（Python）
python -c "import runpy; m=runpy.run_path('src/e6-wind_power-04-001--ne-1873.py'); print(m['calculate']({'wind_speed': 10, 'air_density': 1.225, 'rotor_diameter': 120, 'cp': 0.45, 'rated_power': 5, 'voltage_dip_pu': 0.2, 'lvrt_duration_ms': 500, 'scr': 5, 'thd_percent': 2, 'freq_dev_hz': 0.05}, {'wind_speed': 'm/s', 'air_density': 'kg/m3', 'rotor_diameter': 'm', 'cp': 'empty', 'rated_power': 'MW', 'voltage_dip_pu': 'p.u.', 'lvrt_duration_ms': 'ms', 'scr': 'empty', 'thd_percent': '%', 'freq_dev_hz': 'Hz'}))"
```

## 引用と DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## ライセンス

MIT © TRANSCEND DATA LLC. LICENSE を参照。
