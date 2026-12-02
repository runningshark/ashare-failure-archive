# -*- coding: utf-8 -*-
"""A股第十九轮：行业动量、行业反转、行业龙头。先 py dl19.py 下载数据，再 py r19.py（写 results/results19.json）。
规则见《事先登记_A股第十九轮.md》。成本、涨跌停、统计量沿用前几轮横截面类（engine1）；
只把“每次至少 50 只”的下限去掉（行业组合可能不到 50 只），其余和 engine1.xsec 完全相同。"""
import json, os, gzip, gc
import numpy as np
import pandas as pd
import engine1 as E1
from engine1 import P, D, T, N, VALID, UNIV, CLOSE, xs_stats, rebal_days
from common import H

E1.THR = 3.5
XSEC_ANY = """def xsec_any(score, q, freq, low=True, extra=None, cost=1.0):
    rd = rebal_days(freq); rd = rd[rd >= rd[rd < T0].max()] if (rd < T0).any() else rd
    targets = {}
    for r in rd:
        ok = UNIV[r] & ~np.isnan(score[r])
        if extra is not None: ok &= extra[r]
        idx = np.where(ok)[0]
        if len(idx) < 1: continue
        v = score[r, idx]; k = max(1, int(round(q * len(idx))))
        o = np.argsort(v if low else -v, kind="stable")[:k]
        targets[r + 1] = idx[o]
    w = np.zeros(N); net = np.zeros(T); turn = np.zeros(T); bench = np.zeros(T)
    start = min(targets)
    for d in range(start, T - 1):
        if d in targets:
            tg = targets[d]; tw = np.zeros(N)
            can_sell = (VALID[d] & ~P["open_dn"][d]) | (np.arange(N) > -1) & (d > LASTV)
            locked = (w > 0) & ~can_sell
            tw[locked] = w[locked]
            free = max(0.0, 1 - w[locked].sum())
            buyable = np.zeros(N, bool); buyable[tg] = True
            buyable &= VALID[d] & ~P["open_up"][d] & ~locked
            tw[buyable] = free / len(tg)
            # 已经持有、本该继续持有但今天买不进（开盘涨停/停牌）的，保持原仓位
            keep_old = np.zeros(N, bool); keep_old[tg] = True
            keep_old &= (w > 0) & ~buyable & ~locked
            tw[keep_old] = np.minimum(w[keep_old], free / len(tg))
            dw = tw - w
            c = cost * (np.clip(dw, 0, None).sum() * (COMM + SLIP) + np.clip(-dw, 0, None).sum() * (COMM + SLIP + STAMP[d]))
            turn[d] = np.abs(dw).sum() / 2; w = tw
        else:
            c = 0.0
        r = np.nan_to_num(R_OO[d]); r[d > LASTV] = 0.0
        g = float(w @ r)
        net[d] = g - c
        bench[d] = BENCH_OO[d]
        w = w * (1 + r) / (1 + g) if (1 + g) > 0 else w
    return net, bench, turn


"""
exec(XSEC_ANY, E1.__dict__)
xsec_any = E1.xsec_any
CODES = list(P["codes"]); CIDX = {c: i for i, c in enumerate(CODES)}
EM = os.path.join(H, "data", "em")
np.seterr(invalid="ignore", divide="ignore")
RAW = pd.DataFrame(P["raw_close"]).ffill().values
ADJ = CLOSE
MAIN = np.array([c.startswith("sh60") or c.startswith("sz00") for c in CODES])
MAINM = np.broadcast_to(MAIN, (T, N))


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


def industry():
    names = {}; a = np.full((T, N), -1, np.int32)
    for r in rows("pledge.jsonl.gz"):
        c = code_of(r["SECURITY_CODE"]); ind = r.get("INDUSTRY")
        if c not in CIDX or not ind: continue
        t = int(np.searchsorted(D, pd.Timestamp(r["TRADE_DATE"][:10]), side="right"))
        if t < T: a[t, CIDX[c]] = names.setdefault(ind, len(names))
    df = pd.DataFrame(np.where(a >= 0, a, np.nan)).ffill()
    return df.values, len(names)


def mcap():
    """同第十四轮：股本 = 归母净利润 ÷ 基本每股收益，财报首次公告后才用。"""
    by = {}
    for r in rows("fin.jsonl.gz"):
        c = code_of(r["SECURITY_CODE"])
        if c not in CIDX or not r["NOTICE_DATE"] or not r["REPORTDATE"]: continue
        by.setdefault(CIDX[c], []).append(r)
    K = np.full((T, N), np.nan, np.float32)
    for j, rs in by.items():
        rs.sort(key=lambda r: (r["NOTICE_DATE"], r["REPORTDATE"])); latest = ""
        for r in rs:
            a = tidx(r["NOTICE_DATE"])
            if a is None: continue
            rd = r["REPORTDATE"][:10]
            if rd < latest: continue
            latest = rd
            px, ad = RAW[a, j], ADJ[a, j]; npv, eps = r["PARENT_NETPROFIT"], r["BASIC_EPS"]
            if np.isfinite(px) and np.isfinite(ad) and px > 0 and npv is not None and eps is not None and abs(eps) >= 0.005 and npv * eps > 0:
                K[a, j] = (npv / eps) * px / ad
    return (pd.DataFrame(K).ffill().values * ADJ).astype(np.float32)


