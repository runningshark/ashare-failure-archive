# .

**行业动量、行业反转、行业龙头：A股第十九轮，3 条全部失败。** 属于 [A股量化失败合集 ashare-failure-archive](https://github.com/runningshark/ashare-failure-archive)。

| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |
|---|---|---|---|---|---|
| 136 | S01 | 行业动量：每月买过去 6 个月涨得最多的 10% 个行业里的全部股票 | 确认失败（为负） | 扣成本后超出等权全市场 −4.18%/年（t = −1.29）；训练段 / 验证段 t −1.46 / −0.56 | [详情](reports/S01_industry_momentum.md) |
| 137 | S02 | 行业反转：每月买过去 1 个月跌得最多的 10% 个行业里的全部股票 | 确认失败（为负） | 扣成本后超出等权全市场 −2.49%/年（t = −0.96）；训练段 / 验证段 t −0.31 / −1.03 | [详情](reports/S02_industry_reversal.md) |
| 138 | S03 | 行业龙头：每月买每个行业里市值最大的 1 只 | 确认失败（为负） | 扣成本后超出等权全市场 −4.12%/年（t = −1.30）；训练段 / 验证段 t −0.72 / −1.10 | [详情](reports/S03_industry_leader.md) |

- 总览：[FAILURE_REPORT.md](FAILURE_REPORT.md)；档案：[reports/](reports/)；登记和代码在 `r19/`（引擎沿用前几轮）
- 日线约 570 MB，不随仓库转发；其余数据从东方财富数据中心（akshare 用的同一个接口）下载。`py verify.py` 第一次运行时自动下载

```bash
git clone https://github.com/runningshark/.
cd .
pip install numpy pandas
py verify.py
```

不构成任何投资建议。
