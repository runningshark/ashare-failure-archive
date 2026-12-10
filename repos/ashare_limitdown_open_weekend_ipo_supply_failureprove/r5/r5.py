# -*- coding: utf-8 -*-
"""A股第五轮：py r5.py（算全部，写 results/results5.json）。规则和判定见《事先登记_A股第五轮.md》。
引擎沿用前几轮：engine1.py（成本、涨跌停、横截面、指数统计）、r3.py（收盘买卖的事件）。"""
import json, os
import numpy as np
import pandas as pd
import engine1 as E1
from engine1 import P, D, T, N, VALID, UNIV, CLOSE, T0, idx_stats, ev_stats, xsec, xs_stats
from r3 import trades_cc, listing_idx
from common import ETF_SIDE, H


def limitdown_open(k):
    cd = P["close_dn"] & VALID; out = []
    for j in range(N):
        col = cd[:, j]; v = VALID[:, j]; run = 0
        for t in range(T):
            if not v[t]: continue
            if col[t]: run += 1
            else:
                if run >= k: out.append((t, j))
                run = 0
    return out


def qiaoban(red=False):
    m = P["open_dn"] & ~P["close_dn"] & VALID
    if red: m &= P["raw_close"] >= P["ref"]
    tt, jj = np.where(m); return list(zip(tt, jj))


def weekend_pos(start=None):
    pos = np.zeros(T)
    wk = D.to_period("W-SUN")
    for t in range(T - 1):
        if wk[t + 1] != wk[t] and (start is None or D[t] >= pd.Timestamp(start)): pos[t] = 1.0   # 周最后一个交易日收盘持有到下周第一个交易日收盘
    return pos


def ipo_counts(win):
    c = np.zeros(T)
    for j, l in listing_idx().items(): c[l] += 1
    return pd.Series(c).rolling(win, min_periods=1).sum().values


def ipo_pos(win, q):
    n = pd.Series(ipo_counts(win)); thr = n.rolling(750, min_periods=250).quantile(q)
    return np.where(n.values > thr.values, 0.0, 1.0)


def main():
    R = {}

    def run(key, mk, variants):
        st = ev_stats(mk(1.0)); st["t_cost2"] = ev_stats(mk(2.0))["t"]; z = ev_stats(mk(0.0)); st["mean_cost0"], st["t_cost0"] = z["mean"], z["t"]
        st["variants"] = {k: {kk: ev_stats(f())[kk] for kk in ("mean", "t", "n")} for k, f in variants.items()}
        st["verdict"], st["criteria"] = E1.verdict(st, st["variants"], False); st["kind"] = "event"; R[key] = st
        print(key, st["verdict"], "超额 %+.3f%% t %.2f n %d" % (100 * st["mean"], st["t"], st["n"]), flush=True)

    l3, l5 = limitdown_open(3), limitdown_open(5)
    run("E01", lambda c: trades_cc([(t, j, t + 10) for t, j in l3], c),
        {"连续至少 5 个": lambda: trades_cc([(t, j, t + 10) for t, j in l5]), "持有 20 天": lambda: trades_cc([(t, j, t + 20) for t, j in l3])})
    q, qr = qiaoban(), qiaoban(True)
    run("E02", lambda c: trades_cc([(t, j, t + 5) for t, j in q], c),
        {"收盘翻红": lambda: trades_cc([(t, j, t + 5) for t, j in qr]), "持有 10 天": lambda: trades_cc([(t, j, t + 10) for t, j in q])})
    price = np.where(VALID, P["raw_close"], np.nan)

    def xs(key, mk, variants):
        st = xs_stats(*mk(1.0)); st["t_cost2"] = xs_stats(*mk(2.0))["t"]; z = xs_stats(*mk(0.0)); st["mean_cost0"], st["t_cost0"] = z["mean"], z["t"]
        st["variants"] = {k: {kk: xs_stats(*f())[kk] for kk in ("mean", "t")} for k, f in variants.items()}
        st["verdict"], st["criteria"] = E1.verdict(st, st["variants"], False); st["kind"] = "xsec"; R[key] = st
        print(key, st["verdict"], "超额 %+.2f%%/年 t %.2f" % (100 * st["mean"], st["t"]), flush=True)

    xs("E03", lambda c: xsec(price, 0.1, "M", False, cost=c),
       {"20%": lambda: xsec(price, 0.2, "M", False), "每周": lambda: xsec(price, 0.1, "W", False)})

    def ix(key, pos, code, variants):
        st = idx_stats(pos, code); st["t_cost2"] = idx_stats(pos, code, side=2 * ETF_SIDE, shift=False)["t"]
        z = idx_stats(pos, code, side=0.0, shift=False); st["mean_cost0"], st["t_cost0"] = z["mean"], z["t"]
        st["variants"] = {k: {kk: idx_stats(*f(), shift=False)[kk] for kk in ("mean", "t")} for k, f in variants.items()}
        st["verdict"], st["criteria"] = E1.verdict(st, st["variants"], True); st["kind"] = "index"; st["code"] = code; R[key] = st
        print(key, st["verdict"], "择时超额 %+.2f%%/年 t %.2f p %s" % (100 * st["mean"], st["t"], st.get("shift_p")), flush=True)

    hs, zz = "sh000300", "sh000852"
    ix("E04", weekend_pos(), hs, {"中证1000": lambda: (weekend_pos(), zz), "2016 年以后": lambda: (weekend_pos("2016-01-01"), hs)})
    ix("E05", ipo_pos(20, 0.8), zz, {"90% 分位": lambda: (ipo_pos(20, 0.9), zz), "过去 60 天": lambda: (ipo_pos(60, 0.8), zz),
                                     "沪深300": lambda: (ipo_pos(20, 0.8), hs)})
    print("事件数：跌停开板", len(l3), "翘板", len(q))
    os.makedirs(os.path.join(H, "results"), exist_ok=True)
    json.dump(R, open(os.path.join(H, "results", "results5.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1,
              default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o))


if __name__ == "__main__":
    main()
