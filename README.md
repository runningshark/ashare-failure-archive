# A股量化失败合集 / A-share Quant Failure Archive

在A股做过、跑过、最后没赚到钱的策略，在这里留一份可复现的档案。和 [量化失败合集 quant-failure-archive](https://github.com/runningshark/quant-failure-archive)（加密货币为主）是同一套做法，这里只收A股。

不写"经验总结"，只写能重跑的数字：原始声称是什么、用什么数据复核、扣完成本和样本外之后还剩多少。每一条都在**独立仓库**里，代码、数据下载脚本、验证脚本齐全，clone 下来就能自己跑一遍看我有没有骗人。（每一轮是一次事先登记的研究，共用一个仓库；表里跳过的编号是同一轮里通过或待观察的，按规矩不公开。）

---

## 条目

| # | 策略 | 结论 | 关键数字 | 仓库 |
|---|------|------|----------|------|
| 001 | 首板次日开盘买：今天首次收在涨停（前 5 天没有），明天开盘买、后天开盘卖 | **确认失败（显著为负）** | 每笔超出随手进场 −0.95%（t = −27.29）；训练段 / 验证段 t −16.19 / −24.77 | [ashare_limit_tech_factor_calendar_failureprove · A01](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A01_limitup_first_board_next_open.md) |
| 002 | 二连板次日开盘买：今天、昨天都收在涨停（前天没有），明天开盘买、后天开盘卖 | **确认失败（显著为负）** | 每笔超出随手进场 −1.37%（t = −15.27）；训练段 / 验证段 t −6.39 / −16.04 | [ashare_limit_tech_factor_calendar_failureprove · A02](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A02_limitup_two_boards_next_open.md) |
| 003 | 打板（首板，按全部成交算）：盘中碰到涨停价就按涨停价买入，明天开盘卖 | **确认失败（乐观成交也亏）** | 每笔超出随手进场 −0.76%（t = −23.41）；训练段 / 验证段 t −16.03 / −18.86 | [ashare_limit_tech_factor_calendar_failureprove · A03](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A03_limitup_hit_board_optimistic.md) |
| 004 | 跌停次日抄底：今天收在跌停，明天开盘买、后天开盘卖 | **确认失败（显著为负）** | 每笔超出随手进场 −3.16%（t = −13.56）；训练段 / 验证段 t −9.89 / −9.73 | [ashare_limit_tech_factor_calendar_failureprove · A04](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A04_limitdown_next_open_dip_buy.md) |
| 005 | 放量突破：收盘创 20 日新高、成交额超过前 20 天平均的 2 倍，明天开盘买，拿 5 天 | **确认失败（显著为负）** | 每笔超出随手进场 −1.19%（t = −19.33）；训练段 / 验证段 t −13.57 / −13.87 | [ashare_limit_tech_factor_calendar_failureprove · A05](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A05_volume_breakout_20d_high.md) |
| 006 | MACD 金叉：DIF 上穿 DEA 第二天开盘买，下穿第二天开盘卖 | **确认失败（显著为负）** | 每笔超出随手进场 −1.02%（t = −15.49）；训练段 / 验证段 t −11.19 / −11.26 | [ashare_limit_tech_factor_calendar_failureprove · A06](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A06_macd_golden_cross.md) |
| 007 | 均线金叉：5 日均线上穿 20 日均线第二天开盘买，下穿第二天开盘卖 | **确认失败（显著为负）** | 每笔超出随手进场 −1.22%（t = −12.25）；训练段 / 验证段 t −9.60 / −7.90 | [ashare_limit_tech_factor_calendar_failureprove · A07](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A07_ma_5_20_golden_cross.md) |
| 008 | 低价股：每月买原始股价最低的 10% | **确认失败（验证段为负）** | 扣成本后超出等权全市场 +0.77%/年（t = 0.24）；训练段 / 验证段 t 0.35 / −0.05 | [ashare_limit_tech_factor_calendar_failureprove · A08](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A08_low_price_stocks.md) |
| 009 | 短期反转：每周买过去 20 个交易日跌得最多的 10% | **确认失败（显著为负）** | 扣成本后超出等权全市场 −6.98%/年（t = −2.62）；训练段 / 验证段 t −1.23 / −2.50 | [ashare_limit_tech_factor_calendar_failureprove · A09](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A09_short_term_reversal_20d.md) |
| 010 | 中期动量：每月买过去 12 个月（跳过最近 1 个月）涨得最多的 10% | **确认失败（为负）** | 扣成本后超出等权全市场 −6.34%/年（t = −1.91）；训练段 / 验证段 t −1.65 / −1.16 | [ashare_limit_tech_factor_calendar_failureprove · A10](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A10_momentum_12_1.md) |
| 011 | 52 周新高：每月买收盘价离过去 250 天最高价最近的 10% | **确认失败（显著为负）** | 扣成本后超出等权全市场 −7.29%/年（t = −2.08）；训练段 / 验证段 t −1.31 / −1.63 | [ashare_limit_tech_factor_calendar_failureprove · A11](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A11_near_52_week_high.md) |
| 012 | 低波动：每月买过去 60 天波动最小的 10% | **确认失败（为负）** | 扣成本后超出等权全市场 −2.66%/年（t = −0.73）；训练段 / 验证段 t −0.65 / −0.35 | [ashare_limit_tech_factor_calendar_failureprove · A12](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A12_low_volatility.md) |
| 013 | 放量：每周买最近 5 天成交额 ÷ 最近 60 天成交额最大的 10% | **确认失败（显著为负）** | 扣成本后超出等权全市场 −35.11%/年（t = −12.24）；训练段 / 验证段 t −8.26 / −9.25 | [ashare_limit_tech_factor_calendar_failureprove · A13](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A13_volume_surge.md) |
| 014 | 沪深300 20 日均线择时：收盘在 20 日均线上方就持有，否则空仓 | **确认失败（验证段为负）** | 择时超额 +0.81%/年（t = 0.31）；训练段 / 验证段 t 0.85 / −0.73；平移检验 p = 0.220 | [ashare_limit_tech_factor_calendar_failureprove · A14](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A14_csi300_ma20_timing.md) |
| 015 | 春节红包行情：只在春节前 5 个交易日持有沪深300 | **确认失败（不显著）** | 择时超额 +1.19%/年（t = 1.60）；训练段 / 验证段 t 1.79 / 0.54；平移检验 p = 0.042 | [ashare_limit_tech_factor_calendar_failureprove · A15](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A15_spring_festival_pre_holiday.md) |
| 016 | 节后开门红：长假前最后一天收盘买沪深300，节后第 3 天收盘卖 | **确认失败（验证段为负）** | 择时超额 +1.47%/年（t = 1.26）；训练段 / 验证段 t 1.87 / −0.30；平移检验 p = 0.046 | [ashare_limit_tech_factor_calendar_failureprove · A16](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A16_post_holiday_opening_rally.md) |
| 017 | 沪深300 ETF 网格：底仓 50%，每涨 3% 减 10%、每跌 3% 加 10%，每年重设锚点 | **确认失败（为负）** | 对沪深300 回归的超额 −1.11%/年（t = −0.64）；训练段 / 验证段 t −0.00 / −1.05 | [ashare_limit_tech_factor_calendar_failureprove · A17](https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove/blob/master/reports/A17_csi300_etf_grid.md) |
| 019 | 中证500 调入抢跑：生效前一天（指数基金调仓日）之前第 8 个交易日收盘买调入股，调仓日收盘卖 | **确认失败（不显著）** | 每笔超出随手进场 +0.75%（t = 1.67）；训练段 / 验证段 t 0.09 / 2.86 | [ashare_index_split_lockup_resume_failureprove · B02](https://github.com/runningshark/ashare_index_split_lockup_resume_failureprove/blob/master/reports/B02_csi500_inclusion_front_run.md) |
| 020 | 中证1000 调入抢跑：同上，换成中证1000（2015 年 12 月起） | **确认失败（不显著）** | 每笔超出随手进场 +0.62%（t = 0.95）；训练段 / 验证段 t −1.05 / 2.93 | [ashare_index_split_lockup_resume_failureprove · B03](https://github.com/runningshark/ashare_index_split_lockup_resume_failureprove/blob/master/reports/B03_csi1000_inclusion_front_run.md) |
| 021 | 调出股反弹：沪深300、中证500、中证1000 的调出股，指数基金调仓日收盘买，持有 20 个交易日 | **确认失败（显著为负）** | 每笔超出随手进场 −0.78%（t = −4.20）；训练段 / 验证段 t −2.44 / −1.28 | [ashare_index_split_lockup_resume_failureprove · B04](https://github.com/runningshark/ashare_index_split_lockup_resume_failureprove/blob/master/reports/B04_index_deletion_rebound.md) |
| 022 | 高送转抢权：每 10 股送转 3 股以上，除权日之前第 3 个交易日收盘买，股权登记日收盘卖 | **确认失败（为负）** | 每笔超出随手进场 −0.02%（t = −0.23）；训练段 / 验证段 t −0.39 / 0.16 | [ashare_index_split_lockup_resume_failureprove · B05](https://github.com/runningshark/ashare_index_split_lockup_resume_failureprove/blob/master/reports/B05_high_stock_dividend_pre_exright.md) |
| 023 | 高送转填权：除权日收盘买，持有 20 个交易日 | **确认失败（显著为负）** | 每笔超出随手进场 −1.61%（t = −4.22）；训练段 / 验证段 t −5.40 / 0.38 | [ashare_index_split_lockup_resume_failureprove · B06](https://github.com/runningshark/ashare_index_split_lockup_resume_failureprove/blob/master/reports/B06_high_stock_dividend_post_exright.md) |
| 024 | IPO 满 1 年解禁后接：上市满 365 天后的第一个交易日之后第 5 天收盘买，持有 20 个交易日 | **确认失败（显著为负）** | 每笔超出随手进场 −0.75%（t = −3.06）；训练段 / 验证段 t −1.97 / −2.34 | [ashare_index_split_lockup_resume_failureprove · B07](https://github.com/runningshark/ashare_index_split_lockup_resume_failureprove/blob/master/reports/B07_ipo_one_year_lockup_after.md) |
| 025 | IPO 满 3 年解禁后接：同上，换成满 1095 天（控股股东的锁定期） | **确认失败（不显著）** | 每笔超出随手进场 +0.28%（t = 0.90）；训练段 / 验证段 t −1.09 / 1.71 | [ashare_index_split_lockup_resume_failureprove · B08](https://github.com/runningshark/ashare_index_split_lockup_resume_failureprove/blob/master/reports/B08_ipo_three_year_lockup_after.md) |
| 026 | 长期停牌复牌：连续停牌至少 20 个交易日，复牌当天收盘买，持有 10 个交易日 | **确认失败（显著为负）** | 每笔超出随手进场 −9.02%（t = −8.89）；训练段 / 验证段 t −9.64 / −3.04 | [ashare_index_split_lockup_resume_failureprove · B09](https://github.com/runningshark/ashare_index_split_lockup_resume_failureprove/blob/master/reports/B09_long_suspension_resumption.md) |
| 028 | 季末回避：一直持有沪深300，只在 3、6、9、12 月的最后 5 个交易日空仓 | **确认失败（为负）** | 择时超额 −2.01%/年（t = −1.19）；训练段 / 验证段 t 0.19 / −1.84；平移检验 p = 0.888 | [ashare_index_split_lockup_resume_failureprove · B11](https://github.com/runningshark/ashare_index_split_lockup_resume_failureprove/blob/master/reports/B11_quarter_end_avoidance.md) |
| 029 | 指数调样前回避：一直持有沪深300，只在每次调样生效前一天之前的 5 个交易日空仓 | **确认失败（为负）** | 择时超额 −0.11%/年（t = −0.12）；训练段 / 验证段 t 0.10 / −0.44；平移检验 p = 0.456 | [ashare_index_split_lockup_resume_failureprove · B12](https://github.com/runningshark/ashare_index_split_lockup_resume_failureprove/blob/master/reports/B12_pre_index_review_avoidance.md) |
| 030 | 次新股开板买入：新股上市后连续至少 3 个涨停，第一个没封住涨停的日子（开板日）收盘买，持有 20 个交易日 | **确认失败（显著为负）** | 每笔超出随手进场 −8.64%（t = −6.94）；训练段 / 验证段 t −3.70 / −8.97 | [ashare_ipo_dividend_expiry_season_failureprove · C01](https://github.com/runningshark/ashare_ipo_dividend_expiry_season_failureprove/blob/master/reports/C01_ipo_open_board_buy.md) |
| 031 | 注册制新股首日收盘买：科创板、2020-08-24 以后的创业板新股，上市当天收盘买，持有 20 个交易日 | **确认失败（显著为负）** | 每笔超出随手进场 −11.62%（t = −8.52）；训练段 / 验证段 t nan / −8.52 | [ashare_ipo_dividend_expiry_season_failureprove · C02](https://github.com/runningshark/ashare_ipo_dividend_expiry_season_failureprove/blob/master/reports/C02_registration_ipo_day1_buy.md) |
| 032 | 注册制新股第 5 天收盘买：同上，上市第 5 个交易日（最后一个不设涨跌幅的日子）收盘买，持有 20 个交易日 | **确认失败（显著为负）** | 每笔超出随手进场 −3.81%（t = −2.99）；训练段 / 验证段 t nan / −2.99 | [ashare_ipo_dividend_expiry_season_failureprove · C03](https://github.com/runningshark/ashare_ipo_dividend_expiry_season_failureprove/blob/master/reports/C03_registration_ipo_day5_buy.md) |
| 033 | 除息后买入：股息率 3%–20% 的现金分红，除息日收盘买，持有 20 个交易日 | **确认失败（显著为负）** | 每笔超出随手进场 −0.91%（t = −2.79）；训练段 / 验证段 t −2.24 / −1.69 | [ashare_ipo_dividend_expiry_season_failureprove · C04](https://github.com/runningshark/ashare_ipo_dividend_expiry_season_failureprove/blob/master/reports/C04_post_ex_dividend_buy.md) |
| 035 | 期指交割周回避：一直持有沪深300，只在每月第三个星期五所在的那一周空仓 | **确认失败（不显著）** | 择时超额 +2.40%/年（t = 1.17）；训练段 / 验证段 t 0.64 / 1.12；平移检验 p = 0.090 | [ashare_ipo_dividend_expiry_season_failureprove · C06](https://github.com/runningshark/ashare_ipo_dividend_expiry_season_failureprove/blob/master/reports/C06_index_futures_expiry_week_avoid.md) |
| 036 | 1 月小盘：只在 1 月持有中证1000，其余时间空仓 | **确认失败（为负）** | 择时超额 −3.80%/年（t = −1.69）；训练段 / 验证段 t −1.15 / −1.27；平移检验 p = 0.989 | [ashare_ipo_dividend_expiry_season_failureprove · C07](https://github.com/runningshark/ashare_ipo_dividend_expiry_season_failureprove/blob/master/reports/C07_january_small_cap.md) |
| 037 | 4 月回避小盘：一直持有中证1000，只在 4 月（年报季）空仓 | **确认失败（不显著）** | 择时超额 +1.07%/年（t = 0.58）；训练段 / 验证段 t 0.23 / 0.64；平移检验 p = 0.283 | [ashare_ipo_dividend_expiry_season_failureprove · C08](https://github.com/runningshark/ashare_ipo_dividend_expiry_season_failureprove/blob/master/reports/C08_april_small_cap_avoid.md) |
| 038 | 跨年行情：只在每年 12 月最后 10 个交易日持有中证1000 | **确认失败（为负）** | 择时超额 −1.49%/年（t = −1.50）；训练段 / 验证段 t −1.56 / −0.32；平移检验 p = 0.845 | [ashare_ipo_dividend_expiry_season_failureprove · C09](https://github.com/runningshark/ashare_ipo_dividend_expiry_season_failureprove/blob/master/reports/C09_year_end_rally.md) |
| 039 | 跌破 1 元：收盘价第一次跌到 1 元以下的那天收盘买，持有 20 个交易日 | **确认失败（显著为负）** | 每笔超出随手进场 −16.04%（t = −4.93）；训练段 / 验证段 t −1.19 / −4.89 | [ashare_delist_liquidity_panic_overnight_failureprove · D01](https://github.com/runningshark/ashare_delist_liquidity_panic_overnight_failureprove/blob/master/reports/D01_below_one_yuan_first.md) |
| 040 | 博保壳：收盘价连续第 10 个交易日低于 1 元的那天收盘买，持有 20 个交易日 | **确认失败（显著为负）** | 每笔超出随手进场 −17.21%（t = −5.54）；训练段 / 验证段 t nan / −5.42 | [ashare_delist_liquidity_panic_overnight_failureprove · D02](https://github.com/runningshark/ashare_delist_liquidity_panic_overnight_failureprove/blob/master/reports/D02_below_one_yuan_10days.md) |
| 043 | 千股跌停次日抄底：股票池里收在跌停的比例 ≥ 5% 的那天收盘买中证1000，持有 5 个交易日 | **确认失败（不显著）** | 择时超额 +2.87%/年（t = 0.90）；训练段 / 验证段 t 0.01 / 2.08；平移检验 p = 0.030 | [ashare_delist_liquidity_panic_overnight_failureprove · D05](https://github.com/runningshark/ashare_delist_liquidity_panic_overnight_failureprove/blob/master/reports/D05_panic_limit_down_buy_index.md) |
| 044 | 只拿隔夜：每天收盘买沪深300、第二天开盘卖 | **确认失败（显著为负）** | 扣成本后对沪深300 回归的超额 −40.76%/年（t = −18.53）；训练段 / 验证段 t −15.55 / −11.19 | [ashare_delist_liquidity_panic_overnight_failureprove · D06](https://github.com/runningshark/ashare_delist_liquidity_panic_overnight_failureprove/blob/master/reports/D06_overnight_only_csi300.md) |
| 045 | 情绪高潮回避：一直持有中证1000，收在涨停的比例 ≥ 5% 的那天收盘卖出，空仓 5 个交易日 | **确认失败（为负）** | 择时超额 −0.27%/年（t = −0.08）；训练段 / 验证段 t 0.18 / −1.34；平移检验 p = 0.524 | [ashare_delist_liquidity_panic_overnight_failureprove · D07](https://github.com/runningshark/ashare_delist_liquidity_panic_overnight_failureprove/blob/master/reports/D07_euphoria_avoid.md) |
| 046 | 千股跌停回避：一直持有中证1000，收在跌停的比例 ≥ 5% 的那天收盘卖出，空仓 5 个交易日 | **确认失败（为负）** | 择时超额 −3.31%/年（t = −1.03）；训练段 / 验证段 t −0.12 / −2.15；平移检验 p = 0.970 | [ashare_delist_liquidity_panic_overnight_failureprove · D08](https://github.com/runningshark/ashare_delist_liquidity_panic_overnight_failureprove/blob/master/reports/D08_panic_avoid.md) |
| 047 | 连续跌停开板抄底：连续至少 3 天收在跌停，第一个没收在跌停的日子收盘买，持有 10 个交易日 | **确认失败（显著为负）** | 每笔超出随手进场 −4.41%（t = −7.29）；训练段 / 验证段 t −6.14 / −4.52 | [ashare_limitdown_open_weekend_ipo_supply_failureprove · E01](https://github.com/runningshark/ashare_limitdown_open_weekend_ipo_supply_failureprove/blob/master/reports/E01_limitdown_streak_open_buy.md) |
| 048 | 跌停翘板：开盘在跌停价、收盘撬开没收在跌停的那天收盘买，持有 5 个交易日 | **确认失败（显著为负）** | 每笔超出随手进场 −3.84%（t = −12.33）；训练段 / 验证段 t −10.58 / −7.75 | [ashare_limitdown_open_weekend_ipo_supply_failureprove · E02](https://github.com/runningshark/ashare_limitdown_open_weekend_ipo_supply_failureprove/blob/master/reports/E02_limitdown_open_qiaoban.md) |
| 049 | 高价股：每月买原始股价最高的 10% | **确认失败（为负）** | 扣成本后超出等权全市场 −5.56%/年（t = −1.48）；训练段 / 验证段 t −1.17 / −0.94 | [ashare_limitdown_open_weekend_ipo_supply_failureprove · E03](https://github.com/runningshark/ashare_limitdown_open_weekend_ipo_supply_failureprove/blob/master/reports/E03_high_price_stocks.md) |
| 050 | 周末效应：只在周末持有沪深300（周最后一个交易日收盘买，下周第一个交易日收盘卖） | **确认失败（为负）** | 择时超额 −1.94%/年（t = −0.80）；训练段 / 验证段 t −0.60 / −0.57；平移检验 p = 0.056 | [ashare_limitdown_open_weekend_ipo_supply_failureprove · E04](https://github.com/runningshark/ashare_limitdown_open_weekend_ipo_supply_failureprove/blob/master/reports/E04_weekend_holding_csi300.md) |
| 051 | 新股发行抽血回避：过去 20 个交易日上市的新股只数高于过去三年的 80% 分位时，中证1000 空仓 | **确认失败（为负）** | 择时超额 −0.78%/年（t = −0.23）；训练段 / 验证段 t −0.37 / 0.15；平移检验 p = 0.546 | [ashare_limitdown_open_weekend_ipo_supply_failureprove · E05](https://github.com/runningshark/ashare_limitdown_open_weekend_ipo_supply_failureprove/blob/master/reports/E05_ipo_supply_avoid.md) |
| 052 | 两会行情：只在每年 3 月 1 日到 3 月 15 日持有沪深300 | **确认失败（为负）** | 择时超额 −1.40%/年（t = −1.28）；训练段 / 验证段 t −0.40 / −1.34；平移检验 p = 0.886 | [ashare_npc_st_20cm_newlow_failureprove · F01](https://github.com/runningshark/ashare_npc_st_20cm_newlow_failureprove/blob/master/reports/F01_npc_session_rally.md) |
| 053 | ST 博重组：每月买入全部“推断的 ST 股”（过去 60 天至少 2 天收在 5% 涨跌停、没有一天超过 5.5%） | **确认失败（为负）** | 扣成本后超出等权全市场 −2.29%/年（t = −0.62）；训练段 / 验证段 t 0.08 / −0.86 | [ashare_npc_st_20cm_newlow_failureprove · F02](https://github.com/runningshark/ashare_npc_st_20cm_newlow_failureprove/blob/master/reports/F02_inferred_st_basket.md) |
| 054 | 20cm 首板次日开盘买：创业板（2020-08-24 起）、科创板今天首次收在 20% 涨停，明天开盘买、后天开盘卖 | **确认失败（显著为负）** | 每笔超出随手进场 −0.94%（t = −7.31）；训练段 / 验证段 t nan / −7.31 | [ashare_npc_st_20cm_newlow_failureprove · F03](https://github.com/runningshark/ashare_npc_st_20cm_newlow_failureprove/blob/master/reports/F03_chinext_star_first_board_20cm.md) |
| 055 | 创新低比例抄底：股票池里创一年新低的股票占比 ≥ 20% 的那天收盘买中证1000，持有 20 个交易日 | **确认失败（不显著）** | 择时超额 +1.40%/年（t = 0.47）；训练段 / 验证段 t 0.18 / 0.49；平移检验 p = 0.300 | [ashare_npc_st_20cm_newlow_failureprove · F04](https://github.com/runningshark/ashare_npc_st_20cm_newlow_failureprove/blob/master/reports/F04_new_low_capitulation_buy.md) |
| 056 | 注册制 6 个月解禁后接：科创板、创业板注册制新股上市满 6 个月后第 5 个交易日收盘买，持有 20 个交易日 | **确认失败（为负）** | 每笔超出随手进场 −0.29%（t = −0.41）；训练段 / 验证段 t nan / −0.41 | [ashare_reg_lockup_abnormal_options_newyear_failureprove · G01](https://github.com/runningshark/ashare_reg_lockup_abnormal_options_newyear_failureprove/blob/master/reports/G01_registration_ipo_6m_lockup_after.md) |
| 057 | 严重异动追涨：收盘价第一次涨到 10 个交易日前的 2 倍以上那天收盘买，持有 10 个交易日 | **确认失败（显著为负）** | 每笔超出随手进场 −4.40%（t = −3.29）；训练段 / 验证段 t −0.51 / −3.34 | [ashare_reg_lockup_abnormal_options_newyear_failureprove · G02](https://github.com/runningshark/ashare_reg_lockup_abnormal_options_newyear_failureprove/blob/master/reports/G02_severe_abnormal_chase.md) |
| 058 | 期权到期周回避：2015 年上证50ETF 期权上市以后，一直持有沪深300，只在每月第四个星期三所在的那一周空仓 | **确认失败（不显著）** | 择时超额 +0.53%/年（t = 0.30）；训练段 / 验证段 t 0.40 / 0.21；平移检验 p = 0.286 | [ashare_reg_lockup_abnormal_options_newyear_failureprove · G03](https://github.com/runningshark/ashare_reg_lockup_abnormal_options_newyear_failureprove/blob/master/reports/G03_options_expiry_week_avoid.md) |
| 059 | 新年第一周：只在每年前 5 个交易日持有沪深300 | **确认失败（为负）** | 择时超额 −0.34%/年（t = −0.37）；训练段 / 验证段 t −0.58 / 0.21；平移检验 p = 0.617 | [ashare_reg_lockup_abnormal_options_newyear_failureprove · G04](https://github.com/runningshark/ashare_reg_lockup_abnormal_options_newyear_failureprove/blob/master/reports/G04_new_year_first_week.md) |
| 060 | 龙虎榜条件追涨：振幅 ≥ 15%、涨幅 ≥ 7% 但没封涨停，明天开盘买，后第 3 个交易日开盘卖 | **确认失败（显著为负）** | 每笔超出随手进场 −1.07%（t = −6.49）；训练段 / 验证段 t −4.43 / −5.15 | [ashare_reg_lockup_abnormal_options_newyear_failureprove · G05](https://github.com/runningshark/ashare_reg_lockup_abnormal_options_newyear_failureprove/blob/master/reports/G05_lhb_condition_chase.md) |
| 061 | Sequoia-X 海龟突破：收盘突破前 20 日最高价、成交额过亿、收阳且收涨，次日开盘买，持有 5 天 | **确认失败（显著为负）** | 每笔超出随手进场 −1.40%（t = −18.39）；训练段 / 验证段 t −12.64 / −13.71 | [ashare_sequoia_x_screeners_failureprove · H01](https://github.com/runningshark/ashare_sequoia_x_screeners_failureprove/blob/master/reports/H01_sequoia_turtle_breakout.md) |
| 062 | Sequoia-X 均线放量：5 日均线上穿 20 日均线、当天放量 1.5 倍，次日开盘买，持有 5 天 | **确认失败（显著为负）** | 每笔超出随手进场 −0.91%（t = −15.40）；训练段 / 验证段 t −11.50 / −10.48 | [ashare_sequoia_x_screeners_failureprove · H02](https://github.com/runningshark/ashare_sequoia_x_screeners_failureprove/blob/master/reports/H02_sequoia_ma_volume.md) |
| 063 | Sequoia-X 高窄旗形：40 天涨 60% 以上、最近 10 天振幅 15% 以内、缩量，次日开盘买，持有 5 天 | **确认失败（为负）** | 每笔超出随手进场 −0.23%（t = −1.32）；训练段 / 验证段 t −0.85 / −1.02 | [ashare_sequoia_x_screeners_failureprove · H03](https://github.com/runningshark/ashare_sequoia_x_screeners_failureprove/blob/master/reports/H03_sequoia_high_tight_flag.md) |
| 064 | Sequoia-X 涨停洗盘：昨天涨停、今天放量收阴但最低价不破昨收，次日开盘买，持有 5 天 | **确认失败（显著为负）** | 每笔超出随手进场 −1.30%（t = −8.00）；训练段 / 验证段 t −8.44 / −4.05 | [ashare_sequoia_x_screeners_failureprove · H04](https://github.com/runningshark/ashare_sequoia_x_screeners_failureprove/blob/master/reports/H04_sequoia_limit_up_shakeout.md) |
| 065 | Sequoia-X 上升趋势跌停：20 日均线在 60 日均线之上、今天放量跌停，次日开盘买，持有 5 天 | **确认失败（显著为负）** | 每笔超出随手进场 −2.45%（t = −13.74）；训练段 / 验证段 t −5.49 / −12.93 | [ashare_sequoia_x_screeners_failureprove · H05](https://github.com/runningshark/ashare_sequoia_x_screeners_failureprove/blob/master/reports/H05_sequoia_uptrend_limit_down.md) |
| 066 | Sequoia-X RPS 突破：120 日涨幅排名前 10%、收盘在 120 日最高价的 90% 以上，次日开盘买，持有 5 天 | **确认失败（显著为负）** | 每笔超出随手进场 −0.81%（t = −8.85）；训练段 / 验证段 t −7.18 / −5.48 | [ashare_sequoia_x_screeners_failureprove · H06](https://github.com/runningshark/ashare_sequoia_x_screeners_failureprove/blob/master/reports/H06_sequoia_rps_breakout.md) |
| 069 | RSRS 右偏标准分：沪深300 最高价对最低价 16 天回归的斜率，300 天标准分 × R² × 斜率，> 0.7 买、< −0.7 卖 | **确认失败（验证段为负）** | 择时超额 +9.25%/年（t = 3.53）；训练段 / 验证段 t 4.63 / −0.26；平移检验 p = 0.000 | [ashare_quantsplaybook_timing_failureprove · I03](https://github.com/runningshark/ashare_quantsplaybook_timing_failureprove/blob/master/reports/I03_rsrs_right_skewed_zscore.md) |
| 071 | LLT 低延迟趋势线（d = 60）：沪深300 的 LLT 今天高于昨天就持有，否则空仓 | **确认失败（不显著）** | 择时超额 +3.83%/年（t = 1.49）；训练段 / 验证段 t 1.51 / 0.35；平移检验 p = 0.037 | [ashare_quantsplaybook_timing_failureprove · I05](https://github.com/runningshark/ashare_quantsplaybook_timing_failureprove/blob/master/reports/I05_llt_low_lag_trendline.md) |
| 072 | 指数高阶矩：沪深300 20 天五阶矩的指数平滑（每 90 天按过去表现选平滑系数），上升就持有 | **确认失败（验证段为负）** | 择时超额 +4.17%/年（t = 1.61）；训练段 / 验证段 t 2.04 / −0.18；平移检验 p = 0.023 | [ashare_quantsplaybook_timing_failureprove · I06](https://github.com/runningshark/ashare_quantsplaybook_timing_failureprove/blob/master/reports/I06_index_higher_moment.md) |
| 073 | 鳄鱼线：沪深300 中价的 5、8、13 日平滑均线分别右移 3、5、8 天，嘴唇 > 牙齿 > 下颚时持有 | **确认失败（不显著）** | 择时超额 +1.89%/年（t = 0.74）；训练段 / 验证段 t 0.81 / 0.09；平移检验 p = 0.185 | [ashare_quantsplaybook_timing_failureprove · I07](https://github.com/runningshark/ashare_quantsplaybook_timing_failureprove/blob/master/reports/I07_williams_alligator.md) |
| 074 | 扩散指标：沪深300 成分股站上 160 日均线的比例，150 日均线做快线、再 25 日均线做慢线，快线在上持有 | **确认失败（不显著）** | 择时超额 +5.07%/年（t = 1.96）；训练段 / 验证段 t 0.92 / 1.93；平移检验 p = 0.067 | [ashare_quantsplaybook_timing2_failureprove · J01](https://github.com/runningshark/ashare_quantsplaybook_timing2_failureprove/blob/master/reports/J01_diffusion_index_ma160.md) |
| 075 | 净新高占比反转：沪深300 成分股（新高数 − 新低数）÷ 总数从 −20% 以下回升那天的下一天收盘买，止损、最多持有 30 天 | **确认失败（为负）** | 择时超额 −1.11%/年（t = −0.67）；训练段 / 验证段 t −1.00 / 0.27；平移检验 p = 0.652 | [ashare_quantsplaybook_timing2_failureprove · J02](https://github.com/runningshark/ashare_quantsplaybook_timing2_failureprove/blob/master/reports/J02_net_new_high_reversal.md) |
| 076 | ICU 均线：最近 5 天收盘价的重复中位数回归线，收盘上穿买、下穿卖 | **确认失败（为负）** | 择时超额 −3.61%/年（t = −1.55）；训练段 / 验证段 t −0.24 / −2.44；平移检验 p = 0.270 | [ashare_quantsplaybook_timing2_failureprove · J03](https://github.com/runningshark/ashare_quantsplaybook_timing2_failureprove/blob/master/reports/J03_icu_moving_average.md) |
| 078 | 价量共振：沪深300 50 日均价 3 天变化 × 5 日均量 ÷ 100 日均量，按多空市场用 1.125 或 1.275 的阈值 | **确认失败（不显著）** | 择时超额 +4.24%/年（t = 1.78）；训练段 / 验证段 t 1.49 / 0.86；平移检验 p = 0.015 | [ashare_quantsplaybook_timing2_failureprove · J05](https://github.com/runningshark/ashare_quantsplaybook_timing2_failureprove/blob/master/reports/J05_price_volume_resonance.md) |
| 079 | 上影线波动：标准化上影线的 20 日标准差，每月买最低的 10% | **确认失败（显著为负）** | 扣成本后超出等权全市场 −3.29%/年（t = −2.13）；训练段 / 验证段 t −1.55 / −1.56 | [ashare_quantsplaybook_factors_failureprove · K01](https://github.com/runningshark/ashare_quantsplaybook_factors_failureprove/blob/master/reports/K01_upper_shadow_std.md) |
| 080 | 理想振幅：过去 20 天高价日的平均振幅减低价日的平均振幅，每月买最低的 10% | **确认失败（不显著）** | 扣成本后超出等权全市场 +1.49%/年（t = 0.81）；训练段 / 验证段 t 0.76 / 0.38 | [ashare_quantsplaybook_factors_failureprove · K02](https://github.com/runningshark/ashare_quantsplaybook_factors_failureprove/blob/master/reports/K02_ideal_amplitude.md) |
| 081 | 凸显性 STR：凸显理论权重和日收益的协方差，每月买最低的 10% | **确认失败（验证段为负）** | 扣成本后超出等权全市场 +0.20%/年（t = 0.11）；训练段 / 验证段 t 0.65 / −0.51 | [ashare_quantsplaybook_factors_failureprove · K03](https://github.com/runningshark/ashare_quantsplaybook_factors_failureprove/blob/master/reports/K03_salience_str.md) |
| 082 | 低振幅动量：过去 120 天振幅最低的一半日子的收益相加，每月买最高的 10% | **确认失败（为负）** | 扣成本后超出等权全市场 −0.64%/年（t = −0.30）；训练段 / 验证段 t 0.49 / −1.08 | [ashare_quantsplaybook_factors_failureprove · K04](https://github.com/runningshark/ashare_quantsplaybook_factors_failureprove/blob/master/reports/K04_low_amplitude_momentum.md) |
| 083 | 价量双收敛：价格均线和成交量均线越收敛越好，每月买最高的 10% | **确认失败（为负）** | 扣成本后超出等权全市场 −2.48%/年（t = −0.90）；训练段 / 验证段 t −0.84 / −0.38 | [ashare_quantsplaybook_factors_failureprove · K05](https://github.com/runningshark/ashare_quantsplaybook_factors_failureprove/blob/master/reports/K05_price_volume_convergence.md) |
| 084 | 特质波动率：过去 20 天个股对市场回归的残差波动，每月买最低的 10% | **确认失败（不显著）** | 扣成本后超出等权全市场 +1.36%/年（t = 0.61）；训练段 / 验证段 t 0.69 / 0.14 | [ashare_quantsplaybook_factors_failureprove · K06](https://github.com/runningshark/ashare_quantsplaybook_factors_failureprove/blob/master/reports/K06_idiosyncratic_volatility.md) |
| 085 | 高质量动量：60 日涨跌幅 ÷ 60 日波动，每月买最高的 10% | **确认失败（显著为负）** | 扣成本后超出等权全市场 −13.44%/年（t = −3.84）；训练段 / 验证段 t −3.11 / −2.38 | [ashare_quantsplaybook_factors_failureprove · K07](https://github.com/runningshark/ashare_quantsplaybook_factors_failureprove/blob/master/reports/K07_risk_adjusted_momentum.md) |
| 086 | 日频价量相关：过去 20 天收盘价和成交量的相关系数，每月买最低的 10% | **确认失败（不显著）** | 扣成本后超出等权全市场 +0.83%/年（t = 0.39）；训练段 / 验证段 t 0.10 / 0.55 | [ashare_quantsplaybook_factors_failureprove · K08](https://github.com/runningshark/ashare_quantsplaybook_factors_failureprove/blob/master/reports/K08_daily_price_volume_corr.md) |

---

## A股特有的复核要求

和加密货币不一样的地方，每条都必须处理：

1. **T+1。** 今天买的明天才能卖，不能用当天的收盘价反手。
2. **涨跌停。** 开盘涨停的买不进，开盘跌停或停牌的卖不出、顺延。涨跌幅按板块和日期（主板 10%，创业板 2020-08-24 起 20%，科创板 20%）。
3. **印花税。** 卖出单边收，2023-08-28 起 0.05%，之前 0.10%。加上佣金和滑点，一个来回约 0.3%。
4. **退市股票。** 股票池必须包含已经退市的，不然低价股、跌停抄底这类规则会被幸存者偏差美化。
5. **融券难。** 默认只做多；多空的结果只能当参考，不能当成散户拿得到的收益。

## 入库规则

1. **必须有代码和数据。** 只贴结论的文章不收。
2. **必须做样本外 / 扣成本。** 全区间最优参数的回测不叫证据。
3. **必须给复现命令。** 别人 clone 下来跑不通的，视为没做过。
4. **不删原始档案。** 失败也要保留原始参数和输出，方便日后确认"不是当时手滑"。
5. **不美化。** 亏就是亏，回撤 99% 就写 99%。

## 判定标准

一条策略被记成"失败"，满足任一即可：

- 样本外收益为负，或扣掉佣金、印花税、滑点后不显著；
- 收益来自单边 beta（大盘涨）或小盘暴露，而不是信号本身；
- 参数稍一扰动就翻负（过拟合）；
- 按 A股的真实限制（T+1、涨跌停买不进卖不出）算以后消失；
- 加到现成策略上的指标或过滤条件，和"不加"对照后没有改善（记为"指标无效"）；
- 没有亏损，但收益已衰减到不值得占用资金和承担尾部风险（记为"收益衰减"）。

通过和待观察的不公开。

## 为什么公开

因为失败样本比成功样本稀有。成功案例永远有幸存者偏差，而"这条路我走过，是死的"至少能省掉别人的三个月。

## 相关

- [quant-failure-archive](https://github.com/runningshark/quant-failure-archive) —— 加密货币、美股为主的失败合集
- 条目模板：[_template.md](_template.md)

不构成任何投资建议。
