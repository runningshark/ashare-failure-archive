# ashare_sequoia_legacy_screeners_failureprove

**老版 Sequoia 的 7 个收盘选股策略（放量上涨、均线多头、回踩年线、突破平台、无大幅回撤、停机坪、低 ATR 成长）：A股第十三轮，全部失败。** 属于 [A股量化失败合集 ashare-failure-archive](https://github.com/runningshark/ashare-failure-archive)。

| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |
|---|---|---|---|---|---|
| 100 | M01 | 老版 Sequoia 放量上涨：涨 2% 以上收阳、成交额 2 亿以上、量比 ≥ 2，次日开盘买，持有 5 天 | 确认失败（显著为负） | 每笔超出随手进场 −0.86%（t = −15.89）；训练段 / 验证段 t −10.07 / −13.11 | [详情](reports/M01_sequoia_legacy_volume_up.md) |
| 101 | M02 | 老版 Sequoia 均线多头：30 日均线一个月里持续上升、涨了 20% 以上，次日开盘买，持有 5 天 | 确认失败（显著为负） | 每笔超出随手进场 −0.67%（t = −7.19）；训练段 / 验证段 t −5.57 / −4.71 | [详情](reports/M02_sequoia_legacy_ma30_rising.md) |
| 102 | M03 | 老版 Sequoia 回踩年线：站上年线后冲高、缩量回踩到高点八折以下但不破年线，次日开盘买，持有 5 天 | 确认失败（显著为负） | 每笔超出随手进场 −0.68%（t = −5.08）；训练段 / 验证段 t −1.70 / −4.79 | [详情](reports/M03_sequoia_legacy_ma250_pullback.md) |
| 103 | M04 | 老版 Sequoia 突破平台：60 日均线附近横盘以后放量阳线站上 60 日线，次日开盘买，持有 5 天 | 确认失败（显著为负） | 每笔超出随手进场 −0.61%（t = −12.93）；训练段 / 验证段 t −8.90 / −10.65 | [详情](reports/M04_sequoia_legacy_platform_breakout.md) |
| 104 | M05 | 老版 Sequoia 无大幅回撤：60 天涨 60% 以上且中间没有大跌，次日开盘买，持有 5 天 | 确认失败（显著为负） | 每笔超出随手进场 −0.86%（t = −4.44）；训练段 / 验证段 t −2.59 / −3.65 | [详情](reports/M05_sequoia_legacy_no_big_drawdown.md) |
| 105 | M06 | 老版 Sequoia 停机坪：创 60 日新高的涨停后，连续 3 天在涨停价上方小阴小阳横盘，次日开盘买，持有 5 天 | 确认失败（显著为负） | 每笔超出随手进场 −0.76%（t = −3.54）；训练段 / 验证段 t −3.30 / −2.17 | [详情](reports/M06_sequoia_legacy_parking_apron.md) |
| 106 | M07 | 老版 Sequoia 低 ATR 成长：10 天里最高收盘比最低收盘高 110% 以上（不分先后），次日开盘买，持有 5 天 | 确认失败（显著为负） | 每笔超出随手进场 −4.70%（t = −4.53）；训练段 / 验证段 t −2.32 / −4.17 | [详情](reports/M07_sequoia_legacy_low_atr_growth.md) |

- 总览：[FAILURE_REPORT.md](FAILURE_REPORT.md)；档案：[reports/](reports/)；登记和代码在 `r13/`（引擎沿用前几轮）
- 数据约 570 MB，不随仓库转发，`py verify.py` 第一次运行时自动下载固定版本并核对 SHA-256

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/runningshark/ashare-failure-archive
cd ashare-failure-archive && git sparse-checkout set repos/ashare_sequoia_legacy_screeners_failureprove && cd repos/ashare_sequoia_legacy_screeners_failureprove
pip install numpy pandas
py verify.py
```

不构成任何投资建议。
