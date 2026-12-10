# -*- coding: utf-8 -*-
"""A股第十三轮：老版 Sequoia（sngyai/Sequoia，提交 6e289d5）的 7 个选股策略。py r13.py（写 results/results13.json）。
规则见《事先登记_A股第十三轮.md》。成本、涨跌停、统计量沿用第一轮（engine1）。"""
import json, os, gc
import numpy as np
import pandas as pd
import engine1 as E1
from engine1 import P, D, T, N, VALID, UNIV, CLOSE, STAMP, ev_stats, lag, _exit, CUM_OO
from common import H, COMM, SLIP

E1.THR = 3.3
for _k in ("raw_open", "raw_high", "raw_low", "raw_close", "up", "dn", "ref", "touch_up", "close_up", "close_dn", "factor"):
    P.pop(_k, None)
for _k in ("R_OO", "R_CO", "R_CC"):
    setattr(E1, _k, None)
gc.collect()
F = np.float32
O, C, A = (np.where(VALID, P[k], np.nan).astype(F) for k in ("open", "close", "amount"))
V = np.where(VALID, np.load(os.path.join(H, "data", "volume.npy")), np.nan).astype(F)
PC = lag(C, 1)
np.seterr(invalid="ignore", divide="ignore")
CHG = C / PC - 1
Cf = pd.DataFrame(C)
DAYS = np.asarray((D - D[0]).days, dtype=np.int64)


def ma(x, n): return pd.DataFrame(x).rolling(n, min_periods=n).mean().values.astype(F)


def check_volume():
    vm5 = lag(ma(V, 5), 1)
    return (CHG >= 0.02) & (C >= O) & (A >= 200000) & (V / vm5 >= 2)


def keep_increasing():
    m = ma(C, 30)
    return (lag(m, 29) < lag(m, 19)) & (lag(m, 19) < lag(m, 9)) & (lag(m, 9) < m) & (m > 1.2 * lag(m, 29))


def backtrace_ma250():
    m250 = ma(C, 250); out = np.zeros((T, N), bool); W = 60
    for t in range(W - 1, T):
        sl = slice(t - W + 1, t + 1); c, m, v = C[sl], m250[sl], V[sl]
        ok = np.isfinite(c).all(0) & np.isfinite(m).all(0)
        cc = np.where(np.isfinite(c), c, -np.inf)
        hi = np.argmax(cc, axis=0)                                       # 第一次出现的最高收盘
        cols = np.arange(N)
        front_ok = (hi >= 1) & (c[0] < m[0]) & (c[np.maximum(hi - 1, 0), cols] > m[np.maximum(hi - 1, 0), cols])
        rows = np.arange(W)[:, None]
        after = rows >= hi[None, :]
        above = np.where(after, c >= m, True).all(0)
        ce = np.where(after, c, np.inf); lo = np.argmin(ce, axis=0)
        dd = DAYS[t - W + 1 + lo] - DAYS[t - W + 1 + hi]
        vr = v[hi, cols] / v[lo, cols]; br = c[lo, cols] / c[hi, cols]
        out[t] = ok & front_ok & above & (dd >= 10) & (dd <= 50) & (vr > 2) & (br < 0.8)
    return out


def breakthrough_platform(vol_ok):
    m60 = ma(C, 60); W = 60
    cross = (O < m60) & (m60 <= C) & vol_ok
    band = (-0.05 < (m60 - C) / m60) & ((m60 - C) / m60 < 0.2)
    bad = np.cumsum(np.vstack([np.zeros(N), ~band]), axis=0)             # bad[k] = 第 0..k-1 行不在区间里的天数
    out = np.zeros((T, N), bool)
    for t in range(W - 1, T):
        s = t - W + 1; cw = cross[s:t + 1]
        has = cw.any(0)
        k = W - 1 - np.argmax(cw[::-1], axis=0)                         # 最后一次突破在窗口里的位置
        nbad = bad[s + k, np.arange(N)] - bad[s]
        out[t] = has & (nbad == 0)
    return out


def low_backtrace():
    g = C / lag(C, 59) - 1
    intraday = (C - O) / O; prev_open = lag(O, 1)
    bad = (lag(CHG, 1) < -0.07) | (intraday < -0.07) | (lag(CHG, 1) + CHG < -0.10) | ((C - prev_open) / prev_open < -0.10)
    nb = pd.DataFrame(bad.astype(F)).rolling(59, min_periods=59).sum().values
    return (g >= 0.6) & (nb == 0)


