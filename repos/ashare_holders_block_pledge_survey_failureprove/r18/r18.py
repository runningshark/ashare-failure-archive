# -*- coding: utf-8 -*-
"""A股第十八轮：股东户数、大宗交易、股权质押、机构调研。先 py dl18.py 下载数据，再 py r17.py（写 results/results18.json）。
规则见《事先登记_A股第十八轮.md》。成本、涨跌停、统计量沿用前几轮（engine1）。"""
import json, os, gzip, gc
import numpy as np
import pandas as pd
import engine1 as E1
from engine1 import P, D, T, N, VALID, UNIV, CLOSE, STAMP, ev_stats, _exit, CUM_OO, xsec, xs_stats
from common import H, COMM, SLIP

E1.THR = 3.5
CODES = list(P["codes"]); CIDX = {c: i for i, c in enumerate(CODES)}
EM = os.path.join(H, "data", "em")
np.seterr(invalid="ignore", divide="ignore")
for _k in ("raw_open", "raw_high", "raw_low", "raw_close", "up", "dn", "ref", "touch_up", "high", "low", "factor", "close_up", "close_dn"):
    P.pop(_k, None)
for _k in ("R_CO", "R_CC"):
    setattr(E1, _k, None)
gc.collect()
MAIN = np.array([c.startswith("sh60") or c.startswith("sz00") for c in CODES])
MAINM = np.broadcast_to(MAIN, (T, N))
DPOS = {d: i for i, d in enumerate(D)}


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


def trades_fixed_noov(entry, hold, cost=1.0):
    """t 收盘出信号，t+1 开盘买，持有 hold 天开盘卖；同一只股票持仓期间不重复进场。"""
    entry = entry & UNIV
    out = []
    for j in np.where(entry.any(0))[0]:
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
            out.append((e, j, x, g, net, np.expm1(CUM_OO[x] - CUM_OO[e])))
            free = x; i = np.searchsorted(ts, free)
    return np.array(out) if out else np.zeros((0, 6))


def mask(keys, lag=0):
    m = np.zeros((T, N), bool)
    for t, j in keys:
        if t + lag < T: m[t + lag, j] = True
    return m



def holdernum(th):
    out = set()
    for r in rows("holdernum.jsonl.gz"):
        if not r["HOLD_NOTICE_DATE"] or r["HOLDER_NUM_RATIO"] is None or r["HOLDER_NUM_RATIO"] > -th: continue
        c = code_of(r["SECURITY_CODE"]); t = tidx(r["HOLD_NOTICE_DATE"])
        if c in CIDX and t is not None: out.add((t, CIDX[c]))
    return sorted(out)


def block():
    amt, wp = {}, {}
    for r in rows("block.jsonl.gz"):
        if r["PREMIUM_RATIO"] is None or not r["DEAL_AMT"]: continue
        c = code_of(r["SECURITY_CODE"]); t = DPOS.get(pd.Timestamp(r["TRADE_DATE"][:10]))
        if c not in CIDX or t is None: continue
        k = (t, CIDX[c]); amt[k] = amt.get(k, 0.0) + r["DEAL_AMT"]; wp[k] = wp.get(k, 0.0) + r["DEAL_AMT"] * r["PREMIUM_RATIO"]
    return {k: wp[k] / amt[k] for k in amt}


def pledge():
    ev = []
    for r in rows("pledge.jsonl.gz"):
        if r["PLEDGE_RATIO"] is None: continue
        c = code_of(r["SECURITY_CODE"])
        if c not in CIDX: continue
        t = int(np.searchsorted(D, pd.Timestamp(r["TRADE_DATE"][:10]), side="right"))   # 下一个交易日才用
        if t < T: ev.append((t, CIDX[c], r["PLEDGE_RATIO"]))
    a = np.full((T, N), np.nan, np.float32)
    for t, j, v in ev: a[t, j] = v
    return pd.DataFrame(a).ffill().values


def survey():
    best = {}
    for r in rows("survey.jsonl.gz"):
        if not r["NOTICE_DATE"] or not r["NUM"]: continue
        c = code_of(r["SECURITY_CODE"])
        if c not in CIDX: continue
        k = (c, r["NOTICE_DATE"][:10], (r["RECEIVE_START_DATE"] or "")[:10]); best[k] = max(best.get(k, 0), r["NUM"])
    add = np.zeros((T + 1, N))
    for (c, d, _), n in best.items():
        t = tidx(d)
        if t is None: continue
        k = int(np.searchsorted(D, D[t] + pd.Timedelta(days=30)))
        add[t, CIDX[c]] += n; add[min(k, T), CIDX[c]] -= n
    s = np.cumsum(add[:T], axis=0)
    return np.where(s > 0.5, s, np.nan).astype(np.float32)


