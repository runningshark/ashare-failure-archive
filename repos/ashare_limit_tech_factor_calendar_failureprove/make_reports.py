# -*- coding: utf-8 -*-
"""从 r1/results/results1.json 生成 reports/、FAILURE_REPORT.md、README.md 和 expected.json。数字全部从结果文件读，不手填。"""
import json, os

H = os.path.dirname(os.path.abspath(__file__))
REPO = "https://github.com/runningshark/ashare_limit_tech_factor_calendar_failureprove"
ARCH = "https://github.com/runningshark/ashare-failure-archive"
R = json.load(open(os.path.join(H, "r1", "results", "results1.json"), encoding="utf-8"))

META = {
 "A01": ("limitup_first_board_next_open", "首板次日开盘买：今天首次收在涨停（前 5 天没有），明天开盘买、后天开盘卖",
         "短线课程、自媒体的“首板次日接力”：首板说明有资金点火，第二天开盘上车吃溢价。",
         ["不扣成本也亏：每笔毛收益 {gross}，同期随手进场 {bench}。第二天开盘的价格已经把首板的溢价包含进去了，开盘以后平均往下走。",
          "胜率 {win}，中位数每笔 {med}：大多数是小亏，少数几笔大赚撑起了“首板能赚钱”的印象。"]),
 "A02": ("limitup_two_boards_next_open", "二连板次日开盘买：今天、昨天都收在涨停（前天没有），明天开盘买、后天开盘卖",
         "“连板接力”“打二板”：连板说明有持续的资金，第二天开盘接力。",
         ["比首板更差：每笔毛收益 {gross}，随手进场 {bench}。验证段（2019 年起）比训练段还差。",
          "三连板的变体更差，拿两天也更差：板越高，接力的人越亏。"]),
 "A03": ("limitup_hit_board_optimistic", "打板（首板，按全部成交算）：盘中碰到涨停价就按涨停价买入，明天开盘卖",
         "“打板”：在涨停价排队买入，赌第二天的溢价。",
         ["已经按乐观的“每次都买到”算了，还是每笔 {mean}。真实情况更差：封死的板往往排不到，能买到的多半是炸板的。",
          "只算炸板（收盘没封住）的那些，每笔超额 {v_只算炸板}，这就是“买到的都是炸板”时的结果。"]),
 "A04": ("limitdown_next_open_dip_buy", "跌停次日抄底：今天收在跌停，明天开盘买、后天开盘卖",
         "“跌停次日抄底”“恐慌错杀”：跌停之后有超跌反弹。",
         ["按进场日平均，每天超出随手进场 {mean}。跌停很多的日子（比如 2015、2016 年股灾）第二天全市场反弹，但跌停股反弹得比别的股票少。",
          "连续两个跌停再抄底更差（{v_连续两个跌停}），拿 5 天也更差：跌停之后往往继续跌，不是错杀。"]),
 "A05": ("volume_breakout_20d_high", "放量突破：收盘创 20 日新高、成交额超过前 20 天平均的 2 倍，明天开盘买，拿 5 天",
         "“放量突破新高”：有量有价，主力进场。",
         ["不扣成本也跑输随手进场：每笔毛收益 {gross}，随手进场 {bench}。",
          "60 日新高、3 倍量、拿 10 天三个变体全部为负：条件越严、拿得越久，越差。"]),
 "A06": ("macd_golden_cross", "MACD 金叉：DIF 上穿 DEA 第二天开盘买，下穿第二天开盘卖",
         "最常见的技术指标买卖点。",
         ["每笔净收益 {net} 看起来是正的，但同一段时间随手买 {bench}：赚的是大盘，不是金叉。",
          "胜率只有 {win}，中位数每笔 {med}。零轴上方、零轴下方两个变体都为负。"]),
 "A07": ("ma_5_20_golden_cross", "均线金叉：5 日均线上穿 20 日均线第二天开盘买，下穿第二天开盘卖",
         "“均线金叉买、死叉卖”。",
         ["每笔净收益 {net}，同期随手买 {bench}：均线金叉选出来的股票比随手买的差。",
          "胜率 {win}；10 日 / 60 日均线的变体更差（{v_10 / 60 日}）。"]),
 "A08": ("low_price_stocks", "低价股：每月买原始股价最低的 10%",
         "“低价股涨得多”“便宜股票有空间”。",
         ["扣成本后年化 {ann}，等权全市场 {bench_ann}，超额 {mean}，t 只有 {t}：和随手买全市场分不出来。",
          "训练段为正、验证段为负；最大回撤 {mdd}。"]),
 "A09": ("short_term_reversal_20d", "短期反转：每周买过去 20 个交易日跌得最多的 10%",
         "“跌多了就涨”“买超跌股”。学术上A股的一个月反转是有的（多空、零成本）。",
         ["不扣成本超出等权 {mean_cost0}（t = {t_cost0}），本来就不显著；每年换手 {turnover} 倍，扣成本后变成 {mean}。",
          "用 5 天的更差（{v_5 天}），改成每月调也是负的（{v_每月}）。只做多跌得最多的那一组，拿不到“多空”里做空那一半的收益。"]),
 "A10": ("momentum_12_1", "中期动量：每月买过去 12 个月（跳过最近 1 个月）涨得最多的 10%",
         "美股最有名的因子之一，“强者恒强”。",
         ["A股里方向是反的：超出等权 {mean}（t = {t}），训练段、验证段都为负。",
          "6 个月的变体更差（{v_6 个月}）。最大回撤 {mdd}。"]),
 "A11": ("near_52_week_high", "52 周新高：每月买收盘价离过去 250 天最高价最近的 10%",
         "George 和 Hwang（2004）的 52 周新高动量；A股里也叫“新高股”。",
         ["超出等权 {mean}（t = {t}），两段都为负。",
          "120 天的变体更差（{v_120 天}）。和中期动量一样，A股里追强势股不赚钱。"]),
 "A12": ("low_volatility", "低波动：每月买过去 60 天波动最小的 10%",
         "低波动异象（Ang 等 2006；Frazzini 和 Pedersen 2014），各类“红利低波”产品的卖点。",
         ["扣成本后年化 {ann}，等权全市场 {bench_ann}，超额 {mean}（t = {t}）：没有跑赢随手买。",
          "低波动的股票偏大盘，等权全市场偏小盘，这里的比较可能让小盘占了便宜；换成和大盘指数比结论可能不同（这一轮没登记，不算）。"]),
 "A13": ("volume_surge", "放量：每周买最近 5 天成交额 ÷ 最近 60 天成交额最大的 10%",
         "“放量就是有主力”“量在价先”。",
         ["本轮最差：超出等权 {mean}（t = {t}），扣成本后年化 {ann}，最大回撤 {mdd}。",
          "每年换手 {turnover} 倍，但主要不是成本：不扣成本也是 {mean_cost0}（t = {t_cost0}），放量的股票之后本来就跑输。每月调、20% 两个变体也都大幅为负。"]),
 "A14": ("csi300_ma20_timing", "沪深300 20 日均线择时：收盘在 20 日均线上方就持有，否则空仓",
         "“站上 20 日线持股，跌破离场”。",
         ["择时超额 {mean}（t = {t}），平移检验 p = {shift_p}：和随便挑一半日子持有差不多。训练段为正，验证段为负。",
          "年化 {ann}，一直持有沪深300 {idx_ann}；回撤从 {idx_mdd} 降到 {mdd}，是因为一半时间空仓，不是信号好。变体里中证1000 的 t 是 {v_t_中证1000}，没到门槛。"]),
 "A15": ("spring_festival_pre_holiday", "春节红包行情：只在春节前 5 个交易日持有沪深300",
         "“春节前红包行情”“持股过节”。",
         ["择时超额 {mean}（t = {t}），平移检验 p = {shift_p}：有一点，但 17 年只有 17 次，远到不了门槛。",
          "验证段（2019 年起）t 只有 {t_val}；晚一天进场就只剩 {v_晚一天}。"]),
 "A16": ("post_holiday_opening_rally", "节后开门红：长假前最后一天收盘买沪深300，节后第 3 天收盘卖",
         "“节后开门红”。",
         ["择时超额 {mean}（t = {t}），训练段为正、验证段为负。",
          "节后第 1 天卖是负的（{v_节后第 1 天卖}）。中证1000 的变体 t = {v_t_中证1000}，看起来像有东西，但它是变体、不是事先登记的主检验，主检验没过。"]),
 "A17": ("csi300_etf_grid", "沪深300 ETF 网格：底仓 50%，每涨 3% 减 10%、每跌 3% 加 10%，每年重设锚点",
         "券商 APP 的“网格交易”“条件单”，宣传“震荡市稳赚差价”。",
         ["对沪深300 回归的超额 {mean}（t = {t}）：差价没赚到，平均仓位 {exposure}，等于拿一半沪深300。",
          "年化 {ann}，沪深300 {idx_ann}。2%、5% 格、中证1000 的变体都为负；锚点不重设的变体 {v_锚点不重设}，很小。"]),
}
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
    elif k == "A17":
        s = "对沪深300 回归的超额 %s/年（t = %s）" % (pct(v["mean"]), tf(v["t"]))
    else:
        s = "择时超额 %s/年（t = %s）" % (pct(v["mean"]), tf(v["t"]))
    s += "；训练段 / 验证段 t %s / %s" % (tf(v["t_train"]), tf(v["t_val"]))
    if "shift_p" in v: s += "；平移检验 p = %.3f" % v["shift_p"]
    return s


