# -*- coding: utf-8 -*-
"""A股第十二轮：tick-stock-panel（shy3130，提交 a8d1ae5）的 13 个内置选股策略。py r12.py（写 results/results12.json）。
规则见《事先登记_A股第十二轮.md》。成本、涨跌停、统计量沿用第一轮（engine1）。"""
import json, os
import numpy as np
import pandas as pd
import engine1 as E1
from engine1 import P, D, T, N, VALID, UNIV, CLOSE, STAMP, T0, ev_stats, lag, _exit, CUM_OO
from common import H, COMM, SLIP

E1.THR = 3.3
for _k in ("raw_open", "raw_high", "raw_low", "raw_close", "up", "dn", "ref", "touch_up", "close_up", "close_dn", "factor", "amount"):
    P.pop(_k, None)                                                       # 这一轮用不到，释放内存
for _k in ("R_OO", "R_CO", "R_CC"):
    setattr(E1, _k, None)
import gc; gc.collect()
F = np.float32
O, Hh, L, C = (np.where(VALID, P[k], np.nan).astype(F) for k in ("open", "high", "low", "close"))
V = np.where(VALID, np.load(os.path.join(H, "data", "volume.npy")), np.nan).astype(F)
Cf = pd.DataFrame(C)
PC = lag(C, 1)
with np.errstate(invalid="ignore", divide="ignore"):
    CHG = C / PC - 1


def ma(n): return Cf.rolling(n, min_periods=n).mean().values.astype(F)


MA5, MA10, MA20, MA60 = ma(5), ma(10), ma(20), ma(60)
with np.errstate(invalid="ignore", divide="ignore"):
    VR = V / pd.DataFrame(V).shift(1).rolling(5, min_periods=5).mean().values
d = Cf.diff(); g = d.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean(); l_ = (-d).clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean()
RSI = (100 - 100 / (1 + g / l_)).values.astype(F); del d, g, l_
CROSS_DN20 = (C < MA20) & (PC >= lag(MA20, 1))


def signals():
    """逐条生成，省内存。"""
    np.seterr(invalid="ignore", divide="ignore")
    if True:
        yield "L01", ((RSI < 30) & (CHG > 0.01) & (C > MA5), CROSS_DN20, -0.05, 15)
        low60 = Cf.rolling(60, min_periods=60).min().values
        yield "L02", ((C <= low60) & (C > O) & (VR >= 1.5), CROSS_DN20, -0.06, 15)
        shadow = (np.minimum(O, C) - L) / PC; mom5 = C / lag(C, 5) - 1; pos = (C - L) / (Hh - L)
        yield "L03", ((shadow >= 0.03) & (mom5 <= -0.05) & (VR >= 1.2) & (pos >= 0.5), C < MA5, -0.05, 10)
        dif = (Cf.ewm(span=12, adjust=False).mean() - Cf.ewm(span=26, adjust=False).mean()).values.astype(F)
        prior_min = Cf.shift(1).rolling(20, min_periods=20).min().values
        yield "L04", ((C <= prior_min) & (dif < 0) & (dif > lag(dif, 10)), (dif > 0) & (lag(dif, 1) <= 0), -0.06, 20)
        from common import limit_pct; lim = limit_pct(P["codes"], P["dates"]).astype(F)
        yield "L05", ((CHG > 0.07) & (CHG >= lim - 0.03), CROSS_DN20, -0.05, 5)
        yield "L06", ((O > PC * 1.03) & (C > O) & (CHG > 0.03), CROSS_DN20, -0.05, 10)
        yield "L07", ((RSI < 30) & (C > O) & (VR >= 1.2), CROSS_DN20, -0.05, 15)
        dead = (MA5 < MA20) & (lag(MA5, 1) >= lag(MA20, 1))
        near20 = (C > MA20 * 0.98) & (C < MA20 * 1.02)
        yield "L08", (near20 & (MA5 > MA20) & (MA20 > MA60) & (CHG > 0), CROSS_DN20 | dead, -0.05, 15)
        up20 = (C > MA20) & (PC <= lag(MA20, 1))
        yield "L09", (up20 & (VR >= 2) & (C > O), CROSS_DN20, -0.06, 15)
        top = np.maximum(np.maximum(MA5, MA10), MA20); bot = np.minimum(np.minimum(MA5, MA10), MA20)
        tight = np.abs(top - bot) / MA20 * 100 <= 2.5
        sq = np.ones_like(tight)
        for k in range(1, 6): sq &= lag(tight, k)
        yield "L10", (sq & (C > top) & (CHG >= 0.02) & (VR >= 1.2), C < MA10, -0.06, 15)
        ret = Cf.pct_change(fill_method=None); vol20 = (ret.rolling(20, min_periods=20).std() * np.sqrt(252)).values
        mom20 = C / lag(C, 20) - 1
        yield "L11", ((mom20 > 0) & (vol20 < 0.30) & (C > MA20), CROSS_DN20, -0.05, 30)
        ph = pd.DataFrame(Hh).shift(1).rolling(10, min_periods=10).max().values; pl = pd.DataFrame(L).shift(1).rolling(10, min_periods=10).min().values
        yield "L12", (((ph - pl) / C * 100 <= 8) & (C > ph) & (VR >= 1.5), C < MA20, -0.06, 15)
        yield "L13", (near20 & (VR < 0.8) & (C > MA60) & (mom20 > 0), CROSS_DN20, -0.05, 20)


