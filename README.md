# A股量化失败合集 / A-share Quant Failure Archive

在A股做过、跑过、最后没赚到钱的策略，在这里留一份可复现的档案。和 [量化失败合集 quant-failure-archive](https://github.com/runningshark/quant-failure-archive)（加密货币为主）是同一套做法，这里只收A股。

不写"经验总结"，只写能重跑的数字：原始声称是什么、用什么数据复核、扣完成本和样本外之后还剩多少。每一条都在**独立仓库**里，代码、数据下载脚本、验证脚本齐全，clone 下来就能自己跑一遍看我有没有骗人。（001–017、019–029 各来自一次事先登记的研究，每次研究共用一个仓库；018、027 是同一轮里待观察的，按规矩不公开。）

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
