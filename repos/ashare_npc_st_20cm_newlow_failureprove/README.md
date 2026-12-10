# ashare_npc_st_20cm_newlow_failureprove

**两会行情、ST 博重组、20cm 首板次日、创新低比例抄底：A股第六轮的 4 条，全部失败。** 属于 [A股量化失败合集 ashare-failure-archive](https://github.com/runningshark/ashare-failure-archive)。

| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |
|---|---|---|---|---|---|
| 52 | F01 | 两会行情：只在每年 3 月 1 日到 3 月 15 日持有沪深300 | 确认失败（为负） | 择时超额 −1.40%/年（t = −1.28）；训练段 / 验证段 t −0.40 / −1.34；平移检验 p = 0.886 | [详情](reports/F01_npc_session_rally.md) |
| 53 | F02 | ST 博重组：每月买入全部“推断的 ST 股”（过去 60 天至少 2 天收在 5% 涨跌停、没有一天超过 5.5%） | 确认失败（为负） | 扣成本后超出等权全市场 −2.29%/年（t = −0.62）；训练段 / 验证段 t 0.08 / −0.86 | [详情](reports/F02_inferred_st_basket.md) |
| 54 | F03 | 20cm 首板次日开盘买：创业板（2020-08-24 起）、科创板今天首次收在 20% 涨停，明天开盘买、后天开盘卖 | 确认失败（显著为负） | 每笔超出随手进场 −0.94%（t = −7.31）；训练段 / 验证段 t nan / −7.31 | [详情](reports/F03_chinext_star_first_board_20cm.md) |
| 55 | F04 | 创新低比例抄底：股票池里创一年新低的股票占比 ≥ 20% 的那天收盘买中证1000，持有 20 个交易日 | 确认失败（不显著） | 择时超额 +1.40%/年（t = 0.47）；训练段 / 验证段 t 0.18 / 0.49；平移检验 p = 0.300 | [详情](reports/F04_new_low_capitulation_buy.md) |

- 总览：[FAILURE_REPORT.md](FAILURE_REPORT.md)；档案：[reports/](reports/)；登记和代码在 `r6/`（引擎沿用前几轮）
- 数据约 570 MB，不随仓库转发，`py verify.py` 第一次运行时自动下载固定版本并核对 SHA-256

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/runningshark/ashare-failure-archive
cd ashare-failure-archive && git sparse-checkout set repos/ashare_npc_st_20cm_newlow_failureprove && cd repos/ashare_npc_st_20cm_newlow_failureprove
pip install numpy pandas
py verify.py
```

不构成任何投资建议。
