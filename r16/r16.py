# -*- coding: utf-8 -*-
"""A股第十六轮：可转债（双低、低溢价、下修、强赎、新债上市）。先 py dl16.py 下载数据，再 py r16.py（写 results/results16.json）。
规则见《事先登记_A股第十六轮.md》。P04（正股）的成本、涨跌停、统计量沿用前几轮（engine1）。"""
import json, os, gzip, gc
import numpy as np
import pandas as pd
import engine1 as E1
from engine1 import P, D, T, N, VALID, UNIV, CLOSE, LASTV, STAMP, T0, TS, ev_stats
from common import H, COMM, SLIP, nw_t, maxdd

E1.THR = 3.4
CODES = list(P["codes"]); CIDX = {c: i for i, c in enumerate(CODES)}
EM = os.path.join(H, "data", "em")
np.seterr(invalid="ignore", divide="ignore")
CUM_CC = np.concatenate([[0.0], np.cumsum(np.log1p(E1.BENCH_CC))])
for _k in ("raw_open", "raw_high", "raw_low", "raw_close", "up", "dn", "ref", "touch_up", "high", "low", "factor"):
    P.pop(_k, None)
gc.collect()
MAIN = np.array([c.startswith("sh60") or c.startswith("sz00") for c in CODES])
DPOS = {d: i for i, d in enumerate(D)}
CB_SIDE = 0.001          # 转债每边成本


def rows(name):
    with gzip.open(os.path.join(EM, name), "rt", encoding="utf-8") as f:
        for l in f:
            yield json.loads(l)


def tidx(day):
    k = int(np.searchsorted(D, pd.Timestamp(day[:10])))
    return k if k < T else None


def code_of(s):
    s = str(s)
    return ("sh" if s.startswith("6") else "sz") + s


# ---------------------------------------------------------------- 转债面板
INFO = {r["SECURITY_CODE"]: r for r in rows("cblist.jsonl.gz")}
# 只用东方财富可转债列表里的公开可转债（第一次运行发现历史数据里混有可交换债、私募债，价格有明显错误，见 FAILURE_REPORT）
BONDS = sorted({r["ZCODE"] for r in rows("kzz.jsonl.gz")} & {c for c, r in INFO.items() if r.get("LISTING_DATE") and not c.startswith("404")})   # 404 开头是退市后的转让代码
BI = {b: i for i, b in enumerate(BONDS)}; NB = len(BONDS)
PX = np.full((T, NB), np.nan); PREM = np.full((T, NB), np.nan)
for r in rows("kzz.jsonl.gz"):
    t = DPOS.get(pd.Timestamp(r["DATE"][:10]))
    if r["ZCODE"] not in BI or t is None or r["FCLOSE"] is None or r["FCLOSE"] < 20: continue   # 低于 20 元的价格当作数据错误
    b = BI[r["ZCODE"]]; PX[t, b] = r["FCLOSE"]
    if r["SWAPOR"] is not None: PREM[t, b] = r["SWAPOR"]
PXF = pd.DataFrame(PX).ffill().values
RB = np.vstack([np.zeros(NB), PXF[1:] / PXF[:-1] - 1]); RB[~np.isfinite(RB)] = 0.0
NOBS = np.cumsum(np.isfinite(PX), axis=0)
ELIG = np.isfinite(PX) & (NOBS >= 6)                                 # 上市满 5 个交易日（第 6 个有价格的日子起）
for b, code in enumerate(BONDS):
    inf = INFO.get(code)
    if not inf: continue
    if inf.get("EXPIRE_DATE"):
        ELIG[:, b] &= np.asarray(pd.Timestamp(inf["EXPIRE_DATE"][:10]) - D > pd.Timedelta(days=30))
    if inf.get("EXECUTE_REASON_SH") == "4" and inf.get("NOTICE_DATE_SH"):
        ELIG[:, b] &= np.asarray(D < pd.Timestamp(inf["NOTICE_DATE_SH"][:10]))
# 基准：昨天在可交易池里的转债，今天的等权收益
BENCH = np.zeros(T)
for t in range(1, T):
    m = ELIG[t - 1]
    if m.sum(): BENCH[t] = RB[t, m].mean()
CUMB = np.concatenate([[0.0], np.cumsum(np.log1p(BENCH))])