IND, NI = industry()


def ind_pick(lookback, frac, freq, low):
    """在每个调仓日：行业等权收益排序，选出前（或后）frac 的行业，返回成员股票的掩码。"""
    m = np.zeros((T, N), bool)
    for r in rebal_days(freq):
        if r < lookback: continue
        ok = UNIV[r] & np.isfinite(IND[r]) & VALID[r - lookback] & np.isfinite(ADJ[r - lookback])
        idx = np.where(ok)[0]
        if not len(idx): continue
        ret = ADJ[r, idx] / ADJ[r - lookback, idx] - 1; ind = IND[r, idx].astype(int)
        s = pd.Series(ret).groupby(ind).mean().dropna()
        k = max(1, int(round(frac * len(s))))
        top = s.sort_values(ascending=low, kind="stable").index[:k]
        m[r, idx[np.isin(ind, top)]] = True
    return m


def leaders(mc, n, freq):
    m = np.zeros((T, N), bool)
    for r in rebal_days(freq):
        ok = UNIV[r] & np.isfinite(IND[r]) & np.isfinite(mc[r])
        idx = np.where(ok)[0]
        if not len(idx): continue
        df = pd.DataFrame({"j": idx, "i": IND[r, idx].astype(int), "m": mc[r, idx]})
        sel = df.sort_values("m", ascending=False, kind="stable").groupby("i").head(n)["j"].values
        m[r, sel] = True
    return m


ONE = np.ones((T, N), np.float32)
NAMES = {"S01": "行业动量", "S02": "行业反转", "S03": "行业龙头"}


def main():
    R = {}
    print("行业数", NI, "有行业的第一天", D[int(np.argmax(np.isfinite(IND).any(1)))].date(), flush=True)

    def xs(key, mk, V):
        st = xs_stats(*mk(1.0)); st["t_cost2"] = xs_stats(*mk(2.0))["t"]; z = xs_stats(*mk(0.0)); st["mean_cost0"], st["t_cost0"] = z["mean"], z["t"]
        st["variants"] = {k: {kk: xs_stats(*f())[kk] for kk in ("mean", "t")} for k, f in V.items()}
        st["verdict"], st["criteria"] = E1.verdict(st, st["variants"], False); st["kind"] = "xsec"; st["name"] = NAMES[key]; R[key] = st
        print(key, NAMES[key], st["verdict"], "超额 %+.2f%%/年 t %.2f 训练 %.2f 验证 %.2f" % (100 * st["mean"], st["t"], st["t_train"], st["t_val"]),
              {k: round(v["t"], 2) for k, v in st["variants"].items()}, flush=True)
        gc.collect()

    run = lambda ex, f="M", c=1.0: xsec_any(ONE, 1.0, f, True, extra=ex, cost=c)
    m6 = ind_pick(122, 0.1, "M", False)
    xs("S01", lambda c: run(m6, c=c), {"3 个月": lambda: run(ind_pick(61, 0.1, "M", False)), "12 个月": lambda: run(ind_pick(244, 0.1, "M", False)),
                                       "前 20% 行业": lambda: run(ind_pick(122, 0.2, "M", False))})
    del m6; gc.collect()
    r1 = ind_pick(21, 0.1, "M", True)
    xs("S02", lambda c: run(r1, c=c), {"每周": lambda: run(ind_pick(5, 0.1, "W", True), "W"), "最低 20% 行业": lambda: run(ind_pick(21, 0.2, "M", True)),
                                       "只要主板": lambda: run(r1 & MAINM)})
    del r1; gc.collect()
    MC = mcap(); l1 = leaders(MC, 1, "M")
    xs("S03", lambda c: run(l1, c=c), {"前 3 大": lambda: run(leaders(MC, 3, "M")), "每周": lambda: run(leaders(MC, 1, "W"), "W"),
                                       "只要主板": lambda: run(l1 & MAINM)})

    os.makedirs(os.path.join(H, "results"), exist_ok=True)
    json.dump(R, open(os.path.join(H, "results", "results19.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1,
              default=lambda o: bool(o) if isinstance(o, np.bool_) else float(o))


if __name__ == "__main__":
    main()