NAMES = {"R01": "股东户数大降", "R02": "大宗交易大幅折价", "R03": "大宗交易溢价成交", "R04": "高质押暴跌后买入", "R05": "机构调研密集"}


def main():
    R = {}

    def ev(key, a, hold, variants):
        s = mask(a)
        mk = lambda c: trades_fixed_noov(s, hold, c)
        st = ev_stats(mk(1.0)); st["t_cost2"] = ev_stats(mk(2.0))["t"]; z = ev_stats(mk(0.0)); st["mean_cost0"], st["t_cost0"] = z["mean"], z["t"]
        st["variants"] = {k: {kk: ev_stats(f())[kk] for kk in ("mean", "t", "n")} for k, f in variants(s).items()}
        st["verdict"], st["criteria"] = E1.verdict(st, st["variants"], False); st["kind"] = "event"; st["name"] = NAMES[key]; R[key] = st
        print(key, NAMES[key], "事件", len(a), st["verdict"], "超额 %+.3f%% t %.2f 训练 %.2f 验证 %.2f n %d" % (100 * st["mean"], st["t"], st["t_train"], st["t_val"], st["n"]),
              {k: (round(v["t"], 2), v["n"]) for k, v in st["variants"].items()}, flush=True)
        gc.collect()

    main_ = lambda s, h=20: trades_fixed_noov(s & MAINM, h)
    ev("R01", holdernum(10), 20, lambda s: {"持有 60 天": lambda: trades_fixed_noov(s, 60), "减少 ≥ 20%": lambda: trades_fixed_noov(mask(holdernum(20)), 20), "只要主板": lambda: main_(s)})
    B = block()
    d5 = sorted(k for k, v in B.items() if v <= -0.05); d10 = sorted(k for k, v in B.items() if v <= -0.10)
    p0 = sorted(k for k, v in B.items() if v >= 0); p5 = sorted(k for k, v in B.items() if v >= 0.05)
    ev("R02", d5, 20, lambda s: {"持有 5 天": lambda: trades_fixed_noov(s, 5), "折价 ≤ −10%": lambda: trades_fixed_noov(mask(d10), 20), "只要主板": lambda: main_(s)})
    ev("R03", p0, 20, lambda s: {"持有 5 天": lambda: trades_fixed_noov(s, 5), "溢价 ≥ 5%": lambda: trades_fixed_noov(mask(p5), 20), "只要主板": lambda: main_(s)})
    del B; gc.collect()
    PL = pledge()
    with np.errstate(invalid="ignore", divide="ignore"):
        crash = VALID & (CLOSE / np.vstack([np.full((20, N), np.nan), CLOSE[:-20]]) <= 0.7)
    first = crash & ~np.vstack([np.zeros((1, N), bool), crash[:-1]])
    a30 = list(zip(*np.where(first & (PL >= 30)))); a50 = list(zip(*np.where(first & (PL >= 50))))
    del PL, crash, first; gc.collect()
    ev("R04", a30, 20, lambda s: {"持有 60 天": lambda: trades_fixed_noov(s, 60), "质押 ≥ 50%": lambda: trades_fixed_noov(mask(a50), 20), "只要主板": lambda: main_(s)})

    SV = survey()
    def xs(key, score, low, variants):
        mk = lambda c, q=0.1, f="M", ex=None: xsec(score, q, f, low, extra=ex, cost=c)
        st = xs_stats(*mk(1.0)); st["t_cost2"] = xs_stats(*mk(2.0))["t"]; z = xs_stats(*mk(0.0)); st["mean_cost0"], st["t_cost0"] = z["mean"], z["t"]
        V = {"20%": lambda: mk(1.0, q=0.2), "每周": lambda: mk(1.0, f="W"), "只要主板": lambda: mk(1.0, ex=MAINM)}
        st["variants"] = {k: {kk: xs_stats(*f())[kk] for kk in ("mean", "t")} for k, f in V.items()}
        st["verdict"], st["criteria"] = E1.verdict(st, st["variants"], False); st["kind"] = "xsec"; st["name"] = NAMES[key]; R[key] = st
        print(key, NAMES[key], st["verdict"], "超额 %+.2f%%/年 t %.2f 训练 %.2f 验证 %.2f" % (100 * st["mean"], st["t"], st["t_train"], st["t_val"]),
              {k: round(v["t"], 2) for k, v in st["variants"].items()}, flush=True)
    xs("R05", SV, False, None)

    os.makedirs(os.path.join(H, "results"), exist_ok=True)
    json.dump(R, open(os.path.join(H, "results", "results18.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1,
              default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o))


if __name__ == "__main__":
    main()