def cb_xsec(score, k, freq="W", maxpx=None, cost=1.0):
    s = pd.Series(np.arange(T), index=D)
    key = D.to_period("M") if freq == "M" else D.to_period("W-FRI")
    rd = set(s.groupby(key).max().values)
    w = np.zeros(NB); net = BENCH.copy(); turn = np.zeros(T); held = np.zeros(T, bool)
    for t in range(1, T):
        if held[t - 1] or w.sum() > 0:
            g = float(w @ RB[t]); net[t] = g
            w = w * (1 + RB[t]) / (1 + g) if 1 + g > 0 else w
            held[t] = True
        if (t - 1) in rd:                                             # 昨天收盘排序，今天收盘成交
            r = t - 1; ok = ELIG[r] & ELIG[t] & np.isfinite(score[r])
            if maxpx is not None: ok &= PX[r] <= maxpx
            if ELIG[r].sum() < 30 or ok.sum() < k:
                tw = np.zeros(NB)
            else:
                idx = np.where(ok)[0]; o = idx[np.argsort(score[r, idx], kind="stable")[:k]]
                tw = np.zeros(NB); tw[o] = 1.0 / k
            dw = np.abs(tw - w).sum()
            net[t] -= cost * CB_SIDE * dw; turn[t] = dw / 2; w = tw
            if tw.sum() == 0: held[t] = False
    net = np.where(held | (turn > 0), net, BENCH)
    return net, BENCH, turn


def cb_stats(net, bench, turn):
    ex = net - bench; sl = slice(T0, T - 1)
    def part(a, b):
        z = ex[a:b]; return float(z.mean() * 244), float(nw_t(z))
    mtr, ttr = part(T0, TS); mva, tva = part(TS, T - 1)
    first = int(np.argmax(np.abs(ex) > 0)); yrs = (T - 1 - max(first, T0)) / 244
    act = slice(max(first, T0), T - 1)
    return dict(mean=float(ex[sl].mean() * 244), t=float(nw_t(ex[sl])), mean_train=mtr, t_train=ttr, mean_val=mva, t_val=tva,
                ann=float(np.prod(1 + net[act]) ** (1 / yrs) - 1), bench_ann=float(np.prod(1 + bench[act]) ** (1 / yrs) - 1),
                mdd=maxdd(net[act]), turnover=float(turn[act].sum() / yrs), start=str(D[max(first, T0)].date()))


def cb_events(ev, hold, cost=1.0):
    """ev: [(进场位置 e, 转债 b)]，e 收盘买，e+hold 收盘卖（之前退市就按最后价格）。"""
    out = []
    for e, b in ev:
        if e >= T - 1 or not np.isfinite(PX[e, b]): continue
        x = min(e + hold, T - 1)
        g = PXF[x, b] / PX[e, b] - 1
        net = (1 + g) * (1 - cost * CB_SIDE) / (1 + cost * CB_SIDE) - 1
        out.append((e, b, x, g, net, np.expm1(CUMB[x + 1] - CUMB[e + 1])))
    return np.array(out) if out else np.zeros((0, 6))


def trades_cc(ev, cost=1.0):
    """正股：t 收盘买（收盘涨停买不进），计划 x0 收盘卖（收盘跌停或停牌顺延）。同前几轮。"""
    out = []
    for t, j, x0 in ev:
        if t < T0 - 30 or t >= T - 1 or x0 <= t: continue
        if not UNIV[t, j] or not VALID[t, j] or P["close_up"][t, j]: continue
        x = None
        for k in range(21):
            y = x0 + k
            if y >= T: break
            if y > LASTV[j]: x, px = y, CLOSE[LASTV[j], j]; break
            if VALID[y, j] and not P["close_dn"][y, j]: x, px = y, P["close"][y, j]; break
        else:
            x, px = y, CLOSE[y, j]
        if x is None: continue
        g = px / P["close"][t, j] - 1
        net = (1 + g) * (1 - cost * (COMM + SLIP + STAMP[x])) / (1 + cost * (COMM + SLIP)) - 1
        out.append((t, j, x, g, net, np.expm1(CUM_CC[x] - CUM_CC[t])))
    return np.array(out) if out else np.zeros((0, 6))


def downward():
    """集思录下修记录 -> [(生效日位置, 转债, 是否到底)]"""
    out = set()
    for r in rows("jsl_adj.jsonl.gz"):
        c = r["cells"]; b = BI.get(r["bond"])
        if b is None or len(c) < 6: continue
        try: new, floor = float(c[3]), float(c[5])
        except ValueError: floor = np.nan; new = np.nan
        e = tidx(c[4]) if c[4][:2] in ("19", "20") else None
        if e is None: continue
        out.add((e, b, bool(np.isfinite(floor) and abs(new - floor) < 0.006)))
    return sorted(out)


NAMES = {"P01": "双低轮动", "P02": "低溢价率", "P03": "下修后买入", "P04": "强赎登记日后买正股", "P05": "新债上市首日买入"}


