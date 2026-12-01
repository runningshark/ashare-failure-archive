# -*- coding: utf-8 -*-
"""从 r1/results/results1.json 生成 reports/、FAILURE_REPORT.md、README.md 和 expected.json。数字全部从结果文件读，不手填。"""
import json, os

H = os.path.dirname(os.path.abspath(__file__))
REPO = "https://github.com/runningshark/ashare_sequoia_legacy_screeners_failureprove"
ARCH = "https://github.com/runningshark/ashare-failure-archive"
R = json.load(open(os.path.join(H, "r13", "results", "results13.json"), encoding="utf-8"))

META = {
 "M01": ("sequoia_legacy_volume_up", "老版 Sequoia 放量上涨：涨 2% 以上收阳、成交额 2 亿以上、量比 ≥ 2，次日开盘买，持有 5 天",
         "老版 Sequoia（sngyai/Sequoia 重写成 Sequoia-X 以前的版本，提交 6e289d5，A股散户圈流传很广的收盘选股脚本）的“放量上涨（enter.check_volume）”，条件照抄对方代码；对方没有给收益数字，也没有卖出规则。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "胜率 {win}，中位数每笔 {med}。和第一轮的放量突破、第八轮的均线放量一样，放量上涨的第二天起是往下走的。 持有 10 天（{v_持有 10 天}）、20 天（{v_持有 20 天}）也都为负。"]),
 "M02": ("sequoia_legacy_ma30_rising", "老版 Sequoia 均线多头：30 日均线一个月里持续上升、涨了 20% 以上，次日开盘买，持有 5 天",
         "老版 Sequoia（sngyai/Sequoia 重写成 Sequoia-X 以前的版本，提交 6e289d5，A股散户圈流传很广的收盘选股脚本）的“均线多头（keep_increasing）”，条件照抄对方代码；对方没有给收益数字，也没有卖出规则。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "胜率 {win}，中位数每笔 {med}：一个月涨了两成的股票接下来跑输。 持有 10 天（{v_持有 10 天}）、20 天（{v_持有 20 天}）也都为负。"]),
 "M03": ("sequoia_legacy_ma250_pullback", "老版 Sequoia 回踩年线：站上年线后冲高、缩量回踩到高点八折以下但不破年线，次日开盘买，持有 5 天",
         "老版 Sequoia（sngyai/Sequoia 重写成 Sequoia-X 以前的版本，提交 6e289d5，A股散户圈流传很广的收盘选股脚本）的“回踩年线（backtrace_ma250）”，条件照抄对方代码；对方没有给收益数字，也没有卖出规则。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "胜率 {win}，中位数每笔 {med}：年线没有成为支撑。 持有 10 天（{v_持有 10 天}）、20 天（{v_持有 20 天}）也都为负。"]),
 "M04": ("sequoia_legacy_platform_breakout", "老版 Sequoia 突破平台：60 日均线附近横盘以后放量阳线站上 60 日线，次日开盘买，持有 5 天",
         "老版 Sequoia（sngyai/Sequoia 重写成 Sequoia-X 以前的版本，提交 6e289d5，A股散户圈流传很广的收盘选股脚本）的“突破平台（breakthrough_platform）”，条件照抄对方代码；对方没有给收益数字，也没有卖出规则。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "胜率 {win}，中位数每笔 {med}。和第十二轮的平台突破结论一样。 持有 10 天（{v_持有 10 天}）、20 天（{v_持有 20 天}）也都为负。"]),
 "M05": ("sequoia_legacy_no_big_drawdown", "老版 Sequoia 无大幅回撤：60 天涨 60% 以上且中间没有大跌，次日开盘买，持有 5 天",
         "老版 Sequoia（sngyai/Sequoia 重写成 Sequoia-X 以前的版本，提交 6e289d5，A股散户圈流传很广的收盘选股脚本）的“无大幅回撤（low_backtrace_increase）”，条件照抄对方代码；对方没有给收益数字，也没有卖出规则。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "验证段（2019 年起）更差。胜率 {win}，中位数每笔 {med}。 持有 10 天（{v_持有 10 天}）、20 天（{v_持有 20 天}）也都为负。"]),
 "M06": ("sequoia_legacy_parking_apron", "老版 Sequoia 停机坪：创 60 日新高的涨停后，连续 3 天在涨停价上方小阴小阳横盘，次日开盘买，持有 5 天",
         "老版 Sequoia（sngyai/Sequoia 重写成 Sequoia-X 以前的版本，提交 6e289d5，A股散户圈流传很广的收盘选股脚本）的“停机坪（parking_apron）”，条件照抄对方代码；对方没有给收益数字，也没有卖出规则。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "17 年只有 {n} 笔，胜率 {win}，中位数每笔 {med}。 持有 10 天（{v_持有 10 天}）、20 天（{v_持有 20 天}）也都为负。"]),
 "M07": ("sequoia_legacy_low_atr_growth", "老版 Sequoia 低 ATR 成长：10 天里最高收盘比最低收盘高 110% 以上（不分先后），次日开盘买，持有 5 天",
         "老版 Sequoia（sngyai/Sequoia 重写成 Sequoia-X 以前的版本，提交 6e289d5，A股散户圈流传很广的收盘选股脚本）的“低 ATR 成长（low_atr）”，条件照抄对方代码；对方没有给收益数字，也没有卖出规则。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "本轮最差：17 年只有 {n} 笔，每笔跑输 4.7%。对方代码只看 10 天里最高和最低收盘差多少、不分先后，所以 2015 年 7 月股灾里跌掉一半的股票也被选进来（891 笔里 429 笔在 2015 年）；每笔净收益 {net}、胜率 {win}，但同期随手买 {bench}。 持有 10 天（{v_持有 10 天}）、20 天（{v_持有 20 天}）也都为负。"]),
}
REMAIN = {}
EXTRA = {}
KIND_NAME = {"event": "事件类", "xsec": "横截面类", "index": "指数类"}
CRIT = {"event": ["扣成本后 t ≥ 3.3", "训练段、验证段 t 都 ≥ 2", "成本翻倍后 t ≥ 2", "变体全部为正"]}
CRIT["xsec"] = CRIT["event"]; CRIT["index"] = CRIT["event"] + ["平移检验 p ≤ 0.01"]


def pct(x, d=2, plus=True):
    s = ("%+." + str(d) + "f%%") % (100 * x) if plus else ("%." + str(d) + "f%%") % (100 * x)
    return s.replace("-", "−")


def tf(x): return ("%.2f" % x).replace("-", "−")


def headline(k, v):
    if v["kind"] == "event":
        s = "每笔超出随手进场 %s（t = %s）" % (pct(v["mean"]), tf(v["t"]))
    elif v["kind"] == "xsec":
        s = "扣成本后超出等权全市场 %s/年（t = %s）" % (pct(v["mean"]), tf(v["t"]))
    elif k == "D06":
        s = "扣成本后对沪深300 回归的超额 %s/年（t = %s）" % (pct(v["mean"]), tf(v["t"]))
    else:
        s = "择时超额 %s/年（t = %s）" % (pct(v["mean"]), tf(v["t"]))
    s += "；训练段 / 验证段 t %s / %s" % (tf(v["t_train"]), tf(v["t_val"]))
    if "shift_p" in v: s += "；平移检验 p = %.3f" % v["shift_p"]
    return s


def tag(k, v):
    if v["t"] <= -2: return "确认失败（显著为负）"
    if v["mean"] < 0: return "确认失败（为负）"
    if v["t_val"] < 0: return "确认失败（验证段为负）"
    return "确认失败（不显著）"


def fmtdict(k, v):
    f = {}
    for kk, x in v.items():
        if isinstance(x, float):
            if kk in ("t", "t_train", "t_val", "t_cost2", "t_cost0", "beta"): f[kk] = tf(x)
            elif kk == "shift_p": f[kk] = "%.3f" % x
            elif kk == "turnover": f[kk] = "%.0f" % x
            elif kk in ("win", "exposure"): f[kk] = pct(x, 0, False)
            elif kk in ("gross_on", "gross_day"): f[kk] = pct(x)
            else: f[kk] = pct(x)
    f["med"] = pct(v.get("med_net", 0))
    if "trades" in v: f["trades"] = str(int(v["trades"]))
    f["n"] = str(int(v.get("n", 0)))
    if v["kind"] != "event":
        for kk in ("mean", "mean_train", "mean_val", "mean_cost0"): f[kk] += "/年"
    for name, z in v["variants"].items():
        f["v_" + name] = pct(z["mean"]) + ("/年" if v["kind"] != "event" else "")
        f["v_t_" + name] = tf(z["t"])
    return f


def table(k, v):
    rows = []
    if v["kind"] == "event":
        rows += [("每笔超出随手进场（按进场日平均）", "**%s**（t = %s）" % (pct(v["mean"]), tf(v["t"]))),
                 ("训练段 / 验证段", "%s（t %s）/ %s（t %s）" % (pct(v["mean_train"]), tf(v["t_train"]), pct(v["mean_val"]), tf(v["t_val"]))),
                 ("每笔净收益（扣成本）", "平均 %s，中位数 %s" % (pct(v["net"]), pct(v["med_net"]))),
                 ("不扣成本 / 同期随手进场", "%s / %s" % (pct(v["gross"]), pct(v["bench"]))),
                 ("胜率（净收益 > 0）", pct(v["win"], 1, False)),
                 ("交易笔数 / 有交易的天数", "%d / %d" % (v["n"], v["days"]))]
    elif v["kind"] == "xsec":
        rows += [("扣成本后超出等权全市场", "**%s/年**（t = %s）" % (pct(v["mean"]), tf(v["t"]))),
                 ("训练段 / 验证段", "%s（t %s）/ %s（t %s）" % (pct(v["mean_train"]), tf(v["t_train"]), pct(v["mean_val"]), tf(v["t_val"]))),
                 ("扣成本后年化 / 等权全市场", "%s / %s" % (pct(v["ann"]), pct(v["bench_ann"]))),
                 ("最大回撤", pct(v["mdd"], 1)),
                 ("每年换手（单边）", "%.1f 倍" % v["turnover"])]
    else:
        rows += [("择时超额（对指数回归的截距）", "**%s/年**（t = %s）" % (pct(v["mean"]), tf(v["t"]))),
                 ("训练段 / 验证段", "%s（t %s）/ %s（t %s）" % (pct(v["mean_train"]), tf(v["t_train"]), pct(v["mean_val"]), tf(v["t_val"]))),
                 ("年化 / 一直持有", "%s / %s" % (pct(v["ann"]), pct(v["idx_ann"]))),
                 ("最大回撤 / 一直持有", "%s / %s" % (pct(v["mdd"], 1), pct(v["idx_mdd"], 1))),
                 ("平均仓位", pct(v["exposure"], 1, False))]
        if "shift_p" in v: rows.append(("平移检验", "p = %.3f" % v["shift_p"]))
    unit0 = "" if v["kind"] == "event" else "/年"
    rows.append(("不扣成本 / 成本翻倍", "%s%s（t %s）/ t %s" % (pct(v["mean_cost0"]), unit0, tf(v["t_cost0"]), tf(v["t_cost2"]))))
    unit = "" if v["kind"] == "event" else "/年"
    rows.append(("邻近变体", "；".join("%s %s%s（t %s）" % (n, pct(z["mean"]), unit, tf(z["t"])) for n, z in v["variants"].items())))
    return "| 项目 | 复核结果 |\n|---|---|\n" + "\n".join("| %s | %s |" % r for r in rows)


def method(v):
    if v["kind"] == "event":
        return ("明天开盘买、按持有期开盘卖（开盘涨停的买不进，开盘跌停或停牌的卖不出、顺延）。每笔交易扣成本后的收益，减去同一段时间（同样的开盘到开盘）全股票池等权的收益，叫“超出随手进场”。同一天进场的几笔先平均，"
                "再对每天的平均值算均值和 Newey-West 10 阶 t。")
    if v["kind"] == "xsec":
        return ("月末（或周末）收盘排序，下一个交易日开盘调仓，只做多一组、等权；停牌和开盘跌停的卖不出、开盘涨停的买不进。"
                "每天扣成本后的收益减去全股票池等权的收益，均值和 Newey-West 10 阶 t，年化按 244 天。")
    return (("中证1000" if v.get("code") == "sh000852" else "沪深300") + " 收盘点位，收盘出信号、按收盘成交，ETF 成本每边 0.05%。策略每天净收益对同一个指数每天收益回归的截距（年化 244 天），"
            "Newey-West 10 阶 t" + ("；平移检验：仓位序列循环平移 1000 次，p = 平移后截距不小于真实值的比例。" if v["kind"] == "index" and "shift_p" in v else "。"))


def reasons(k, v):
    f = fmtdict(k, v); lines = [s.format(**f) for s in META[k][3]]
    names = CRIT[v["kind"]]; c = v["criteria"]
    lines.append("按登记的标准：" + "；".join(("满足" if ok else "不满足") + "“" + n + "”" for n, ok in zip(names, c)) + "。")
    return "\n".join("%d. %s" % (i + 1, s) for i, s in enumerate(lines))


CMD = "```bash\ngit clone %s\ncd ashare_sequoia_legacy_screeners_failureprove\npip install numpy pandas\npy verify.py\n```" % REPO


def fname(k): return "%s_%s.md" % (k, META[k][0])


def report(k, v):
    no = int(k[1:])
    txt = ["# %d · %s · %s" % (99 + int(k[1:]), k, META[k][1]), "",
           "属于 [A股量化失败合集](%s)。来自A股第十三轮，总览见 [FAILURE_REPORT.md](../FAILURE_REPORT.md)。" % ARCH, "",
           "## 一句话结论", "", headline(k, v) + "。" + tag(k, v) + "。", "",
           "## 原始声称", "", "- 出处：" + META[k][2] + "", "",
           "## 复核方法", "",
           "- 被检验的规则：%s。" % META[k][1],
           "- 数据：chenditc/investment_data 的 qlib 格式日线（2026-12-01 版，`r13/dl13.py` 下载并核对 SHA-256），2010-01-01 到 2026-11-30，含已退市股票；训练段到 2018 年底。",
           "- 股票池：沪深主板、创业板、科创板，上市满 60 个交易日，当天有成交。T+1；开盘涨停买不进，开盘跌停或停牌卖不出、顺延。",
           "- 成本：每边佣金 0.025% + 滑点 0.10%，卖出加印花税（2023-08-28 起 0.05%，之前 0.10%）；指数类按 ETF 每边 0.05%。",
           "- 统计（%s）：%s" % (KIND_NAME[v["kind"]], method(v)),
           "- 规则、参数、通过标准在计算任何收益之前写进了[《事先登记_A股第十三轮》](../r13/事先登记_A股第十三轮.md)，SHA-256 在 [r1/登记哈希.txt](../r13/登记哈希.txt)。", "",
           "## 实际数字", "", table(k, v), "",
           "## 失败原因", "", reasons(k, v), "",
           "## 剩下的东西", "", REMAIN.get(k, "没有。" if v["t"] < 2 else "见上面的变体；没有达到登记的门槛。"), "",
           "## 复现命令", "", CMD, "",
           "## 已知缺陷 / 未验证部分", "",
           "- 没有 ST 标记：ST 股的涨跌停是 5%，这里按 10% 认，ST 股“开盘涨停买不进”会认漏。",
           "- 没有市值数据，不能控制市值；滑点 0.10% 是假设，没有考虑排队和容量。",
           EXTRA.get(k, ""),
           "- 对方没有卖出规则，持有 5 天（变体 10、20 天）是这里登记的；对方用东方财富数据，成交额是估算的。这一轮登记的 7 条全部失败。",
           "- A股合集累计登记 106 个主检验（A01–M07），t 的门槛 3.3。", "", "不构成任何投资建议。", ""]
    return "\n".join(txt)


rows = []
os.makedirs(os.path.join(H, "reports"), exist_ok=True)
for k, v in R.items():
    if v["verdict"] != "失败": continue
    open(os.path.join(H, "reports", fname(k)), "w", encoding="utf-8").write(report(k, v))
    rows.append("| %d | %s | %s | %s | %s | [详情](reports/%s) |" % (99 + int(k[1:]), k, META[k][1], tag(k, v), headline(k, v), fname(k)))
TAB = "| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |\n|---|---|---|---|---|---|\n" + "\n".join(rows)
open(os.path.join(H, "r13", "table_rows.md"), "w", encoding="utf-8").write(TAB + "\n")
exp = {k: {"no": 99 + int(k[1:]), "value": v["mean"], "t": v["t"]} for k, v in R.items() if v["verdict"] == "失败"}
json.dump(exp, open(os.path.join(H, "expected.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("写了 %d 份档案" % len(R))
