# -*- coding: utf-8 -*-
"""A股第六轮：py r6.py（算全部，写 results/results6.json）。规则和判定见《事先登记_A股第六轮.md》。
引擎沿用前几轮：engine1.py（开盘买卖的事件、横截面、指数统计）。"""
import json, os
import numpy as np
import pandas as pd
import engine1 as E1
from engine1 import P, D, T, N, VALID, UNIV, CLOSE, T0, idx_stats, ev_stats, xsec, xs_stats, trades_fixed, lag
from common import ETF_SIDE, H, r2

CODES = P["codes"]


def npc_pos(last_day):
    pos = np.zeros(T)
    for y in sorted(set(D.year)):
        s = np.searchsorted(D, pd.Timestamp(y, 3, 1)) - 1               # 2 月最后一个交易日
        e = np.searchsorted(D, pd.Timestamp(y, 3, last_day), side="right") - 1   # 3 月 last_day 或之前最后一个交易日
        if 0 <= s < e < T and D[e].month == 3: pos[s:e] = 1.0
    return pos


def st_flag(win, min_days):
    rc, ref = P["raw_close"], P["ref"]
    with np.errstate(invalid="ignore"):
        at5 = VALID & ((np.abs(rc - r2(ref * 1.05)) < 0.005) | (np.abs(rc - r2(ref * 0.95)) < 0.005))
        big = VALID & (np.abs(rc / ref - 1) > 0.055)
    a = pd.DataFrame(at5.astype(float)).rolling(win, min_periods=1).sum().values
    b = pd.DataFrame(big.astype(float)).rolling(win, min_periods=1).sum().values
    return (a >= min_days) & (b == 0)


def first20(cy_only=False):
    cy = np.array([c.startswith("sz30") for c in CODES]); star = np.array([c.startswith("sh688") or c.startswith("sh689") for c in CODES])
    board = np.zeros((T, N), bool)
    after = D >= pd.Timestamp("2020-08-24")
    board[np.ix_(after, cy)] = True
    if not cy_only: board[:, star] = True
    cu = P["close_up"] & VALID
    prior = np.zeros_like(cu)
    for k in range(1, 6): prior |= lag(cu, k)
    return cu & ~prior & board


def newlow_share():
    C = pd.DataFrame(CLOSE)
    low = (C <= C.rolling(250, min_periods=200).min()).values & UNIV
    return low.sum(1) / np.maximum(UNIV.sum(1), 1)


def event_pos(share, th, n):
    pos = np.zeros(T)
    for t in np.where(share >= th)[0]: pos[t:t + n] = 1.0
    return pos


def main():
    R = {}

    def ix(key, pos, code, variants):
        st = idx_stats(pos, code); st["t_cost2"] = idx_stats(pos, code, side=2 * ETF_SIDE, shift=False)["t"]
        z = idx_stats(pos, code, side=0.0, shift=False); st["mean_cost0"], st["t_cost0"] = z["mean"], z["t"]
        st["variants"] = {k: {kk: idx_stats(*f(), shift=False)[kk] for kk in ("mean", "t")} for k, f in variants.items()}
        st["verdict"], st["criteria"] = E1.verdict(st, st["variants"], True); st["kind"] = "index"; st["code"] = code; R[key] = st
        print(key, st["verdict"], "择时超额 %+.2f%%/年 t %.2f p %s" % (100 * st["mean"], st["t"], st.get("shift_p")), flush=True)

    hs, zz = "sh000300", "sh000852"
    ix("F01", npc_pos(15), hs, {"中证1000": lambda: (npc_pos(15), zz), "3 月 1 日到 10 日": lambda: (npc_pos(10), hs)})

    def xs(key, mk, variants):
        st = xs_stats(*mk(1.0)); st["t_cost2"] = xs_stats(*mk(2.0))["t"]; z = xs_stats(*mk(0.0)); st["mean_cost0"], st["t_cost0"] = z["mean"], z["t"]
        st["variants"] = {k: {kk: xs_stats(*f())[kk] for kk in ("mean", "t")} for k, f in variants.items()}
        st["verdict"], st["criteria"] = E1.verdict(st, st["variants"], False); st["kind"] = "xsec"; R[key] = st
        print(key, st["verdict"], "超额 %+.2f%%/年 t %.2f" % (100 * st["mean"], st["t"]), flush=True)

    zero = np.zeros((T, N))
    f2, f1, f120 = st_flag(60, 2), st_flag(60, 1), st_flag(120, 2)
    print("推断 ST 只数（月末平均，2010 起）", float(np.mean(f2[T0:][::21].sum(1))))
    xs("F02", lambda c: xsec(zero, 1.0, "M", True, extra=f2, cost=c),
       {"至少 1 天": lambda: xsec(zero, 1.0, "M", True, extra=f1), "120 天": lambda: xsec(zero, 1.0, "M", True, extra=f120)})

    def run(key, mk, variants):
        st = ev_stats(mk(1.0)); st["t_cost2"] = ev_stats(mk(2.0))["t"]; z = ev_stats(mk(0.0)); st["mean_cost0"], st["t_cost0"] = z["mean"], z["t"]
        st["variants"] = {k: {kk: ev_stats(f())[kk] for kk in ("mean", "t", "n")} for k, f in variants.items()}
        st["verdict"], st["criteria"] = E1.verdict(st, st["variants"], False); st["kind"] = "event"
        if st["verdict"] == "通过": st["verdict"] = "待观察"
        R[key] = st; print(key, st["verdict"], "超额 %+.3f%% t %.2f n %d" % (100 * st["mean"], st["t"], st["n"]), flush=True)

    s20, s20c = first20(), first20(True)
    run("F03", lambda c: trades_fixed(s20, 1, cost=c), {"只看创业板": lambda: trades_fixed(s20c, 1), "后第 3 天卖": lambda: trades_fixed(s20, 2)})
    sh = newlow_share()
    ix("F04", event_pos(sh, 0.20, 20), zz, {"占比 ≥ 30%": lambda: (event_pos(sh, 0.30, 20), zz), "持有 10 天": lambda: (event_pos(sh, 0.20, 10), zz),
                                            "沪深300": lambda: (event_pos(sh, 0.20, 20), hs)})
    print("创新低占比 ≥20% 的天数", int((sh[T0:] >= 0.2).sum()))
    os.makedirs(os.path.join(H, "results"), exist_ok=True)
    json.dump(R, open(os.path.join(H, "results", "results6.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1,
              default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o))


if __name__ == "__main__":
    main()
