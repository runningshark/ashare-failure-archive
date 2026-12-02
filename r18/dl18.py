# -*- coding: utf-8 -*-
"""下载第十八轮用的数据：
1. A股日线：chenditc/investment_data 的 qlib 格式数据，固定用 2026-12-01 这一版（约 570 MB，核对 SHA-256），解压到 data/qlib_bin；
2. 东方财富数据中心（akshare 用的同一个接口）：股东户数、大宗交易、机构调研、股权质押（中登每周统计），存到 data/em。
   东方财富的数据没有固定版本，本轮用的那一份的行数和 SHA-256 记在 em_snapshot.txt，重新下载的可能有小的差别。"""
import hashlib, os, sys, tarfile, urllib.request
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
JOBS = [
 ("holdernum.jsonl.gz", "RPT_HOLDERNUM_DET", "SECURITY_CODE,END_DATE,HOLD_NOTICE_DATE,HOLDER_NUM,PRE_HOLDER_NUM,HOLDER_NUM_RATIO,PRE_END_DATE,TOTAL_A_SHARES", "SECURITY_CODE,END_DATE,HOLD_NOTICE_DATE", "(END_DATE>='2009-01-01')"),
 ("block.jsonl.gz", "RPT_DATA_BLOCKTRADE", "SECURITY_CODE,TRADE_DATE,DEAL_PRICE,PREMIUM_RATIO,DEAL_VOLUME,DEAL_AMT,CLOSE_PRICE,BUYER_NAME,SELLER_NAME,DAILY_RANK,UNLIMITED_A_SHARES,SECURITY_TYPE", "TRADE_DATE,SECURITY_CODE,DAILY_RANK,DEAL_AMT,DEAL_PRICE", "(TRADE_DATE>='2009-06-01')"),
 ("survey.jsonl.gz", "RPT_ORG_SURVEYNEW", "SECURITY_CODE,NOTICE_DATE,RECEIVE_START_DATE,NUM,RECEIVE_WAY_EXPLAIN,IS_MAX_REPORT", "SECURITY_CODE,NOTICE_DATE,RECEIVE_START_DATE,NUM", None),
 ("pledge.jsonl.gz", "RPT_CSDC_LIST", "SECURITY_CODE,TRADE_DATE,PLEDGE_RATIO,PLEDGE_DEAL_NUM,INDUSTRY", "TRADE_DATE,SECURITY_CODE", None),
]
for out, rep, cols, sort, flt in JOBS:
    if not os.path.exists(J(out)): dl(rep, cols, sort, J(out), flt, workers=3)
print("数据就绪")
