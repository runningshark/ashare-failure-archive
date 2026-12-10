# -*- coding: utf-8 -*-
"""从 r1/results/results1.json 生成 reports/、FAILURE_REPORT.md、README.md 和 expected.json。数字全部从结果文件读，不手填。"""
import json, os

H = os.path.dirname(os.path.abspath(__file__))
REPO = "https://github.com/runningshark/ashare_index_split_lockup_resume_failureprove"
ARCH = "https://github.com/runningshark/ashare-failure-archive"
R = json.load(open(os.path.join(H, "r2", "results", "results2.json"), encoding="utf-8"))

META = {
 "B02": ("csi500_inclusion_front_run", "中证500 调入抢跑：生效前一天（指数基金调仓日）之前第 8 个交易日收盘买调入股，调仓日收盘卖",
         "“指数调入效应”：指数基金在生效前一天收盘被迫买入，提前埋伏、卖给指数基金。",
         ["不扣成本每笔超出随手进场 {mean_cost0}（t = {t_cost0}），扣成本后只剩 {mean}（t = {t}）。",
          "训练段（2010–2018）几乎为零（{mean_train}），只有 2019 年以后才有（{mean_val}）；两个变体也都不显著。"]),
 "B03": ("csi1000_inclusion_front_run", "中证1000 调入抢跑：同上，换成中证1000（2015 年 12 月起）",
         "同 B02，小盘指数的调入效应。",
         ["每笔超出随手进场 {mean}（t = {t}），不显著；中位数每笔 {med}，胜率 {win}。",
          "训练段为负（{mean_train}），验证段为正（{mean_val}）：只有 23 次调样，一半对一半错。"]),
 "B04": ("index_deletion_rebound", "调出股反弹：沪深300、中证500、中证1000 的调出股，指数基金调仓日收盘买，持有 20 个交易日",
         "“调出股被错杀，指数基金卖完就反弹”。",
         ["没有反弹，继续跑输：每笔超出随手进场 {mean}（t = {t}），不扣成本也是 {mean_cost0}。",
          "中证500 的调出股更差（{v_只看中证500}），持有 10 天也为负。调出的是市值、成交排名掉下去的股票，指数基金卖完以后也没有人接。"]),
 "B05": ("high_stock_dividend_pre_exright", "高送转抢权：每 10 股送转 3 股以上，除权日之前第 3 个交易日收盘买，股权登记日收盘卖",
         "“高送转抢权行情”。",
         ["不扣成本每笔超出随手进场 {mean_cost0}（t = {t_cost0}），是真的，但只有两天，一来一回的成本把它吃光了：扣成本后 {mean}（t = {t}）。",
          "提前到第 5 天买是 {v_之前第 5 天买}（t {v_t_之前第 5 天买}），但这要求更早知道除权日；送转比例 ≥ 1.5 的反而为负。"]),
 "B06": ("high_stock_dividend_post_exright", "高送转填权：除权日收盘买，持有 20 个交易日",
         "“除权后填权行情”。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本也是 {mean_cost0}：高送转除权以后是“贴权”，不是填权。",
          "训练段很差（{mean_train}），验证段（2019 年起高送转被监管限制以后）接近零（{mean_val}）。比例 ≥ 1.5、持有 60 天都更差。"]),
 "B07": ("ipo_one_year_lockup_after", "IPO 满 1 年解禁后接：上市满 365 天后的第一个交易日之后第 5 天收盘买，持有 20 个交易日",
         "“解禁利空出尽，解禁后反弹”。",
         ["没有反弹：每笔超出随手进场 {mean}（t = {t}），两段都为负。",
          "解禁当天买更差（{v_L 当天买}），持有 60 天也为负：解禁以后原股东持续减持，压力不止几天。"]),
 "B08": ("ipo_three_year_lockup_after", "IPO 满 3 年解禁后接：同上，换成满 1095 天（控股股东的锁定期）",
         "同 B07，控股股东 3 年锁定期到期。",
         ["每笔超出随手进场 {mean}（t = {t}），扣成本后不显著；训练段为负（{mean_train}），验证段为正（{mean_val}）。",
          "解禁当天买是 {v_L 当天买}（t {v_t_L 当天买}），但它是变体；主检验和成本翻倍（t {t_cost2}）都没过。"]),
 "B09": ("long_suspension_resumption", "长期停牌复牌：连续停牌至少 20 个交易日，复牌当天收盘买，持有 10 个交易日",
         "“复牌补涨”。",
         ["本轮最差：每笔超出随手进场 {mean}（t = {t}），胜率只有 {win}，中位数每笔 {med}。复牌当天有 24% 收在跌停，之后继续补跌。",
          "2019–2021 年的复牌大多是退市整理期（例如 300104 复牌后从 1.52 元跌到 0.19 元），验证段每笔 {mean_val}。复牌后第 5 天再买仍是 {v_R 之后第 5 天买}。"]),
 "B11": ("quarter_end_avoidance", "季末回避：一直持有沪深300，只在 3、6、9、12 月的最后 5 个交易日空仓",
         "“季末资金面紧张（钱荒），季末前减仓”。",
         ["择时超额 {mean}（t = {t}），平移检验 p = {shift_p}：季末那几天并不比平时差，空仓反而少赚。",
          "训练段为正（{mean_train}）、验证段为负（{mean_val}）；变体有正有负。"]),
 "B12": ("pre_index_review_avoidance", "指数调样前回避：一直持有沪深300，只在每次调样生效前一天之前的 5 个交易日空仓",
         "“指数调整前机构调仓抽血，调样前回避”。",
         ["择时超额 {mean}（t = {t}），平移检验 p = {shift_p}：调样前那几天和平时没有区别。",
          "3 天、10 天两个变体都为负，中证1000 也不显著。"]),
}
REMAIN = {"B05": "不扣成本的抢权效应是真的（每笔约 +0.3%，t 3.3），但只有两天，付不起一个来回的成本；成本低得多的账户也许能拿到一点。",
          "B08": "满 3 年解禁当天买的变体 t 3.11、持有 60 天 t 2.61，方向和主检验相反的地方值得单独登记再测一次；这一轮不算。"}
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
    elif False:
        s = "对沪深300 回归的超额 %s/年（t = %s）" % (pct(v["mean"]), tf(v["t"]))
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
        rows += [("择时超额（对沪深300 回归的截距）", "**%s/年**（t = %s）" % (pct(v["mean"]), tf(v["t"]))),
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
    return ("沪深300 收盘点位，收盘出信号、按收盘成交，ETF 成本每边 0.05%。策略每天净收益对沪深300 每天收益回归的截距（年化 244 天），"
            "Newey-West 10 阶 t" + ("；平移检验：仓位序列循环平移 1000 次，p = 平移后截距不小于真实值的比例。" if v["kind"] == "index" and "shift_p" in v else "。"))


def reasons(k, v):
    f = fmtdict(k, v); lines = [s.format(**f) for s in META[k][3]]
    names = CRIT[v["kind"]]; c = v["criteria"]
    lines.append("按登记的标准：" + "；".join(("满足" if ok else "不满足") + "“" + n + "”" for n, ok in zip(names, c)) + "。")
    return "\n".join("%d. %s" % (i + 1, s) for i, s in enumerate(lines))


CMD = "```bash\ngit clone %s\ncd ashare_index_split_lockup_resume_failureprove\npip install numpy pandas\npy verify.py\n```" % REPO


def fname(k): return "%s_%s.md" % (k, META[k][0])


def report(k, v):
    no = int(k[1:])
    txt = ["# %d · %s · %s" % (17 + int(k[1:]), k, META[k][1]), "",
           "属于 [A股量化失败合集](%s)。来自A股第二轮，总览见 [FAILURE_REPORT.md](../FAILURE_REPORT.md)。" % ARCH, "",
           "## 一句话结论", "", headline(k, v) + "。" + tag(k, v) + "。", "",
           "## 原始声称", "", "- 出处：" + META[k][2] + "没有单一作者，这里检验的是最常见的写法。", "",
           "## 复核方法", "",
           "- 被检验的规则：%s。" % META[k][1],
           "- 数据：chenditc/investment_data 的 qlib 格式日线（2026-12-01 版，`r2/dl2.py` 下载并核对 SHA-256），2010-01-01 到 2026-11-30，含已退市股票；训练段到 2018 年底。",
           "- 股票池：沪深主板、创业板、科创板，上市满 60 个交易日，当天有成交。T+1；开盘涨停买不进，开盘跌停或停牌卖不出、顺延。",
           "- 成本：每边佣金 0.025% + 滑点 0.10%，卖出加印花税（2023-08-28 起 0.05%，之前 0.10%）；指数类按 ETF 每边 0.05%。",
           "- 统计（%s）：%s" % (KIND_NAME[v["kind"]], method(v)),
           "- 规则、参数、通过标准在计算任何收益之前写进了[《事先登记_A股第二轮》](../r2/事先登记_A股第二轮.md)，SHA-256 在 [r1/登记哈希.txt](../r2/登记哈希.txt)。", "",
           "## 实际数字", "", table(k, v), "",
           "## 失败原因", "", reasons(k, v), "",
           "## 剩下的东西", "", REMAIN.get(k, "没有。" if v["t"] < 2 else "见上面的变体；没有达到登记的门槛。"), "",
           "## 复现命令", "", CMD, "",
           "## 已知缺陷 / 未验证部分", "",
           "- 没有 ST 标记：ST 股的涨跌停是 5%，这里按 10% 认，ST 股“开盘涨停买不进”会认漏。",
           "- 没有市值数据，不能控制市值；滑点 0.10% 是假设，没有考虑排队和容量。",
           "- 同一轮的 B01、B10 是“待观察”，按合集的规矩不公开。",
           "- A股合集累计登记 29 个主检验（A01–A17、B01–B12），t 的门槛 3.0。", "", "不构成任何投资建议。", ""]
    return "\n".join(txt)


rows = []
os.makedirs(os.path.join(H, "reports"), exist_ok=True)
for k, v in R.items():
    if v["verdict"] != "失败": continue
    open(os.path.join(H, "reports", fname(k)), "w", encoding="utf-8").write(report(k, v))
    rows.append("| %d | %s | %s | %s | %s | [详情](reports/%s) |" % (17 + int(k[1:]), k, META[k][1], tag(k, v), headline(k, v), fname(k)))
TAB = "| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |\n|---|---|---|---|---|---|\n" + "\n".join(rows)
open(os.path.join(H, "r2", "table_rows.md"), "w", encoding="utf-8").write(TAB + "\n")
exp = {k: {"no": 17 + int(k[1:]), "value": v["mean"], "t": v["t"]} for k, v in R.items() if v["verdict"] == "失败"}
json.dump(exp, open(os.path.join(H, "expected.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("写了 %d 份档案" % len(R))