def tag(k, v):
    if k == "A03": return "确认失败（乐观成交也亏）"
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
        return ("每笔交易扣成本后的收益，减去同一段时间（同样的开盘到开盘）全股票池等权的收益，叫“超出随手进场”。同一天进场的几笔先平均，"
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


CMD = "```bash\ngit clone %s\ncd ashare_limit_tech_factor_calendar_failureprove\npip install numpy pandas\npy verify.py\n```" % REPO


def fname(k): return "%s_%s.md" % (k, META[k][0])


def report(k, v):
    no = int(k[1:])
    txt = ["# %s · %s" % (k, META[k][1]), "",
           "属于 [A股量化失败合集](%s)。来自A股第一轮，总览见 [FAILURE_REPORT.md](../FAILURE_REPORT.md)。" % ARCH, "",
           "## 一句话结论", "", headline(k, v) + "。" + tag(k, v) + "。", "",
           "## 原始声称", "", "- 出处：" + META[k][2] + "没有单一作者，这里检验的是最常见的写法。", "",
           "## 复核方法", "",
           "- 被检验的规则：%s。" % META[k][1],
           "- 数据：chenditc/investment_data 的 qlib 格式日线（2026-12-01 版，`r1/dl1.py` 下载并核对 SHA-256），2010-01-01 到 2026-11-30，含已退市股票；训练段到 2018 年底。",
           "- 股票池：沪深主板、创业板、科创板，上市满 60 个交易日，当天有成交。T+1；开盘涨停买不进，开盘跌停或停牌卖不出、顺延。",
           "- 成本：每边佣金 0.025% + 滑点 0.10%，卖出加印花税（2023-08-28 起 0.05%，之前 0.10%）；指数类按 ETF 每边 0.05%。",
           "- 统计（%s）：%s" % (KIND_NAME[v["kind"]], method(v)),
           "- 规则、参数、通过标准在计算任何收益之前写进了[《事先登记_A股第一轮》](../r1/事先登记_A股第一轮.md)，SHA-256 在 [r1/登记哈希.txt](../r1/登记哈希.txt)。", "",
           "## 实际数字", "", table(k, v), "",
           "## 失败原因", "", reasons(k, v), "",
           "## 剩下的东西", "", "没有。" if v["t"] < 2 else "见上面的变体；没有达到登记的门槛。", "",
           "## 复现命令", "", CMD, "",
           "## 已知缺陷 / 未验证部分", "",
           "- 没有 ST 标记：ST 股的涨跌停是 5%，这里按 10% 认，ST 股“开盘涨停买不进”会认漏。",
           "- 没有市值数据，不能控制市值；滑点 0.10% 是假设，没有考虑排队和容量。",
           "- 累计登记 17 个主检验（编号 A01–A17），t 的门槛 3.0。", "", "不构成任何投资建议。", ""]
    return "\n".join(txt)


rows = []
os.makedirs(os.path.join(H, "reports"), exist_ok=True)
for k, v in R.items():
    open(os.path.join(H, "reports", fname(k)), "w", encoding="utf-8").write(report(k, v))
    rows.append("| %d | %s | %s | %s | %s | [详情](reports/%s) |" % (int(k[1:]), k, META[k][1], tag(k, v), headline(k, v), fname(k)))
TAB = "| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |\n|---|---|---|---|---|---|\n" + "\n".join(rows)
open(os.path.join(H, "r1", "table_rows.md"), "w", encoding="utf-8").write(TAB + "\n")
exp = {k: {"no": int(k[1:]), "value": v["mean"], "t": v["t"]} for k, v in R.items()}
json.dump(exp, open(os.path.join(H, "expected.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("写了 %d 份档案" % len(R))
