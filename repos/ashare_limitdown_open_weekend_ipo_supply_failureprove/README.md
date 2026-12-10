# ashare_limitdown_open_weekend_ipo_supply_failureprove

**连续跌停开板抄底、跌停翘板、高价股、周末效应、新股发行抽血回避：A股第五轮的 5 条，全部失败。** 属于 [A股量化失败合集 ashare-failure-archive](https://github.com/runningshark/ashare-failure-archive)。

| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |
|---|---|---|---|---|---|
| 47 | E01 | 连续跌停开板抄底：连续至少 3 天收在跌停，第一个没收在跌停的日子收盘买，持有 10 个交易日 | 确认失败（显著为负） | 每笔超出随手进场 −4.41%（t = −7.29）；训练段 / 验证段 t −6.14 / −4.52 | [详情](reports/E01_limitdown_streak_open_buy.md) |
| 48 | E02 | 跌停翘板：开盘在跌停价、收盘撬开没收在跌停的那天收盘买，持有 5 个交易日 | 确认失败（显著为负） | 每笔超出随手进场 −3.84%（t = −12.33）；训练段 / 验证段 t −10.58 / −7.75 | [详情](reports/E02_limitdown_open_qiaoban.md) |
| 49 | E03 | 高价股：每月买原始股价最高的 10% | 确认失败（为负） | 扣成本后超出等权全市场 −5.56%/年（t = −1.48）；训练段 / 验证段 t −1.17 / −0.94 | [详情](reports/E03_high_price_stocks.md) |
| 50 | E04 | 周末效应：只在周末持有沪深300（周最后一个交易日收盘买，下周第一个交易日收盘卖） | 确认失败（为负） | 择时超额 −1.94%/年（t = −0.80）；训练段 / 验证段 t −0.60 / −0.57；平移检验 p = 0.056 | [详情](reports/E04_weekend_holding_csi300.md) |
| 51 | E05 | 新股发行抽血回避：过去 20 个交易日上市的新股只数高于过去三年的 80% 分位时，中证1000 空仓 | 确认失败（为负） | 择时超额 −0.78%/年（t = −0.23）；训练段 / 验证段 t −0.37 / 0.15；平移检验 p = 0.546 | [详情](reports/E05_ipo_supply_avoid.md) |

- 总览：[FAILURE_REPORT.md](FAILURE_REPORT.md)；档案：[reports/](reports/)；登记和代码在 `r5/`（引擎沿用前几轮）
- 数据约 570 MB，不随仓库转发，`py verify.py` 第一次运行时自动下载固定版本并核对 SHA-256

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/runningshark/ashare-failure-archive
cd ashare-failure-archive && git sparse-checkout set repos/ashare_limitdown_open_weekend_ipo_supply_failureprove && cd repos/ashare_limitdown_open_weekend_ipo_supply_failureprove
pip install numpy pandas
py verify.py
```

不构成任何投资建议。
