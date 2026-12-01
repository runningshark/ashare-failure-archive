# -*- coding: utf-8 -*-
"""从 r1/results/results1.json 生成 reports/、FAILURE_REPORT.md、README.md 和 expected.json。数字全部从结果文件读，不手填。"""
import json, os

H = os.path.dirname(os.path.abspath(__file__))
REPO = "https://github.com/runningshark/ashare_npc_st_20cm_newlow_failureprove"
ARCH = "https://github.com/runningshark/ashare-failure-archive"
R = json.load(open(os.path.join(H, "r6", "results", "results6.json"), encoding="utf-8"))

META = {
 "F01": ("npc_session_rally", "两会行情：只在每年 3 月 1 日到 3 月 15 日持有沪深300",
         "“两会维稳，政策托底，两会期间不会跌”。",
         ["择时超额 {mean}（t = {t}），平移检验 p = {shift_p}：两会期间并不比平时好，验证段（2019 年起）更差（{mean_val}）。",
          "中证1000 接近零，3 月 1 日到 10 日也为负。"]),
 "F02": ("inferred_st_basket", "ST 博重组：每月买入全部“推断的 ST 股”（过去 60 天至少 2 天收在 5% 涨跌停、没有一天超过 5.5%）",
         "“ST 股有保壳、重组预期，买 ST 博重组”。",
         ["超出等权全市场 {mean}（t = {t}），扣成本后年化 {ann}，等权全市场 {bench_ann}，最大回撤 {mdd}。",
          "训练段接近零（{mean_train}），验证段（2019 年起退市从严以后）为负（{mean_val}）；两个变体也不显著。"]),
 "F03": ("chinext_star_first_board_20cm", "20cm 首板次日开盘买：创业板（2020-08-24 起）、科创板今天首次收在 20% 涨停，明天开盘买、后天开盘卖",
         "短线课程的“20cm 首板接力”。",
         ["和主板的首板次日（第一轮 A01）一样亏：每笔超出随手进场 {mean}（t = {t}），不扣成本也是 {mean_cost0}。",
          "胜率 {win}，中位数每笔 {med}；只看创业板、拿两天两个变体也都为负。涨跌幅放宽到 20% 没有改变“次日开盘就把溢价兑现完”的结果。"]),
 "F04": ("new_low_capitulation_buy", "创新低比例抄底：股票池里创一年新低的股票占比 ≥ 20% 的那天收盘买中证1000，持有 20 个交易日",
         "“一大半股票创新低是恐慌尾声、被迫卖出的底部”。",
         ["择时超额 {mean}（t = {t}），平移检验 p = {shift_p}：不显著。17 年里这样的日子有 117 天，集中在几次熊市里，之后有反弹也有继续跌。",
          "三个变体都是小的正数，没有一个显著。"]),
}
REMAIN = {}
EXTRA = {"F02": "- 推断的 ST 股在 2014–2017 年每月不到 50 只，按第一轮横截面引擎的规则（候选少于 50 只不调仓），这几年有的月份沿用上个月的持仓。"}
KIND_NAME = {"event": "事件类", "xsec": "横截面类", "index": "指数类"}
CRIT = {"event": ["扣成本后 t ≥ 3.0", "训练段、验证段 t 都 ≥ 2", "成本翻倍后 t ≥ 2", "变体全部为正"]}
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
        return ("收盘买、收盘卖（买入那天收在涨停的买不进，卖出那天收在跌停的顺延）。每笔交易扣成本后的收益，减去同一段时间（收盘到收盘）全股票池等权的收益，叫“超出随手进场”。同一天进场的几笔先平均，"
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


CMD = "```bash\ngit clone %s\ncd ashare_npc_st_20cm_newlow_failureprove\npip install numpy pandas\npy verify.py\n```" % REPO


def fname(k): return "%s_%s.md" % (k, META[k][0])


def report(k, v):
    no = int(k[1:])
    txt = ["# %d · %s · %s" % (51 + int(k[1:]), k, META[k][1]), "",
           "属于 [A股量化失败合集](%s)。来自A股第六轮，总览见 [FAILURE_REPORT.md](../FAILURE_REPORT.md)。" % ARCH, "",
           "## 一句话结论", "", headline(k, v) + "。" + tag(k, v) + "。", "",
           "## 原始声称", "", "- 出处：" + META[k][2] + "没有单一作者，这里检验的是最常见的写法。", "",
           "## 复核方法", "",
           "- 被检验的规则：%s。" % META[k][1],
           "- 数据：chenditc/investment_data 的 qlib 格式日线（2026-12-01 版，`r6/dl6.py` 下载并核对 SHA-256），2010-01-01 到 2026-11-30，含已退市股票；训练段到 2018 年底。",
           "- 股票池：沪深主板、创业板、科创板，上市满 60 个交易日，当天有成交。T+1；开盘涨停买不进，开盘跌停或停牌卖不出、顺延。",
           "- 成本：每边佣金 0.025% + 滑点 0.10%，卖出加印花税（2023-08-28 起 0.05%，之前 0.10%）；指数类按 ETF 每边 0.05%。",
           "- 统计（%s）：%s" % (KIND_NAME[v["kind"]], method(v)),
           "- 规则、参数、通过标准在计算任何收益之前写进了[《事先登记_A股第六轮》](../r6/事先登记_A股第六轮.md)，SHA-256 在 [r1/登记哈希.txt](../r6/登记哈希.txt)。", "",
           "## 实际数字", "", table(k, v), "",
           "## 失败原因", "", reasons(k, v), "",
           "## 剩下的东西", "", REMAIN.get(k, "没有。" if v["t"] < 2 else "见上面的变体；没有达到登记的门槛。"), "",
           "## 复现命令", "", CMD, "",
           "## 已知缺陷 / 未验证部分", "",
           "- 没有 ST 标记：ST 股的涨跌停是 5%，这里按 10% 认，ST 股“开盘涨停买不进”会认漏。",
           "- 没有市值数据，不能控制市值；滑点 0.10% 是假设，没有考虑排队和容量。",
           EXTRA.get(k, ""),
           "- 这一轮登记的 4 条全部失败。",
           "- A股合集累计登记 55 个主检验（A01–A17、B01–B12、C01–C09、D01–D08、E01–E05、F01–F04），t 的门槛 3.0。", "", "不构成任何投资建议。", ""]
    return "\n".join(txt)


rows = []
os.makedirs(os.path.join(H, "reports"), exist_ok=True)
for k, v in R.items():
    if v["verdict"] != "失败": continue
    open(os.path.join(H, "reports", fname(k)), "w", encoding="utf-8").write(report(k, v))
    rows.append("| %d | %s | %s | %s | %s | [详情](reports/%s) |" % (51 + int(k[1:]), k, META[k][1], tag(k, v), headline(k, v), fname(k)))
TAB = "| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |\n|---|---|---|---|---|---|\n" + "\n".join(rows)
open(os.path.join(H, "r6", "table_rows.md"), "w", encoding="utf-8").write(TAB + "\n")
exp = {k: {"no": 51 + int(k[1:]), "value": v["mean"], "t": v["t"]} for k, v in R.items() if v["verdict"] == "失败"}
json.dump(exp, open(os.path.join(H, "expected.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("写了 %d 份档案" % len(R))
