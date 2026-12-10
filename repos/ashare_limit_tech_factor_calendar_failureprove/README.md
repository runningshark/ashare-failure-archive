# ashare_limit_tech_factor_calendar_failureprove

**首板接力、连板接力、打板、跌停抄底、放量突破、MACD 和均线金叉、低价股、短期反转、中期动量、52 周新高、低波动、放量、沪深300 均线择时、春节红包行情、节后开门红、ETF 网格：A股第一轮的 17 条，全部失败。** 属于 [A股量化失败合集 ashare-failure-archive](https://github.com/runningshark/ashare-failure-archive)。

| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |
|---|---|---|---|---|---|
| 1 | A01 | 首板次日开盘买：今天首次收在涨停（前 5 天没有），明天开盘买、后天开盘卖 | 确认失败（显著为负） | 每笔超出随手进场 −0.95%（t = −27.29）；训练段 / 验证段 t −16.19 / −24.77 | [详情](reports/A01_limitup_first_board_next_open.md) |
| 2 | A02 | 二连板次日开盘买：今天、昨天都收在涨停（前天没有），明天开盘买、后天开盘卖 | 确认失败（显著为负） | 每笔超出随手进场 −1.37%（t = −15.27）；训练段 / 验证段 t −6.39 / −16.04 | [详情](reports/A02_limitup_two_boards_next_open.md) |
| 3 | A03 | 打板（首板，按全部成交算）：盘中碰到涨停价就按涨停价买入，明天开盘卖 | 确认失败（乐观成交也亏） | 每笔超出随手进场 −0.76%（t = −23.41）；训练段 / 验证段 t −16.03 / −18.86 | [详情](reports/A03_limitup_hit_board_optimistic.md) |
| 4 | A04 | 跌停次日抄底：今天收在跌停，明天开盘买、后天开盘卖 | 确认失败（显著为负） | 每笔超出随手进场 −3.16%（t = −13.56）；训练段 / 验证段 t −9.89 / −9.73 | [详情](reports/A04_limitdown_next_open_dip_buy.md) |
| 5 | A05 | 放量突破：收盘创 20 日新高、成交额超过前 20 天平均的 2 倍，明天开盘买，拿 5 天 | 确认失败（显著为负） | 每笔超出随手进场 −1.19%（t = −19.33）；训练段 / 验证段 t −13.57 / −13.87 | [详情](reports/A05_volume_breakout_20d_high.md) |
| 6 | A06 | MACD 金叉：DIF 上穿 DEA 第二天开盘买，下穿第二天开盘卖 | 确认失败（显著为负） | 每笔超出随手进场 −1.02%（t = −15.49）；训练段 / 验证段 t −11.19 / −11.26 | [详情](reports/A06_macd_golden_cross.md) |
| 7 | A07 | 均线金叉：5 日均线上穿 20 日均线第二天开盘买，下穿第二天开盘卖 | 确认失败（显著为负） | 每笔超出随手进场 −1.22%（t = −12.25）；训练段 / 验证段 t −9.60 / −7.90 | [详情](reports/A07_ma_5_20_golden_cross.md) |
| 8 | A08 | 低价股：每月买原始股价最低的 10% | 确认失败（验证段为负） | 扣成本后超出等权全市场 +0.77%/年（t = 0.24）；训练段 / 验证段 t 0.35 / −0.05 | [详情](reports/A08_low_price_stocks.md) |
| 9 | A09 | 短期反转：每周买过去 20 个交易日跌得最多的 10% | 确认失败（显著为负） | 扣成本后超出等权全市场 −6.98%/年（t = −2.62）；训练段 / 验证段 t −1.23 / −2.50 | [详情](reports/A09_short_term_reversal_20d.md) |
| 10 | A10 | 中期动量：每月买过去 12 个月（跳过最近 1 个月）涨得最多的 10% | 确认失败（为负） | 扣成本后超出等权全市场 −6.34%/年（t = −1.91）；训练段 / 验证段 t −1.65 / −1.16 | [详情](reports/A10_momentum_12_1.md) |
| 11 | A11 | 52 周新高：每月买收盘价离过去 250 天最高价最近的 10% | 确认失败（显著为负） | 扣成本后超出等权全市场 −7.29%/年（t = −2.08）；训练段 / 验证段 t −1.31 / −1.63 | [详情](reports/A11_near_52_week_high.md) |
| 12 | A12 | 低波动：每月买过去 60 天波动最小的 10% | 确认失败（为负） | 扣成本后超出等权全市场 −2.66%/年（t = −0.73）；训练段 / 验证段 t −0.65 / −0.35 | [详情](reports/A12_low_volatility.md) |
| 13 | A13 | 放量：每周买最近 5 天成交额 ÷ 最近 60 天成交额最大的 10% | 确认失败（显著为负） | 扣成本后超出等权全市场 −35.11%/年（t = −12.24）；训练段 / 验证段 t −8.26 / −9.25 | [详情](reports/A13_volume_surge.md) |
| 14 | A14 | 沪深300 20 日均线择时：收盘在 20 日均线上方就持有，否则空仓 | 确认失败（验证段为负） | 择时超额 +0.81%/年（t = 0.31）；训练段 / 验证段 t 0.85 / −0.73；平移检验 p = 0.220 | [详情](reports/A14_csi300_ma20_timing.md) |
| 15 | A15 | 春节红包行情：只在春节前 5 个交易日持有沪深300 | 确认失败（不显著） | 择时超额 +1.19%/年（t = 1.60）；训练段 / 验证段 t 1.79 / 0.54；平移检验 p = 0.042 | [详情](reports/A15_spring_festival_pre_holiday.md) |
| 16 | A16 | 节后开门红：长假前最后一天收盘买沪深300，节后第 3 天收盘卖 | 确认失败（验证段为负） | 择时超额 +1.47%/年（t = 1.26）；训练段 / 验证段 t 1.87 / −0.30；平移检验 p = 0.046 | [详情](reports/A16_post_holiday_opening_rally.md) |
| 17 | A17 | 沪深300 ETF 网格：底仓 50%，每涨 3% 减 10%、每跌 3% 加 10%，每年重设锚点 | 确认失败（为负） | 对沪深300 回归的超额 −1.11%/年（t = −0.64）；训练段 / 验证段 t −0.00 / −1.05 | [详情](reports/A17_csi300_etf_grid.md) |

- 总览：[FAILURE_REPORT.md](FAILURE_REPORT.md)；档案：[reports/](reports/)；登记和代码在 `r1/`
- 数据约 570 MB，不随仓库转发，`py verify.py` 第一次运行时自动下载固定版本并核对 SHA-256
- `make_reports.py` 从结果文件生成全部档案，数字不手填

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/runningshark/ashare-failure-archive
cd ashare-failure-archive && git sparse-checkout set repos/ashare_limit_tech_factor_calendar_failureprove && cd repos/ashare_limit_tech_factor_calendar_failureprove
pip install numpy pandas
py verify.py
```

不构成任何投资建议。
