# -*- coding: utf-8 -*-
"""从 r19/results/results19.json 生成 reports/、table_rows.md 和 expected.json。数字全部从结果文件读，不手填。"""
import json, os

H = os.path.dirname(os.path.abspath(__file__))
REPO = "https://github.com/runningshark/ashare_industry_rotation_failureprove"
ARCH = "https://github.com/runningshark/ashare-failure-archive"
R = json.load(open(os.path.join(H, "r19", "results", "results19.json"), encoding="utf-8"))
RN, RNAME, OFF, NTOT, LAST, THRS = 19, "第十九轮", 135, 138, "S03", "3.5"
DATA_LINE = ("- 数据：日线同前几轮（chenditc/investment_data 2026-12-01 版，核对 SHA-256），2010-01-01 到 2026-11-30，含已退市股票；训练段到 2018 年底。"
             "行业分类取自东方财富股权质押统计（每周给出每只股票的东方财富行业，按当时的分类、下一个交易日起使用），市值同第十四轮，`r19/dl19.py` 下载；行数和 SHA-256 在 `r19/em_snapshot.txt`。")
DEFECTS = ["- 行业分类 2014 年 3 月才开始，之前没有持仓（超额记 0），训练段实际只有 2014–2018 年；表里的年化收益按整个区间算，偏低。",
           "- 东方财富行业分类比较细（128 个行业），和申万、中信不完全一样；没有剔除只有一两只股票的小行业。"]
SRC = "行业轮动是券商策略和散户圈最常见的说法之一；"
V3 = "（{v_%s}，t {v_t_%s}）"
META = {
 "S01": ("industry_momentum", "行业动量：每月买过去 6 个月涨得最多的 10% 个行业里的全部股票",
         SRC + "Moskowitz 和 Grinblatt（1999）在美股发现行业动量，A股研报里常说“景气延续”。",
         ["扣成本后超出等权全市场 {mean}（t = {t}），为负；训练段 {mean_train}、验证段 {mean_val}，两段都为负。",
          "3 个月（{v_3 个月}）、12 个月（{v_12 个月}）、前 20% 行业（{v_前 20% 行业}）也都为负。A股行业层面没有动量。"]),
 "S02": ("industry_reversal", "行业反转：每月买过去 1 个月跌得最多的 10% 个行业里的全部股票",
         SRC + "A股个股层面是短期反转（第一轮 A09），行业层面也常有“高低切换”的说法。",
         ["扣成本后超出等权全市场 {mean}（t = {t}），不扣成本 {mean_cost0}，接近零；训练段 {mean_train}、验证段 {mean_val}，两段都为负。",
          "最低 20% 行业（{v_最低 20% 行业}）、只要主板（{v_只要主板}）为负；每周换仓、看过去 1 周（{v_每周}，t {v_t_每周}）显著为负：上周跌得最多的行业下周继续跌，短期是行业动量，不是反转。"]),
 "S03": ("industry_leader", "行业龙头：每月买每个行业里市值最大的 1 只",
         SRC + "“买行业龙头”“龙头享受估值溢价”是机构抱团时期最流行的说法。",
         ["扣成本后超出等权全市场 {mean}（t = {t}），为负；训练段 {mean_train}、验证段 {mean_val}，两段都为负。",
          "每个行业前 3 大（{v_前 3 大}）、每周（{v_每周}）、只要主板（{v_只要主板}）也都为负。和第十四轮“小市值大幅跑赢”是同一件事的另一面。"]),
}
REMAIN = {}
EXTRA = {}
KIND_NAME = {"event": "事件类", "event_cc": "事件类（收盘买卖）", "xsec": "横截面类", "index": "指数类"}
CRIT = {"event": ["扣成本后 t ≥ " + THRS, "训练段、验证段 t 都 ≥ 2", "成本翻倍后 t ≥ 2", "变体全部为正"]}
CRIT["xsec"] = CRIT["event_cc"] = CRIT["event"]; CRIT["index"] = CRIT["event"] + ["平移检验 p ≤ 0.01"]


def pct(x, d=2, plus=True):
    s = ("%+." + str(d) + "f%%") % (100 * x) if plus else ("%." + str(d) + "f%%") % (100 * x)
    return s.replace("-", "−")


def tf(x): return ("%.2f" % x).replace("-", "−")


def headline(k, v):
    if v["kind"] in ("event", "event_cc"):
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
    if v["kind"] not in ("event", "event_cc"):
        for kk in ("mean", "mean_train", "mean_val", "mean_cost0"): f[kk] += "/年"
    for name, z in v["variants"].items():
        f["v_" + name] = pct(z["mean"]) + ("/年" if v["kind"] not in ("event", "event_cc") else "")
        f["v_t_" + name] = tf(z["t"])
    return f


def table(k, v):
    rows = []
    if v["kind"] in ("event", "event_cc"):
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
    unit0 = "" if v["kind"] in ("event", "event_cc") else "/年"
    rows.append(("不扣成本 / 成本翻倍", "%s%s（t %s）/ t %s" % (pct(v["mean_cost0"]), unit0, tf(v["t_cost0"]), tf(v["t_cost2"]))))
    unit = "" if v["kind"] in ("event", "event_cc") else "/年"
    rows.append(("邻近变体", "；".join("%s %s%s（t %s）" % (n, pct(z["mean"]), unit, tf(z["t"])) for n, z in v["variants"].items())))
    return "| 项目 | 复核结果 |\n|---|---|\n" + "\n".join("| %s | %s |" % r for r in rows)


