# .

**可转债双低轮动、低溢价率轮动、下修后买入、强赎后买正股：A股第十六轮，4 条失败。** 属于 [A股量化失败合集 ashare-failure-archive](https://github.com/runningshark/ashare-failure-archive)。

同一轮的 P05 按登记的标准不是失败，按合集的规矩不公开。

| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |
|---|---|---|---|---|---|
| 121 | P01 | 可转债双低轮动：每周买“价格 + 溢价率 × 100”最低的 20 只 | 确认失败（不显著） | 扣成本后超出全部转债等权 +2.37%/年（t = 1.30）；训练段 / 验证段 t 1.14 / 1.12 | [详情](reports/P01_cb_double_low.md) |
| 122 | P02 | 可转债低溢价率轮动：每周买转股溢价率最低的 20 只 | 确认失败（不显著） | 扣成本后超出全部转债等权 +6.56%/年（t = 2.43）；训练段 / 验证段 t −0.56 / 2.56 | [详情](reports/P02_cb_low_premium.md) |
| 123 | P03 | 可转债下修后买入：新转股价生效日收盘买转债，持有 20 天 | 确认失败（为负） | 每笔超出全部转债等权 −0.38%（t = −1.09）；训练段 / 验证段 t −0.59 / −1.05 | [详情](reports/P03_cb_downward_revision.md) |
| 124 | P04 | 强赎登记日后买正股：转债赎回登记日之后第一个交易日收盘买正股，持有 20 天 | 确认失败（显著为负） | 每笔超出随手进场 −1.52%（t = −2.07）；训练段 / 验证段 t −0.60 / −2.02 | [详情](reports/P04_cb_forced_redemption_stock.md) |

- 总览：[FAILURE_REPORT.md](FAILURE_REPORT.md)；档案：[reports/](reports/)；登记和代码在 `r16/`（引擎沿用前几轮）
- 日线约 570 MB，不随仓库转发；其余数据从东方财富数据中心（akshare 用的同一个接口）和集思录下载。`py verify.py` 第一次运行时自动下载

```bash
git clone https://github.com/runningshark/.
cd .
pip install numpy pandas
py verify.py
```

不构成任何投资建议。
