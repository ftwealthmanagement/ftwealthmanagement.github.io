# -*- coding: utf-8 -*-
"""月报更新全量数据收集：指数指标 + 美债曲线 + 信用利差 + GLD/BTC 周序列 → monthly_data.json"""
import sys, io, os, json, datetime
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
import urllib.request
from futu import OpenQuoteContext, KLType, AuType

def fred(sid):
    with urllib.request.urlopen(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}", timeout=60) as r:
        txt = r.read().decode()
    return [(l.split(",")[0], float(l.split(",")[1])) for l in txt.strip().split("\n")[1:]
            if len(l.split(",")) > 1 and l.split(",")[1] not in ("", ".")]

out = {}
today = datetime.date.today()
# 指数指标（重用 pull_klines 逻辑输出已打印；这里只拉周线 + GLD 周序列）
ctx = OpenQuoteContext(host="127.0.0.1", port=11111)
start = (today - datetime.timedelta(days=450)).isoformat()
def wk(code):
    ret, data, _ = ctx.request_history_kline(code, start=start, end=today.isoformat(),
                                             ktype=KLType.K_WEEK, autype=AuType.QFQ, max_count=120)
    if ret != 0: return []
    return [[str(r["time_key"])[:10], round(float(r["close"]), 2)] for _, r in data.iterrows()]
out["gld_weekly"] = wk("US.GLD")
out["index_weekly"] = {c: wk(code) for c, code in
                       [("SPX","US.SPY"),("RUT","US.IWM"),("CSI300","SH.000300"),("HSI","HK.800000"),("N225","JP..N225"),("SX5E","US.FEZ")]}
ctx.close()

# 美债曲线：近一年月度采样（3M/2Y/5Y/10Y/30Y）
yc = {}
for sid in ["DTB3","DGS2","DGS5","DGS10","DGS30"]:
    rows = fred(sid)
    monthly = {}
    for d, v in rows:
        if d >= "2025-12-01":
            monthly[d[:7]] = v  # 每月最后观测
    yc[sid] = {k: monthly[k] for k in sorted(monthly)}
    out.setdefault("yc", {})[sid] = yc[sid]
out["yc_last"] = {sid: rows[-1] for sid, rows in [(s, fred(s)) for s in ["DTB3","DGS2","DGS5","DGS10","DGS30"]]}

# 信用利差：周采样（周五）
for sid, key in [("BAMLC0A0CM","IG"),("BAMLH0A0HYM2","HY"),("BAMLH0A3HYC","CCC")]:
    rows = [r for r in fred(sid) if r[0] >= "2025-12-01"]
    weekly = []
    last_date = None
    for d, v in rows:
        wd = datetime.date.fromisoformat(d)
        if wd.weekday() == 4:  # 周五
            weekly.append([d, round(v*10000, 0)])
        last_date = (d, v)
    out[key] = weekly
    out[f"{key}_last"] = [last_date[0], round(last_date[1]*10000, 0)]

# GLD 周序列（周五收盘）与 BTC（周五采样）
gld_daily = fred("GLD") if False else None
btc = [(d, v) for d, v in fred("CBBTCUSD") if d >= "2025-12-01"]
btc_weekly = []
for d, v in btc:
    if datetime.date.fromisoformat(d).weekday() == 4:
        btc_weekly.append([d, round(v, 0)])
out["btc_weekly"] = btc_weekly
out["btc_last"] = list(btc[-1])

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "monthly_data.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("OK keys:", list(out.keys()))
print("GLD周线:", len(out["gld_weekly"]), "末点", out["gld_weekly"][-1] if out["gld_weekly"] else None)
print("BTC周线:", len(btc_weekly), "末点", btc_weekly[-1] if btc_weekly else None, "最新", out["btc_last"])
print("YC最新:", {k: v[1] for k, v in out["yc_last"].items()})
print("利差最新:", {k: out[f"{k}_last"] for k in ["IG","HY","CCC"]})
