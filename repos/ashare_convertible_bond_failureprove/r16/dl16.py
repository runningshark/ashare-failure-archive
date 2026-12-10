# -*- coding: utf-8 -*-
"""下载第十六轮用的数据：
1. A股日线：chenditc/investment_data 的 qlib 格式数据，固定用 2026-12-01 这一版（约 570 MB，核对 SHA-256），解压到 data/qlib_bin；
2. 东方财富数据中心（akshare 用的同一个接口）：可转债列表、每只转债每天的价格和溢价率；集思录：每只转债的下修记录。存到 data/em。
   这些数据没有固定版本，本轮用的那一份的行数和 SHA-256 记在 em_snapshot.txt，重新下载的可能有小的差别。转债日线约 2300 页，要半小时以上。"""
import hashlib, os, sys, tarfile, urllib.request, json, gzip, re, time
import concurrent.futures as cf
from emdl import dl

URL = "https://github.com/chenditc/investment_data/releases/download/2026-12-01/qlib_bin.tar.gz"
SHA = "f75568b476c2d9e12d6d2326ac38c9894cd6d90944a12b2373a771ffa6c686a4"
H = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(H, "data"); EM = os.path.join(D, "em")
os.makedirs(EM, exist_ok=True)
if not os.path.exists(os.path.join(D, "qlib_bin", "calendars", "day.txt")):
    f = os.path.join(D, "qlib_bin.tar.gz")
    if not os.path.exists(f):
        print("下载", URL); urllib.request.urlretrieve(URL, f)
    h = hashlib.sha256()
    with open(f, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""): h.update(b)
    if h.hexdigest() != SHA: sys.exit("SHA-256 不一致：%s（应为 %s）" % (h.hexdigest(), SHA))
    with tarfile.open(f) as t: t.extractall(D, filter="data")
J = lambda n: os.path.join(EM, n)
if not os.path.exists(J("cblist.jsonl.gz")):
    dl("RPT_BOND_CB_LIST", "ALL", "SECURITY_CODE", J("cblist.jsonl.gz"), workers=2)
if not os.path.exists(J("kzz.jsonl.gz")):
    dl("RPTA_WEB_KZZ_LS", "DATE,ZCODE,SWAPVALUE,PUREBONDVALUE,PUREBONDOR,SWAPOR,FCLOSE,BOND_NAME_ABBR", "ZCODE,DATE", J("kzz.jsonl.gz"), workers=4)
if not os.path.exists(J("jsl_adj.jsonl.gz")):
    lst = [json.loads(l) for l in gzip.open(J("cblist.jsonl.gz"), "rt")]
    def one(r):
        c = r["SECURITY_CODE"]
        for k in range(5):
            try:
                b = urllib.request.urlopen(urllib.request.Request("https://www.jisilu.cn/data/cbnew/adj_logs/?bond_id=" + c, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read().decode("utf8", "ignore"); break
            except Exception: time.sleep(3 + 5 * k)
        else: raise RuntimeError("集思录下载失败 " + c)
        out = []
        for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", b, re.S):
            td = [re.sub(r"<[^>]+>|\s", "", x) for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
            if len(td) >= 5: out.append({"bond": c, "cells": td})
        return out
    with cf.ThreadPoolExecutor(4) as ex: rows = [x for res in ex.map(one, lst) for x in res]
    with gzip.open(J("jsl_adj.jsonl.gz"), "wt", encoding="utf-8") as f:
        for x in rows: f.write(json.dumps(x, ensure_ascii=False) + "\n")
print("数据就绪")