def method(v):
    if v["kind"] == "event_cc":
        return ("信号当天收盘买、按持有期收盘卖（收盘涨停的买不进，收盘跌停或停牌的卖不出、顺延）。每笔交易扣成本后的收益，减去同一段时间（同样的收盘到收盘）全股票池等权的收益，叫“超出随手进场”。同一天进场的几笔先平均，"
                "再对每天的平均值算均值和 Newey-West 10 阶 t。")
    if v["kind"] == "event":
        return ("明天开盘买、按持有期开盘卖（开盘涨停的买不进，开盘跌停或停牌的卖不出、顺延）。每笔交易扣成本后的收益，减去同一段时间（同样的开盘到开盘）全股票池等权的收益，叫“超出随手进场”。同一天进场的几笔先平均，"
                "再对每天的平均值算均值和 Newey-West 10 阶 t。")
    if v["kind"] == "xsec":
        return ("月末（或周末）收盘排序，下一个交易日开盘调仓，只做多一组、等权；停牌和开盘跌停的卖不出、开盘涨停的买不进。"
                "每天扣成本后的收益减去全股票池等权的收益，均值和 Newey-West 10 阶 t，年化按 244 天。")
    return (("中证1000" if v.get("code") == "sh000852" else "沪深300") + " 收盘点位，收盘出信号、按收盘成交，ETF 成本每边 0.05%。策略每天净收益对同一个指数每天收益回归的截距（年化 244 天），"
            "Newey-West 10 阶 t" + ("；平移检验：仓位序列循环平移 1000 次，p = 平移后截距不小于真实值的比例。" if v["kind"] == "index" and "shift_p" in v else "。"))


def reasons(k, v):
    f = fmtdict(k, v); lines = []
    for s in META[k][3]:
        for kk in sorted(f, key=len, reverse=True): s = s.replace("{" + kk + "}", f[kk])
        assert "{" not in s, s
        lines.append(s)
    names = CRIT[v["kind"]]; c = v["criteria"]
    lines.append("按登记的标准：" + "；".join(("满足" if ok else "不满足") + "“" + n + "”" for n, ok in zip(names, c)) + "。")
    return "\n".join("%d. %s" % (i + 1, s) for i, s in enumerate(lines))


CMD = "```bash\ngit clone %s\ncd %s\npip install numpy pandas\npy verify.py\n```" % (REPO, REPO.rsplit("/", 1)[1])


def fname(k): return "%s_%s.md" % (k, META[k][0])


def report(k, v):
    no = int(k[1:])
    txt = ["# %d · %s · %s" % (OFF + int(k[1:]), k, META[k][1]), "",
           "属于 [A股量化失败合集](%s)。来自A股%s，总览见 [FAILURE_REPORT.md](../FAILURE_REPORT.md)。" % (ARCH, RNAME), "",
           "## 一句话结论", "", headline(k, v) + "。" + tag(k, v) + "。", "",
           "## 原始声称", "", "- 出处：" + META[k][2] + "", "",
           "## 复核方法", "",
           "- 被检验的规则：%s。" % META[k][1],
           DATA_LINE,
           "- 股票池：沪深主板、创业板、科创板，上市满 60 个交易日，当天有成交。T+1；开盘涨停买不进，开盘跌停或停牌卖不出、顺延。",
           "- 成本：每边佣金 0.025% + 滑点 0.10%，卖出加印花税（2023-08-28 起 0.05%，之前 0.10%）；指数类按 ETF 每边 0.05%。",
           "- 统计（%s）：%s" % (KIND_NAME[v["kind"]], method(v)),
           "- 规则、参数、通过标准在计算任何收益之前写进了[《事先登记_A股" + RNAME + "》](../r%d/事先登记_A股%s.md)，SHA-256 在 [r%d/登记哈希.txt](../r%d/登记哈希.txt)。" % (RN, RNAME, RN, RN), "",
           "## 实际数字", "", table(k, v), "",
           "## 失败原因", "", reasons(k, v), "",
           "## 剩下的东西", "", REMAIN.get(k, "没有。" if v["t"] < 2 else "见上面的变体；没有达到登记的门槛。"), "",
           "## 复现命令", "", CMD, "",
           "## 已知缺陷 / 未验证部分", "",
           "- 没有 ST 标记：ST 股的涨跌停是 5%，这里按 10% 认，ST 股“开盘涨停买不进”会认漏。",
           "- 滑点 0.10% 是假设，没有考虑排队和容量。",
           EXTRA.get(k, ""),
           *DEFECTS,
           "- A股合集累计登记 %d 个主检验（A01–%s），t 的门槛 %s。" % (NTOT, LAST, THRS), "", "不构成任何投资建议。", ""]
    return "\n".join(txt)


rows = []
os.makedirs(os.path.join(H, "reports"), exist_ok=True)
for k, v in R.items():
    if v["verdict"] != "失败": continue
    open(os.path.join(H, "reports", fname(k)), "w", encoding="utf-8").write(report(k, v))
    rows.append("| %d | %s | %s | %s | %s | [详情](reports/%s) |" % (OFF + int(k[1:]), k, META[k][1], tag(k, v), headline(k, v), fname(k)))
TAB = "| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |\n|---|---|---|---|---|---|\n" + "\n".join(rows)
open(os.path.join(H, "r%d" % RN, "table_rows.md"), "w", encoding="utf-8").write(TAB + "\n")
exp = {k: {"no": OFF + int(k[1:]), "value": v["mean"], "t": v["t"]} for k, v in R.items() if v["verdict"] == "失败"}
json.dump(exp, open(os.path.join(H, "expected.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("写了 %d 份档案" % len(R))
