# .

**股东户数大降、大宗交易折价、大宗交易溢价、高质押暴跌后买入：A股第十八轮，4 条失败。** 属于 [A股量化失败合集 ashare-failure-archive](https://github.com/runningshark/ashare-failure-archive)。

同一轮登记的 R05（机构调研密集）因为拿不到历史数据，没有判定。

| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |
|---|---|---|---|---|---|
| 131 | R01 | 股东户数大降：股东户数比上一期减少 ≥ 10% 的公告，次日开盘买，持有 20 天 | 确认失败（为负） | 每笔超出随手进场 −0.18%（t = −0.93）；训练段 / 验证段 t −0.70 / −0.68 | [详情](reports/R01_holder_count_drop.md) |
| 132 | R02 | 大宗交易大幅折价：当天大宗交易加权折价 ≤ −5%，次日开盘买，持有 20 天 | 确认失败（显著为负） | 每笔超出随手进场 −0.67%（t = −6.11）；训练段 / 验证段 t −5.37 / −3.24 | [详情](reports/R02_block_trade_discount.md) |
| 133 | R03 | 大宗交易溢价成交：当天大宗交易加权溢价 ≥ 0，次日开盘买，持有 20 天 | 确认失败（显著为负） | 每笔超出随手进场 −0.93%（t = −5.17）；训练段 / 验证段 t −3.48 / −3.92 | [详情](reports/R03_block_trade_premium.md) |
| 134 | R04 | 高质押暴跌后买入：质押比例 ≥ 30% 且 20 天跌 30% 以上的第一天，次日开盘买，持有 20 天 | 确认失败（显著为负） | 每笔超出随手进场 −2.49%（t = −3.21）；训练段 / 验证段 t −1.72 / −2.73 | [详情](reports/R04_pledge_crash_rebound.md) |

- 总览：[FAILURE_REPORT.md](FAILURE_REPORT.md)；档案：[reports/](reports/)；登记和代码在 `r18/`（引擎沿用前几轮）
- 日线约 570 MB，不随仓库转发；其余数据从东方财富数据中心（akshare 用的同一个接口）下载。`py verify.py` 第一次运行时自动下载

```bash
git clone https://github.com/runningshark/.
cd .
pip install numpy pandas
py verify.py
```

不构成任何投资建议。
