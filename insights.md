# 1.69 kW to 429,416 kW: One 5 MW Turbine, Four Wind Cases, a 254,000× Spread

> [English](#english) | [简体中文](#简体中文) · [https://www.supercalculator.top/insights/wind-farm-grid-power-quality-extreme-stress-test](https://www.supercalculator.top/insights/wind-farm-grid-power-quality-extreme-stress-test)

## English

**Extreme-condition stress test of the wind farm grid-connection and power-quality calculator at a 110 kV booster station with a 625 ms LVRT envelope**

> **Key takeaway**: Raising wind speed from 1 to 50 m/s multiplies theoretical captured power by 254,141×. The 429,416 kW figure is uncapped aerodynamic power, not grid injection.

## One 5 MW turbine, a 254,000× spread

This stress test targets **NE-1873 Wind farm grid connection and power quality · 110 kV booster station · LVRT 625 ms** (standard reference EXT6-GBT19963). Only two inputs move along the condition-intensity axis: wind speed and air density. Everything else is held fixed: voltage dip 0.2 p.u., LVRT test point 500 ms, short-circuit ratio 5, THD 2%, frequency deviation 0.05 Hz.

| Case | Wind (m/s) | Air density (kg/m³) | Theoretical power (kW) | vs lower bound |
|---|---:|---:|---:|---:|
| Lower bound | 1 | 0.664 | 1.689674 | 1× |
| Baseline | 20 | 0.93 | 18,932.493968 | 11,204× |
| Upper bound | 42.5 | 1.245 | 243,204.178982 | 143,935× |
| Over-limit stress | 50 | 1.35 | 429,416.445838 | 254,141× |

**The contrast**: raising wind speed from 1 to 50 m/s multiplies theoretical captured power by **254,141×**. Wind speed alone contributes 125,000×; air density from 0.664 to 1.35 kg/m³ adds about 2.03×. That is the cubic power-curve law in plain sight.

**The boundary that must be labelled**: 429,416 kW is **uncapped theoretical aerodynamic power**, not grid injection. The rated-power input is 5 MW, and real active power is clipped near rated by the converter. LVRT, SCR, THD and frequency are grid-verification conditions; they do not change the aerodynamic output. The lower-bound and over-limit cases are therefore **extreme-condition boundary references**, not design points or energy-yield forecasts.

The 625 ms in the title is the standard LVRT envelope; the test point here is 500 ms, leaving 125 ms of margin to check. All four statuses are safe, but that only means the calculation module did not trigger a threshold, not that the grid connection is validated.

Reproduce it here: [Wind farm grid connection and power quality · 110 kV booster station · LVRT 625 ms](https://www.supercalculator.top/calc/e6-wind_power-04-001--ne-1873). For an offshore comparison, see [Offshore 15 MW turbine · turbulence intensity](https://www.supercalculator.top/calc/ne-03-054--ne-1198).

## Takeaway

The news value is not that a turbine can produce 429 MW. It is that **under one fixed set of grid checks, the wind-resource input alone separates theoretical power by more than five orders of magnitude**. Put the rated-power cap, the LVRT window and power-quality limits back on the same chart, and the contrast becomes a reusable engineering judgement.

## FAQ

### Why is 429,416 kW far above the 5 MW rating?

The output is uncapped theoretical aerodynamic power from P=0.5ρAv³Cp. The 5 MW rating is a grid-side cap, so the two are different quantities.

### Does the 625 ms LVRT envelope conflict with the 500 ms test point?

No. 625 ms is the standard envelope; 500 ms is the test point, leaving a 125 ms margin check.

### Can these four cases be used directly for grid design?

No. The lower-bound and over-limit cases are extreme boundary references. Use site wind resource, curtailment strategy, LVRT and power-quality checks before design.

### How can I reproduce the results?

Open the NE-1873 calculator and enter the wind speed, air density and fixed parameters from the table.

---

## 简体中文

**110kV 升压站 · 低穿 625ms 标准包络下，风电场并网与电能质量算子的极端工况压力测试**

> **核心结论**：风速从 1 m/s 抬到 50 m/s，理论捕获功率放大 254,141 倍；但 429,416 kW 是未限功率的理论气动功率，不是并网注入功率。

## 同一台 5 MW 风机，为什么能跑出 25.4 万倍差距？

本次压力测试锚定 **NE-1873 风电场并网与电能质量 · 110kV 升压站 · 低穿 625ms**（标准参考 EXT6-GBT19963），沿「工况强度」轴只改变两个输入：风速与空气密度。其余并网条件固定：电压跌落 0.2 p.u.、低穿测试点 500 ms、短路比 5、THD 2%、频率偏差 0.05 Hz。

| 组别 | 风速 (m/s) | 空气密度 (kg/m³) | 理论功率 (kW) | 相对下限 |
|---|---:|---:|---:|---:|
| 下限边界 | 1 | 0.664 | 1.689674 | 1× |
| 常规基准 | 20 | 0.93 | 18,932.493968 | 11,204× |
| 上限边界 | 42.5 | 1.245 | 243,204.178982 | 143,935× |
| 越界压力测试 | 50 | 1.35 | 429,416.445838 | 254,141× |

**核心反差**：从 1 m/s 到 50 m/s，理论捕获功率放大 **254,141 倍**；仅风速一项就贡献 125,000 倍，空气密度从 0.664 到 1.35 kg/m³ 再叠加约 2.03 倍。这就是功率曲线三次方律的直观后果。

**必须标注的边界**：429,416 kW 是**未限功率的理论气动功率**，不是并网注入功率。该算子的额定功率输入为 5 MW，实际并网有功会被变流器限幅在额定附近；低穿、SCR、THD、频率偏差只作为并网校验条件，不改变气动侧输出。因此「越界压力测试」与「下限边界」都应视为**极端工况边界参考**，不能直接当作设计工况或发电量预测。

另外，标题中的 625 ms 是低穿标准包络要求，本组测试点取 500 ms，用于检查 125 ms 的裕度；四组结果的 status 均为 safe，仅表示该计算模块未触发阈值，不代表并网安全结论。

复现入口：[风电场并网与电能质量 · 110kV 升压站 · 低穿 625ms](https://www.supercalculator.top/zh-cn/calc/e6-wind_power-04-001--ne-1873)。想对比海上机组湍流工况，可继续使用 [海上 15MW 机组 · 湍流强度](https://www.supercalculator.top/zh-cn/calc/ne-03-054--ne-1198)。

## 结论

这组数据的新闻点不是「风机能发 429 MW」，而是**同一套并网校验参数下，风资源输入能把理论功率拉开五个数量级**。把额定限幅、低穿窗口和电能质量约束放回同一张图，才能把反差感变成可复用的工程判断。

## 常见问题

### 为什么 429,416 kW 远超 5 MW 额定功率？

该输出是未限功率的理论气动功率，按 P=0.5ρAv³Cp 计算；额定功率 5 MW 是并网侧限幅值，两者不是同一口径。

### 625 ms 低穿和 500 ms 测试点矛盾吗？

不矛盾。625 ms 是标准包络要求，500 ms 是本组测试点，用来留出 125 ms 裕度。

### 这 4 组数据能直接用于并网设计吗？

不能。下限与越界组属于极端工况边界参考，需结合真实机位风资源、限功率策略、低穿与电能质量校验后使用。

### 如何复现这组结果？

打开 NE-1873 计算器，按表中风速、空气密度及其余固定参数输入即可复算。

---

Full report / 完整报告: [https://www.supercalculator.top/insights/wind-farm-grid-power-quality-extreme-stress-test](https://www.supercalculator.top/insights/wind-farm-grid-power-quality-extreme-stress-test)
