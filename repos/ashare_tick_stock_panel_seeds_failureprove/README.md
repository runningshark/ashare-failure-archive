# ashare_tick_stock_panel_seeds_failureprove

**A股自托管量化工作台 tick-stock-panel 的 13 个内置选股策略（超卖反转、新低反转、长下影、MACD 底背离、逼近涨停、强势高开、超卖抄底、回踩 20 日线、放量站上 20 日线、均线粘合突破、低波动龙头、平台突破、缩量回踩）：A股第十二轮，全部失败。** 属于 [A股量化失败合集 ashare-failure-archive](https://github.com/runningshark/ashare-failure-archive)。

| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |
|---|---|---|---|---|---|
| 87 | L01 | tick-stock-panel 超卖反转：RSI14 < 30、涨幅 > 1%、站上 5 日均线，次日开盘买；下穿 20 日均线、−5% 止损或 15 天离场 | 确认失败（显著为负） | 每笔超出随手进场 −0.64%（t = −3.18）；训练段 / 验证段 t −2.68 / −1.94 | [详情](reports/L01_oversold_reversal.md) |
| 88 | L02 | tick-stock-panel 60 日新低反转：收盘创 60 日新低但收阳、量比 ≥ 1.5，次日开盘买；下穿 20 日均线、−6% 或 15 天离场 | 确认失败（显著为负） | 每笔超出随手进场 −0.73%（t = −3.49）；训练段 / 验证段 t −2.90 / −2.34 | [详情](reports/L02_new_60d_low_reversal.md) |
| 89 | L03 | tick-stock-panel 长下影反击：5 日跌 5% 以上后收长下影、放量、收在当天上半部，次日开盘买；跌破 5 日均线、−5% 或 10 天离场 | 确认失败（显著为负） | 每笔超出随手进场 −0.31%（t = −4.30）；训练段 / 验证段 t −2.26 / −3.81 | [详情](reports/L03_long_lower_shadow.md) |
| 90 | L04 | tick-stock-panel MACD 零轴下复苏：股价创 20 日新低而 DIF 比 10 天前高（底背离），次日开盘买；DIF 上穿 0、−6% 或 20 天离场 | 确认失败（显著为负） | 每笔超出随手进场 −0.84%（t = −8.44）；训练段 / 验证段 t −6.62 / −5.45 | [详情](reports/L04_macd_below_zero_revival.md) |
| 91 | L05 | tick-stock-panel 逼近涨停：涨幅 > 7% 且离涨停 3% 以内，次日开盘买；下穿 20 日均线、−5% 或 5 天离场 | 确认失败（显著为负） | 每笔超出随手进场 −1.44%（t = −27.41）；训练段 / 验证段 t −18.41 / −21.23 | [详情](reports/L05_near_limit_up_chase.md) |
| 92 | L06 | tick-stock-panel 强势高开：高开 3% 以上、收阳、涨幅 > 3%，次日开盘买；下穿 20 日均线、−5% 或 10 天离场 | 确认失败（显著为负） | 每笔超出随手进场 −1.52%（t = −15.21）；训练段 / 验证段 t −9.17 / −12.67 | [详情](reports/L06_strong_gap_open.md) |
| 93 | L07 | tick-stock-panel 超卖抄底：RSI14 < 30、收阳、量比 ≥ 1.2，次日开盘买；下穿 20 日均线、−5% 或 15 天离场 | 确认失败（显著为负） | 每笔超出随手进场 −0.64%（t = −4.16）；训练段 / 验证段 t −4.13 / −2.18 | [详情](reports/L07_oversold_bounce.md) |
| 94 | L08 | tick-stock-panel 回踩 20 日线：均线多头排列、收盘在 20 日线 ±2% 内且收涨，次日开盘买；跌破 20 日线、5/20 死叉、−5% 或 15 天离场 | 确认失败（显著为负） | 每笔超出随手进场 −0.54%（t = −11.18）；训练段 / 验证段 t −7.87 / −8.00 | [详情](reports/L08_pullback_ma20_bounce.md) |
| 95 | L09 | tick-stock-panel 放量站上 20 日线：收盘上穿 20 日均线、量比 ≥ 2、收阳，次日开盘买；下穿 20 日线、−6% 或 15 天离场 | 确认失败（显著为负） | 每笔超出随手进场 −0.88%（t = −14.00）；训练段 / 验证段 t −9.55 / −10.62 | [详情](reports/L09_volume_ma20_breakout.md) |
| 96 | L10 | tick-stock-panel 均线粘合突破：5/10/20 日均线粘合 5 天后放量收在三线之上，次日开盘买；跌破 10 日线、−6% 或 15 天离场 | 确认失败（显著为负） | 每笔超出随手进场 −0.85%（t = −13.61）；训练段 / 验证段 t −11.04 / −8.30 | [详情](reports/L10_ma_squeeze_breakout.md) |
| 97 | L11 | tick-stock-panel 低波动龙头：20 日涨幅为正、年化波动 < 30%、在 20 日线上方，次日开盘买；下穿 20 日线、−5% 或 30 天离场 | 确认失败（显著为负） | 每笔超出随手进场 −0.43%（t = −5.04）；训练段 / 验证段 t −4.66 / −2.45 | [详情](reports/L11_low_volatility_leader.md) |
| 98 | L12 | tick-stock-panel 平台突破：前 10 天振幅 ≤ 8%、收盘突破平台上沿、量比 ≥ 1.5，次日开盘买；跌破 20 日线、−6% 或 15 天离场 | 确认失败（显著为负） | 每笔超出随手进场 −0.84%（t = −10.29）；训练段 / 验证段 t −8.12 / −6.42 | [详情](reports/L12_platform_breakout.md) |
| 99 | L13 | tick-stock-panel 缩量回踩支撑：缩量回到 20 日线 ±2%、在 60 日线上方、20 日涨幅为正，次日开盘买；下穿 20 日线、−5% 或 20 天离场 | 确认失败（显著为负） | 每笔超出随手进场 −0.57%（t = −11.41）；训练段 / 验证段 t −8.03 / −8.18 | [详情](reports/L13_shrink_pullback_support.md) |

- 总览：[FAILURE_REPORT.md](FAILURE_REPORT.md)；档案：[reports/](reports/)；登记和代码在 `r12/`（引擎沿用前几轮）
- 数据约 570 MB，不随仓库转发，`py verify.py` 第一次运行时自动下载固定版本并核对 SHA-256

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/runningshark/ashare-failure-archive
cd ashare-failure-archive && git sparse-checkout set repos/ashare_tick_stock_panel_seeds_failureprove && cd repos/ashare_tick_stock_panel_seeds_failureprove
pip install numpy pandas
py verify.py
```

不构成任何投资建议。
