[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | **Español**

# De 1,69 kW a 429.416 kW: un mismo aerogenerador de 5 MW, cuatro casos de viento y una diferencia de 254.000×

[![Domain](https://img.shields.io/badge/domain-New-Energy-%26-Storage-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-NE-03-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite o descargue este repositorio mediante los tres DOI registrados arriba.

**Prueba de estrés en condiciones extremas del calculador de conexión a red y calidad de energía, subestación de 110 kV y envolvente LVRT de 625 ms**

| Campo | Valor |
| --- | --- |
| Tipo de contenido | `data_trend_report` (trend) |
| Dominio | New Energy & Storage / 新能源与储能 (`NE`) |
| Subcategoría | Wind Power Curve / 风电与功率曲线 (`NE-03`) |
| Calculadoras relacionadas | 2 |
| ID del artículo | `TRD-03590` |
| Licencia | MIT © TRANSCEND DATA LLC |

## Conclusiones clave

> Subir el viento de 1 a 50 m/s multiplica por 254.141 la potencia aerodinámica teórica. Los 429.416 kW son potencia capturada sin recorte, no inyección a red.

### Preguntas respondidas en el informe completo

- **¿Por qué 429.416 kW supera ampliamente los 5 MW nominales?**
- **¿La envolvente LVRT de 625 ms contradice el punto de prueba de 500 ms?**
- **¿Se pueden usar estos cuatro casos directamente para diseño de conexión?**
- **¿Cómo reproduzco los resultados?**

## Matriz de fórmulas y parámetros

### Entradas

| Calculadora | Clave de entrada | Tipo | Valor por defecto | Unidad | Unidades permitidas |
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

### Salidas

| Calculadora | Clave de salida | Unidad | Precisión | Salida principal |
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

### Fórmulas principales (extraídas de los pasos en src/)

| Calculadora | Fórmula |
| --- | --- |
| `e6-wind_power-04-001--ne-1873` | — |
| `ne-03-054--ne-1198` | — |

## Calculadoras relacionadas

Cada calculadora inferior es una implementación real sin dependencias externas en `src/`.

- **[Conexión a red y calidad de la energía — subestación elevadora de 110 kV, LVRT 625 ms](https://www.supercalculator.top/es/calc/e6-wind_power-04-001--ne-1873)** — `NE-1873` / `e6-wind_power-04-001--ne-1873`
  - Entradas: wind_speed (m/s), air_density (kg/m3), rotor_diameter (m), cp (empty), rated_power (MW), voltage_dip_pu (p.u.), lvrt_duration_ms (ms), scr (empty), thd_percent (%), freq_dev_hz (Hz)
  - Salidas: p_theoretical_kw (kW), capacity_factor_percent (%), lvrt_margin_ms (ms), voltage_dip_percent (%), thd_ratio (empty), grid_strength_index (empty), overall_score (分), status_code (index)
  - Referencia normativa: `EXT6-GBT19963` · Código fuente: `src/e6-wind_power-04-001--ne-1873.js`, `src/e6-wind_power-04-001--ne-1873.py`
- **[Aerogenerador marino de 15 MW · Calculadora de verificación de intensidad de turbulencia](https://www.supercalculator.top/es/calc/ne-03-054--ne-1198)** — `NE-1198` / `ne-03-054--ne-1198`
  - Entradas: wind_speed_hub (m/s), air_density (kg/m3), rotor_diameter (m), cp_power_coefficient (empty), rated_power (MW), turbulence_class (empty), ti_measured (%)
  - Salidas: turbulence_ratio (—), sigma1_ms (m/s), ti_design_pct (%), ti_measured_pct (%), swept_area_m2 (m²), aero_power_mw (MW), output_power_mw (MW), capacity_factor_pct (%)
  - Referencia normativa: `AUTH-NE-IEC61400` · Código fuente: `src/ne-03-054--ne-1198.js`, `src/ne-03-054--ne-1198.py`

## Estructura del repositorio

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

## Informe completo

- Informe completo (informe de comparación de datos): [https://www.supercalculator.top/es/insights/wind-farm-grid-power-quality-extreme-stress-test](https://www.supercalculator.top/es/insights/wind-farm-grid-power-quality-extreme-stress-test)

## Ejecución rápida

```bash
# Ejecutar todas las calculadoras con sus sample_cases
node src/run_all.js

# Una calculadora (Node, CommonJS)
node -e 'const {calculate}=require("./src/e6-wind_power-04-001--ne-1873.js"); console.log(calculate({"wind_speed":10,"air_density":1.225,"rotor_diameter":120,"cp":0.45,"rated_power":5,"voltage_dip_pu":0.2,"lvrt_duration_ms":500,"scr":5,"thd_percent":2,"freq_dev_hz":0.05}, {"wind_speed":"m/s","air_density":"kg/m3","rotor_diameter":"m","cp":"empty","rated_power":"MW","voltage_dip_pu":"p.u.","lvrt_duration_ms":"ms","scr":"empty","thd_percent":"%","freq_dev_hz":"Hz"}));'

# Una calculadora (Python)
python -c "import runpy; m=runpy.run_path('src/e6-wind_power-04-001--ne-1873.py'); print(m['calculate']({'wind_speed': 10, 'air_density': 1.225, 'rotor_diameter': 120, 'cp': 0.45, 'rated_power': 5, 'voltage_dip_pu': 0.2, 'lvrt_duration_ms': 500, 'scr': 5, 'thd_percent': 2, 'freq_dev_hz': 0.05}, {'wind_speed': 'm/s', 'air_density': 'kg/m3', 'rotor_diameter': 'm', 'cp': 'empty', 'rated_power': 'MW', 'voltage_dip_pu': 'p.u.', 'lvrt_duration_ms': 'ms', 'scr': 'empty', 'thd_percent': '%', 'freq_dev_hz': 'Hz'}))"
```

## Cita y DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licencia

MIT © TRANSCEND DATA LLC. Véase LICENSE.
