# ashare_index_split_lockup_resume_failureprove

**指数调入抢跑（中证500、中证1000）、调出股反弹、高送转抢权和填权、IPO 1 年和 3 年解禁后接、长期停牌复牌、季末回避、调样前回避：A股第二轮的 10 条失败。** 属于 [A股量化失败合集 ashare-failure-archive](https://github.com/runningshark/ashare-failure-archive)。

同一轮的 B01、B10 是“待观察”，按合集的规矩不公开。这一轮的方向都是“有人被迫交易”：指数基金调仓、限售股解禁、除权、复牌。

| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |
|---|---|---|---|---|---|
| 19 | B02 | 中证500 调入抢跑：生效前一天（指数基金调仓日）之前第 8 个交易日收盘买调入股，调仓日收盘卖 | 确认失败（不显著） | 每笔超出随手进场 +0.75%（t = 1.67）；训练段 / 验证段 t 0.09 / 2.86 | [详情](reports/B02_csi500_inclusion_front_run.md) |
| 20 | B03 | 中证1000 调入抢跑：同上，换成中证1000（2015 年 12 月起） | 确认失败（不显著） | 每笔超出随手进场 +0.62%（t = 0.95）；训练段 / 验证段 t −1.05 / 2.93 | [详情](reports/B03_csi1000_inclusion_front_run.md) |
| 21 | B04 | 调出股反弹：沪深300、中证500、中证1000 的调出股，指数基金调仓日收盘买，持有 20 个交易日 | 确认失败（显著为负） | 每笔超出随手进场 −0.78%（t = −4.20）；训练段 / 验证段 t −2.44 / −1.28 | [详情](reports/B04_index_deletion_rebound.md) |
| 22 | B05 | 高送转抢权：每 10 股送转 3 股以上，除权日之前第 3 个交易日收盘买，股权登记日收盘卖 | 确认失败（为负） | 每笔超出随手进场 −0.02%（t = −0.23）；训练段 / 验证段 t −0.39 / 0.16 | [详情](reports/B05_high_stock_dividend_pre_exright.md) |
| 23 | B06 | 高送转填权：除权日收盘买，持有 20 个交易日 | 确认失败（显著为负） | 每笔超出随手进场 −1.61%（t = −4.22）；训练段 / 验证段 t −5.40 / 0.38 | [详情](reports/B06_high_stock_dividend_post_exright.md) |
| 24 | B07 | IPO 满 1 年解禁后接：上市满 365 天后的第一个交易日之后第 5 天收盘买，持有 20 个交易日 | 确认失败（显著为负） | 每笔超出随手进场 −0.75%（t = −3.06）；训练段 / 验证段 t −1.97 / −2.34 | [详情](reports/B07_ipo_one_year_lockup_after.md) |
| 25 | B08 | IPO 满 3 年解禁后接：同上，换成满 1095 天（控股股东的锁定期） | 确认失败（不显著） | 每笔超出随手进场 +0.28%（t = 0.90）；训练段 / 验证段 t −1.09 / 1.71 | [详情](reports/B08_ipo_three_year_lockup_after.md) |
| 26 | B09 | 长期停牌复牌：连续停牌至少 20 个交易日，复牌当天收盘买，持有 10 个交易日 | 确认失败（显著为负） | 每笔超出随手进场 −9.02%（t = −8.89）；训练段 / 验证段 t −9.64 / −3.04 | [详情](reports/B09_long_suspension_resumption.md) |
| 28 | B11 | 季末回避：一直持有沪深300，只在 3、6、9、12 月的最后 5 个交易日空仓 | 确认失败（为负） | 择时超额 −2.01%/年（t = −1.19）；训练段 / 验证段 t 0.19 / −1.84；平移检验 p = 0.888 | [详情](reports/B11_quarter_end_avoidance.md) |
| 29 | B12 | 指数调样前回避：一直持有沪深300，只在每次调样生效前一天之前的 5 个交易日空仓 | 确认失败（为负） | 择时超额 −0.11%/年（t = −0.12）；训练段 / 验证段 t 0.10 / −0.44；平移检验 p = 0.456 | [详情](reports/B12_pre_index_review_avoidance.md) |

- 总览：[FAILURE_REPORT.md](FAILURE_REPORT.md)；档案：[reports/](reports/)；登记和代码在 `r2/`（引擎沿用第一轮，`r2/engine1.py`）
- 数据约 570 MB，不随仓库转发，`py verify.py` 第一次运行时自动下载固定版本并核对 SHA-256

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/runningshark/ashare-failure-archive
cd ashare-failure-archive && git sparse-checkout set repos/ashare_index_split_lockup_resume_failureprove && cd repos/ashare_index_split_lockup_resume_failureprove
pip install numpy pandas
py verify.py
```

不构成任何投资建议。