def parking_apron():
    hi60 = Cf.rolling(60, min_periods=60).max().values
    lu = (CHG > 0.095) & (C >= hi60)
    p = lag(C, 3); lu3 = lag(lu, 3)
    r = lambda k: (lag(C, k) / lag(O, k))
    d1 = (lag(C, 2) > p) & (lag(O, 2) > p) & (r(2) > 0.97) & (r(2) < 1.03)
    d23 = np.ones((T, N), bool)
    for k in (1, 0):
        ck = C if k == 0 else lag(C, k); ok_ = O if k == 0 else lag(O, k); chg = CHG if k == 0 else lag(CHG, k)
        d23 &= (ck / ok_ > 0.97) & (ck / ok_ < 1.03) & (chg > -0.05) & (chg < 0.05) & (ck > p) & (ok_ > p)
    return lu3 & d1 & d23


def low_atr():
    atr = pd.DataFrame(np.abs(CHG)).rolling(10, min_periods=10).mean().values
    hi, lo = Cf.rolling(10, min_periods=10).max().values, Cf.rolling(10, min_periods=10).min().values
    return (atr <= 0.10) & ((hi - lo) / lo > 1.1)


def trades_fixed_noov(entry, hold, cost=1.0):
    """t 收盘出信号，t+1 开盘买，持有 hold 天开盘卖；同一只股票持仓期间不重复进场。"""
    entry = np.nan_to_num(entry.astype(float)).astype(bool) & UNIV
    rows = []
    for j in range(N):
        ts = np.where(entry[:, j])[0]; free = 0; i = 0
        while i < len(ts):
            t = ts[i]
            if t < free: i = np.searchsorted(ts, free); continue
            e = t + 1
            if e >= T - 1 or not VALID[e, j] or P["open_up"][e, j]: i += 1; continue
            x, px = _exit(j, e + hold)
            if x is None: break
            g = px / P["open"][e, j] - 1
            net = (1 + g) * (1 - cost * (COMM + SLIP + STAMP[x])) / (1 + cost * (COMM + SLIP)) - 1
            rows.append((e, j, x, g, net, np.expm1(CUM_OO[x] - CUM_OO[e])))
            free = x; i = np.searchsorted(ts, free)
    return np.array(rows) if rows else np.zeros((0, 6))


NAMES = {"M01": "放量上涨", "M02": "均线多头", "M03": "回踩年线", "M04": "突破平台", "M05": "无大幅回撤", "M06": "停机坪", "M07": "低 ATR 成长"}


def gen():
    vol_ok = check_volume()
    yield "M01", vol_ok
    yield "M02", keep_increasing()
    yield "M03", backtrace_ma250()
    yield "M04", breakthrough_platform(vol_ok)
    yield "M05", low_backtrace()
    yield "M06", parking_apron()
    yield "M07", low_atr()


def main():
    R = {}
    for k, s in gen():
        mk = lambda c: trades_fixed_noov(s, 5, cost=c)
        st = ev_stats(mk(1.0)); st["t_cost2"] = ev_stats(mk(2.0))["t"]; z = ev_stats(mk(0.0)); st["mean_cost0"], st["t_cost0"] = z["mean"], z["t"]
        st["variants"] = {"持有 10 天": {kk: ev_stats(trades_fixed_noov(s, 10))[kk] for kk in ("mean", "t", "n")},
                          "持有 20 天": {kk: ev_stats(trades_fixed_noov(s, 20))[kk] for kk in ("mean", "t", "n")}}
        st["verdict"], st["criteria"] = E1.verdict(st, st["variants"], False); st["kind"] = "event"; R[k] = st
        print(k, NAMES[k], st["verdict"], "超额 %+.3f%% t %.2f n %d 训练 %+.3f%% 验证 %+.3f%%" % (100 * st["mean"], st["t"], st["n"], 100 * st["mean_train"], 100 * st["mean_val"]), flush=True)
    os.makedirs(os.path.join(H, "results"), exist_ok=True)
    json.dump(R, open(os.path.join(H, "results", "results13.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1,
              default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o))


if __name__ == "__main__":
    main()
