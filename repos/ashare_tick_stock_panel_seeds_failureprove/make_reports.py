# -*- coding: utf-8 -*-
"""从 r1/results/results1.json 生成 reports/、FAILURE_REPORT.md、README.md 和 expected.json。数字全部从结果文件读，不手填。"""
import json, os

H = os.path.dirname(os.path.abspath(__file__))
REPO = "https://github.com/runningshark/ashare_tick_stock_panel_seeds_failureprove"
ARCH = "https://github.com/runningshark/ashare-failure-archive"
R = json.load(open(os.path.join(H, "r12", "results", "results12.json"), encoding="utf-8"))

META = {
 "L01": ("oversold_reversal", "tick-stock-panel 超卖反转：RSI14 < 30、涨幅 > 1%、站上 5 日均线，次日开盘买；下穿 20 日均线、−5% 止损或 15 天离场",
         "tick-stock-panel（shy3130/tick-stock-panel，GitHub 上几千星的A股自托管量化工作台，提交 a8d1ae5）的内置策略“超卖反转”（老版本内置、新版本作为种子补回），条件照抄对方代码；对方没有给收益数字。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "胜率 {win}，中位数每笔 {med}。 固定持有 5 天（{v_固定持有 5 天}）、不设止损（{v_不设止损}）两个变体也都为负：问题出在进场信号本身，不是离场或止损的设置。"]),
 "L02": ("new_60d_low_reversal", "tick-stock-panel 60 日新低反转：收盘创 60 日新低但收阳、量比 ≥ 1.5，次日开盘买；下穿 20 日均线、−6% 或 15 天离场",
         "tick-stock-panel（shy3130/tick-stock-panel，GitHub 上几千星的A股自托管量化工作台，提交 a8d1ae5）的内置策略“60 日新低反转”（老版本内置、新版本作为种子补回），条件照抄对方代码；对方没有给收益数字。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "每笔净收益 {net}、胜率 {win}，看起来不错，但这些日子多在大跌之后的反弹里，同期随手买 {bench}。 固定持有 5 天（{v_固定持有 5 天}）、不设止损（{v_不设止损}）两个变体也都为负：问题出在进场信号本身，不是离场或止损的设置。"]),
 "L03": ("long_lower_shadow", "tick-stock-panel 长下影反击：5 日跌 5% 以上后收长下影、放量、收在当天上半部，次日开盘买；跌破 5 日均线、−5% 或 10 天离场",
         "tick-stock-panel（shy3130/tick-stock-panel，GitHub 上几千星的A股自托管量化工作台，提交 a8d1ae5）的内置策略“长下影反击”（老版本内置、新版本作为种子补回），条件照抄对方代码；对方没有给收益数字。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "胜率 {win}，中位数每笔 {med}。 固定持有 5 天（{v_固定持有 5 天}）、不设止损（{v_不设止损}）两个变体也都为负：问题出在进场信号本身，不是离场或止损的设置。"]),
 "L04": ("macd_below_zero_revival", "tick-stock-panel MACD 零轴下复苏：股价创 20 日新低而 DIF 比 10 天前高（底背离），次日开盘买；DIF 上穿 0、−6% 或 20 天离场",
         "tick-stock-panel（shy3130/tick-stock-panel，GitHub 上几千星的A股自托管量化工作台，提交 a8d1ae5）的内置策略“MACD 零轴下复苏”（老版本内置、新版本作为种子补回），条件照抄对方代码；对方没有给收益数字。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "胜率 {win}，中位数每笔 {med}。 固定持有 5 天（{v_固定持有 5 天}）、不设止损（{v_不设止损}）两个变体也都为负：问题出在进场信号本身，不是离场或止损的设置。"]),
 "L05": ("near_limit_up_chase", "tick-stock-panel 逼近涨停：涨幅 > 7% 且离涨停 3% 以内，次日开盘买；下穿 20 日均线、−5% 或 5 天离场",
         "tick-stock-panel（shy3130/tick-stock-panel，GitHub 上几千星的A股自托管量化工作台，提交 a8d1ae5）的内置策略“逼近涨停”（老版本内置、新版本作为种子补回），条件照抄对方代码；对方没有给收益数字。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "本轮最差之一：胜率 {win}，中位数每笔 {med}。和第一轮的首板次日、第八轮的海龟突破一样，追强势第二天开盘就兑现完了。 固定持有 5 天（{v_固定持有 5 天}）、不设止损（{v_不设止损}）两个变体也都为负：问题出在进场信号本身，不是离场或止损的设置。"]),
 "L06": ("strong_gap_open", "tick-stock-panel 强势高开：高开 3% 以上、收阳、涨幅 > 3%，次日开盘买；下穿 20 日均线、−5% 或 10 天离场",
         "tick-stock-panel（shy3130/tick-stock-panel，GitHub 上几千星的A股自托管量化工作台，提交 a8d1ae5）的内置策略“强势高开”（老版本内置、新版本作为种子补回），条件照抄对方代码；对方没有给收益数字。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "胜率只有 {win}，中位数每笔 {med}。高开强势的股票第二天开盘以后往下走。 固定持有 5 天（{v_固定持有 5 天}）、不设止损（{v_不设止损}）两个变体也都为负：问题出在进场信号本身，不是离场或止损的设置。"]),
 "L07": ("oversold_bounce", "tick-stock-panel 超卖抄底：RSI14 < 30、收阳、量比 ≥ 1.2，次日开盘买；下穿 20 日均线、−5% 或 15 天离场",
         "tick-stock-panel（shy3130/tick-stock-panel，GitHub 上几千星的A股自托管量化工作台，提交 a8d1ae5）的内置策略“超卖抄底”（老版本内置、新版本作为种子补回），条件照抄对方代码；对方没有给收益数字。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "每笔净收益 {net}、胜率 {win}，看起来不错，但同期随手买 {bench}：赚的是超跌后的整体反弹。 固定持有 5 天（{v_固定持有 5 天}）、不设止损（{v_不设止损}）两个变体也都为负：问题出在进场信号本身，不是离场或止损的设置。"]),
 "L08": ("pullback_ma20_bounce", "tick-stock-panel 回踩 20 日线：均线多头排列、收盘在 20 日线 ±2% 内且收涨，次日开盘买；跌破 20 日线、5/20 死叉、−5% 或 15 天离场",
         "tick-stock-panel（shy3130/tick-stock-panel，GitHub 上几千星的A股自托管量化工作台，提交 a8d1ae5）的内置策略“回踩 20 日线”（老版本内置、新版本作为种子补回），条件照抄对方代码；对方没有给收益数字。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "胜率 {win}，中位数每笔 {med}。 固定持有 5 天（{v_固定持有 5 天}）、不设止损（{v_不设止损}）两个变体也都为负：问题出在进场信号本身，不是离场或止损的设置。"]),
 "L09": ("volume_ma20_breakout", "tick-stock-panel 放量站上 20 日线：收盘上穿 20 日均线、量比 ≥ 2、收阳，次日开盘买；下穿 20 日线、−6% 或 15 天离场",
         "tick-stock-panel（shy3130/tick-stock-panel，GitHub 上几千星的A股自托管量化工作台，提交 a8d1ae5）的内置策略“放量站上 20 日线”（老版本内置、新版本作为种子补回），条件照抄对方代码；对方没有给收益数字。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "胜率 {win}，中位数每笔 {med}。 固定持有 5 天（{v_固定持有 5 天}）、不设止损（{v_不设止损}）两个变体也都为负：问题出在进场信号本身，不是离场或止损的设置。"]),
 "L10": ("ma_squeeze_breakout", "tick-stock-panel 均线粘合突破：5/10/20 日均线粘合 5 天后放量收在三线之上，次日开盘买；跌破 10 日线、−6% 或 15 天离场",
         "tick-stock-panel（shy3130/tick-stock-panel，GitHub 上几千星的A股自托管量化工作台，提交 a8d1ae5）的内置策略“均线粘合突破”（老版本内置、新版本作为种子补回），条件照抄对方代码；对方没有给收益数字。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "胜率 {win}，中位数每笔 {med}。 固定持有 5 天（{v_固定持有 5 天}）、不设止损（{v_不设止损}）两个变体也都为负：问题出在进场信号本身，不是离场或止损的设置。"]),
 "L11": ("low_volatility_leader", "tick-stock-panel 低波动龙头：20 日涨幅为正、年化波动 < 30%、在 20 日线上方，次日开盘买；下穿 20 日线、−5% 或 30 天离场",
         "tick-stock-panel（shy3130/tick-stock-panel，GitHub 上几千星的A股自托管量化工作台，提交 a8d1ae5）的内置策略“低波动龙头”（老版本内置、新版本作为种子补回），条件照抄对方代码；对方没有给收益数字。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "胜率 {win}，中位数每笔 {med}。 固定持有 5 天（{v_固定持有 5 天}）、不设止损（{v_不设止损}）两个变体也都为负：问题出在进场信号本身，不是离场或止损的设置。"]),
 "L12": ("platform_breakout", "tick-stock-panel 平台突破：前 10 天振幅 ≤ 8%、收盘突破平台上沿、量比 ≥ 1.5，次日开盘买；跌破 20 日线、−6% 或 15 天离场",
         "tick-stock-panel（shy3130/tick-stock-panel，GitHub 上几千星的A股自托管量化工作台，提交 a8d1ae5）的内置策略“平台突破”（老版本内置、新版本作为种子补回），条件照抄对方代码；对方没有给收益数字。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "胜率 {win}，中位数每笔 {med}。 固定持有 5 天（{v_固定持有 5 天}）、不设止损（{v_不设止损}）两个变体也都为负：问题出在进场信号本身，不是离场或止损的设置。"]),
 "L13": ("shrink_pullback_support", "tick-stock-panel 缩量回踩支撑：缩量回到 20 日线 ±2%、在 60 日线上方、20 日涨幅为正，次日开盘买；下穿 20 日线、−5% 或 20 天离场",
         "tick-stock-panel（shy3130/tick-stock-panel，GitHub 上几千星的A股自托管量化工作台，提交 a8d1ae5）的内置策略“缩量回踩支撑”（老版本内置、新版本作为种子补回），条件照抄对方代码；对方没有给收益数字。",
         ["每笔超出随手进场 {mean}（t = {t}），不扣成本是 {mean_cost0}；训练段 {mean_train}、验证段 {mean_val}，两段都为负。", "胜率 {win}，中位数每笔 {med}。 固定持有 5 天（{v_固定持有 5 天}）、不设止损（{v_不设止损}）两个变体也都为负：问题出在进场信号本身，不是离场或止损的设置。"]),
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


CMD = "```bash\ngit clone %s\ncd ashare_tick_stock_panel_seeds_failureprove\npip install numpy pandas\npy verify.py\n```" % REPO


def fname(k): return "%s_%s.md" % (k, META[k][0])


def report(k, v):
    no = int(k[1:])
    txt = ["# %d · %s · %s" % (86 + int(k[1:]), k, META[k][1]), "",
           "属于 [A股量化失败合集](%s)。来自A股第十二轮，总览见 [FAILURE_REPORT.md](../FAILURE_REPORT.md)。" % ARCH, "",
           "## 一句话结论", "", headline(k, v) + "。" + tag(k, v) + "。", "",
           "## 原始声称", "", "- 出处：" + META[k][2] + "", "",
           "## 复核方法", "",
           "- 被检验的规则：%s。" % META[k][1],
           "- 数据：chenditc/investment_data 的 qlib 格式日线（2026-12-01 版，`r12/dl12.py` 下载并核对 SHA-256），2010-01-01 到 2026-11-30，含已退市股票；训练段到 2018 年底。",
           "- 股票池：沪深主板、创业板、科创板，上市满 60 个交易日，当天有成交。T+1；开盘涨停买不进，开盘跌停或停牌卖不出、顺延。",
           "- 成本：每边佣金 0.025% + 滑点 0.10%，卖出加印花税（2023-08-28 起 0.05%，之前 0.10%）；指数类按 ETF 每边 0.05%。",
           "- 统计（%s）：%s" % (KIND_NAME[v["kind"]], method(v)),
           "- 规则、参数、通过标准在计算任何收益之前写进了[《事先登记_A股第十二轮》](../r12/事先登记_A股第十二轮.md)，SHA-256 在 [r1/登记哈希.txt](../r12/登记哈希.txt)。", "",
           "## 实际数字", "", table(k, v), "",
           "## 失败原因", "", reasons(k, v), "",
           "## 剩下的东西", "", REMAIN.get(k, "没有。" if v["t"] < 2 else "见上面的变体；没有达到登记的门槛。"), "",
           "## 复现命令", "", CMD, "",
           "## 已知缺陷 / 未验证部分", "",
           "- 没有 ST 标记：ST 股的涨跌停是 5%，这里按 10% 认，ST 股“开盘涨停买不进”会认漏。",
           "- 没有市值数据，不能控制市值；滑点 0.10% 是假设，没有考虑排队和容量。",
           EXTRA.get(k, ""),
           "- 对方用自己的回测引擎，成交价可能是当天收盘或次日开盘，这里统一用次日开盘；对方还按打分只取前 100 名，这里取全部满足条件的。这一轮登记的 13 条全部失败。",
           "- A股合集累计登记 99 个主检验（A01–L13），t 的门槛 3.3。", "", "不构成任何投资建议。", ""]
    return "\n".join(txt)


rows = []
os.makedirs(os.path.join(H, "reports"), exist_ok=True)
for k, v in R.items():
    if v["verdict"] != "失败": continue
    open(os.path.join(H, "reports", fname(k)), "w", encoding="utf-8").write(report(k, v))
    rows.append("| %d | %s | %s | %s | %s | [详情](reports/%s) |" % (86 + int(k[1:]), k, META[k][1], tag(k, v), headline(k, v), fname(k)))
TAB = "| # | 编号 | 规则 | 结论 | 关键数字 | 档案 |\n|---|---|---|---|---|---|\n" + "\n".join(rows)
open(os.path.join(H, "r12", "table_rows.md"), "w", encoding="utf-8").write(TAB + "\n")
exp = {k: {"no": 86 + int(k[1:]), "value": v["mean"], "t": v["t"]} for k, v in R.items() if v["verdict"] == "失败"}
json.dump(exp, open(os.path.join(H, "expected.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("写了 %d 份档案" % len(R))