def trades_rule(entry, ex, stop, maxhold, cost=1.0, fixed=None, nostop=False):
    entry = np.nan_to_num(entry.astype(float)).astype(bool) & UNIV
    ex = np.nan_to_num(ex.astype(float)).astype(bool)
    rows = []
    for j in range(N):
        ts = np.where(entry[:, j])[0]
        if not len(ts): continue
        i = 0; free = 0
        while i < len(ts):
            t = ts[i]
            if t < free: i = np.searchsorted(ts, free); continue
            e = t + 1
            if e >= T - 1 or not VALID[e, j] or P["open_up"][e, j]: i += 1; continue
            ep = P["open"][e, j]
            if fixed is not None:
                x0 = e + fixed
            else:
                hi = min(e + maxhold, T - 1)
                cc = CLOSE[e:hi, j]
                cond = ex[e:hi, j].copy()
                if not nostop: cond |= (cc / ep - 1) <= stop
                k = np.argmax(cond) if cond.any() else None
                x0 = e + k + 1 if k is not None else e + maxhold
            x, px = _exit(j, x0)
            if x is None: break
            g = px / ep - 1
            net = (1 + g) * (1 - cost * (COMM + SLIP + STAMP[x])) / (1 + cost * (COMM + SLIP)) - 1
            rows.append((e, j, x, g, net, np.expm1(CUM_OO[x] - CUM_OO[e])))
            free = x; i = np.searchsorted(ts, free)
    return np.array(rows) if rows else np.zeros((0, 6))


NAMES = {"L01": "超卖反转", "L02": "60 日新低反转", "L03": "长下影反击", "L04": "MACD 零轴下复苏", "L05": "逼近涨停", "L06": "强势高开",
         "L07": "超卖抄底", "L08": "回踩 20 日线", "L09": "放量站上 20 日线", "L10": "均线粘合突破", "L11": "低波动龙头", "L12": "平台突破",
         "L13": "缩量回踩支撑"}


def main():
    R = {}
    for k, (en, ex, stop, mh) in signals():
        mk = lambda c: trades_rule(en, ex, stop, mh, cost=c)
        st = ev_stats(mk(1.0)); st["t_cost2"] = ev_stats(mk(2.0))["t"]; z = ev_stats(mk(0.0)); st["mean_cost0"], st["t_cost0"] = z["mean"], z["t"]
        st["variants"] = {"固定持有 5 天": {kk: ev_stats(trades_rule(en, ex, stop, mh, fixed=5))[kk] for kk in ("mean", "t", "n")},
                          "不设止损": {kk: ev_stats(trades_rule(en, ex, stop, mh, nostop=True))[kk] for kk in ("mean", "t", "n")}}
        st["verdict"], st["criteria"] = E1.verdict(st, st["variants"], False); st["kind"] = "event"; R[k] = st
        print(k, NAMES[k], st["verdict"], "超额 %+.3f%% t %.2f n %d 训练 %+.3f%% 验证 %+.3f%%" % (100 * st["mean"], st["t"], st["n"], 100 * st["mean_train"], 100 * st["mean_val"]), flush=True)
    os.makedirs(os.path.join(H, "results"), exist_ok=True)
    json.dump(R, open(os.path.join(H, "results", "results12.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1,
              default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o))


if __name__ == "__main__":
    main()