def main():
    R = {}
    print("转债", NB, "只；可交易池平均", int(ELIG[T0:].sum(1).mean()), "只；第一次 ≥30 只",
          D[int(np.argmax(ELIG.sum(1) >= 30))].date(), flush=True)

    def xs(key, score):
        mk = lambda c=1.0, k=20, f="W", mp=None: cb_xsec(score, k, f, mp, c)
        st = cb_stats(*mk()); st["t_cost2"] = cb_stats(*mk(2.0))["t"]; z = cb_stats(*mk(0.0)); st["mean_cost0"], st["t_cost0"] = z["mean"], z["t"]
        V = {"10 只": lambda: mk(k=10), "每月": lambda: mk(f="M"), "剔除价格 > 130": lambda: mk(mp=130)}
        st["variants"] = {k: {kk: cb_stats(*f())[kk] for kk in ("mean", "t")} for k, f in V.items()}
        st["verdict"], st["criteria"] = E1.verdict(st, st["variants"], False); st["kind"] = "cb_xsec"; st["name"] = NAMES[key]; R[key] = st
        print(key, NAMES[key], st["verdict"], "超额 %+.2f%%/年 t %.2f 训练 %.2f 验证 %.2f 起 %s 年化 %.1f%% 基准 %.1f%%" % (
            100 * st["mean"], st["t"], st["t_train"], st["t_val"], st["start"], 100 * st["ann"], 100 * st["bench_ann"]),
              {k: round(v["t"], 2) for k, v in st["variants"].items()}, flush=True)

    xs("P01", PX + PREM)
    xs("P02", PREM)

    def ev(key, mk, variants, kind="cb_event"):
        st = ev_stats(mk(1.0)); st["t_cost2"] = ev_stats(mk(2.0))["t"]; z = ev_stats(mk(0.0)); st["mean_cost0"], st["t_cost0"] = z["mean"], z["t"]
        st["variants"] = {k: {kk: ev_stats(f())[kk] for kk in ("mean", "t", "n")} for k, f in variants.items()}
        st["verdict"], st["criteria"] = E1.verdict(st, st["variants"], False); st["kind"] = kind; st["name"] = NAMES[key]; R[key] = st
        print(key, NAMES[key], st["verdict"], "超额 %+.3f%% t %.2f 训练 %.2f 验证 %.2f n %d" % (100 * st["mean"], st["t"], st["t_train"], st["t_val"], st["n"]),
              {k: (round(v["t"], 2), v["n"]) for k, v in st["variants"].items()}, flush=True)

    dw = downward(); a = [(e, b) for e, b, f in dw]; fl = [(e, b) for e, b, f in dw if f]
    print("P03 下修事件", len(a), "其中到底", len(fl), flush=True)
    ev("P03", lambda c: cb_events(a, 20, c),
       {"生效后第 5 天买": lambda: cb_events([(e + 5, b) for e, b in a], 20), "持有 60 天": lambda: cb_events(a, 60),
        "只算下修到底": lambda: cb_events(fl, 20)})

    red = []
    for code, inf in INFO.items():
        if inf.get("EXECUTE_REASON_SH") != "4" or not inf.get("RECORD_DATE_SH") or not inf.get("NOTICE_DATE_SH"): continue
        c = code_of(inf["CONVERT_STOCK_CODE"] or "")
        if c not in CIDX: continue
        k = int(np.searchsorted(D, pd.Timestamp(inf["RECORD_DATE_SH"][:10]), side="right")); n = tidx(inf["NOTICE_DATE_SH"])
        if k < T and n is not None: red.append((k, CIDX[c], n))
    print("P04 强赎事件", len(red), flush=True)
    ev("P04", lambda c: trades_cc([(k, j, k + 20) for k, j, n in red], c),
       {"持有 60 天": lambda: trades_cc([(k, j, k + 60) for k, j, n in red]),
        "公告日收盘买": lambda: trades_cc([(n, j, n + 20) for k, j, n in red]),
        "只要主板": lambda: trades_cc([(k, j, k + 20) for k, j, n in red if MAIN[j]])}, kind="event_cc")

    first = []
    for b in range(NB):
        z = np.where(np.isfinite(PX[:, b]))[0]
        if len(z) and D[z[0]] > D[0] + pd.Timedelta(days=30): first.append((int(z[0]), b))
    f130 = [(e, b) for e, b in first if PX[e, b] <= 130]
    print("P05 新债", len(first), flush=True)
    ev("P05", lambda c: cb_events(first, 20, c),
       {"第 5 天买": lambda: cb_events([(e + 4, b) for e, b in first], 20), "持有 60 天": lambda: cb_events(first, 60),
        "首日收盘 ≤ 130": lambda: cb_events(f130, 20)})

    os.makedirs(os.path.join(H, "results"), exist_ok=True)
    json.dump(R, open(os.path.join(H, "results", "results16.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1,
              default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o))


if __name__ == "__main__":
    main()
