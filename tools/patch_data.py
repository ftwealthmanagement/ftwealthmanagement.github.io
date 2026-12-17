# -*- coding: utf-8 -*-
"""月报数据层整体更新 2026-12：IDX/WK/MACRO/EPS注/TECH/RETS/曲线/利差/黄金BTC/日期"""
import sys, io, os, json, re, datetime, urllib.request
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
P = os.path.join(ROOT, "index.html")
s = open(P, encoding="utf-8").read()

md = json.load(open(os.path.join(HERE, "monthly_data.json"), encoding="utf-8"))

def rep(old, new, label, must=True):
    global s
    if old not in s:
        if must: raise SystemExit(f"[MISS] {label}")
        print(f"[skip] {label}"); return
    s = s.replace(old, new, 1); print(f"[ok] {label}")

# ---------- 1) IDX ----------
NEW_IDX = """const IDX = {
  SPX:  { name:'标普500',   mkt:'us', proxy:'SPY', last:705.29,  chg:0.25,  ytd:4.23,  m1:-6.51, m3:-7.49, m6:-4.43, y1:4.57,  offHi:-9.47, hi:779.09,  lo:628.79,  pe:21.8, peF:18.5,  peNote:'远期PE约18.5（回调后估值修复）；Q3盈利同比+30.2%（FactSet）' },
  RUT:  { name:'罗素2000',  mkt:'us', proxy:'IWM', last:263.25,  chg:-0.33, ytd:7.67,  m1:-5.15, m3:-8.64, m6:-9.69, y1:4.76,  offHi:-13.49,hi:304.29,  lo:226.80,  pe:32.7, peF:24.4,  peNote:'TTM偏高因小盘盈利周期底部；剔除亏损股口径显著更低' },
  CSI300:{name:'沪深300',   mkt:'cn', proxy:'',    last:4007.01, chg:0.43,  ytd:-13.45,m1:-0.23, m3:-11.16,m6:-16.12,y1:-12.53,offHi:-20.80,hi:5059.66, lo:3898.24, pe:13.3, peF:null,  peNote:'PE TTM 约13.3（百分位，12-11）；六大指数中唯一站上20日线' },
  HSI:  { name:'恒生指数',   mkt:'cn', proxy:'',    last:22299.41,chg:0.32,  ytd:-13.00,m1:-5.66, m3:-10.10,m6:-9.79, y1:-14.16,offHi:-20.27,hi:27968.09,lo:21966.01,pe:10.1, peF:11.2,  peNote:'PE TTM 约10.1（百分位，12-11）；动态约11.2倍（回调后）' },
  N225: { name:'日经225',    mkt:'jp', proxy:'',    last:58771.65,chg:2.10,  ytd:16.75, m1:-3.88, m3:-8.19, m6:-10.98,y1:15.61, offHi:-18.79,hi:72366.34,lo:49001.50,pe:18.3, peF:15.0,  peNote:'TTM约18.3 / 远期约15.0（回调后）；12-18 BOJ会议为关键风险' },
  SX5E: { name:'斯托克50',   mkt:'eu', proxy:'FEZ', last:62.25,   chg:0.11,  ytd:-1.45, m1:-7.32, m3:-10.54,m6:-8.15, y1:-0.74, offHi:-13.52,hi:71.98,   lo:58.76,   pe:16.3, peF:null,  peNote:'欧洲整体PE约16.3（VGK口径），仍高于5年均值14.6' }
};"""
rep(s[s.index("const IDX = {"):s.index("const ORDER")], NEW_IDX + "\n", "IDX")

# ---------- 2) WK ----------
wk_lines = []
for k in ["SPX","RUT","CSI300","HSI","N225","SX5E"]:
    arr = md["index_weekly"][k]
    wk_lines.append(f"{k}:" + json.dumps(arr, separators=(",",":")))
NEW_WK = "const WK = {\n" + ",\n".join(wk_lines) + "\n};"
rep(s[s.index("const WK = {"):s.index("};", s.index("const WK = {"))+2], NEW_WK, "WK")

# ---------- 3) MACRO ----------
NEW_MACRO = """const MACRO = {
  gdp:  { label:'GDP 同比', unit:'%',  ref:null,
    v:{US:4.3, CN:4.5, JP:1.0, EU:0.9},
    note:{US:'Q3 环比年化修正值 +4.3%（12-23终值待公布；消费与AI投资强劲）', CN:'Q3 同比 +4.5%（前三季度 +4.6%）', JP:'FY2026 预测约 +1.0%（上调自 0.7%）', EU:'2026 全年预测 +0.9%（Q3 环比初值 +0.4%）'},
    src:'美Q3为环比年化修正值；日本为财年预测，非季度值。' },
  cpi:  { label:'CPI 同比', unit:'%', ref:2,
    v:{US:3.7, CN:0.6, JP:2.5, EU:3.7},
    note:{US:'11月 3.7%（能源环比-4.6%拉低整体）；核心2.9%创5月来新高、住房环比+0.4%加速', CN:'11月 +0.6%（连续两月回落）；核心0.8%低位；PPI +5.3%自7月首次回落', JP:'11月东京核心CPI 2.9%（连续3个月超2%目标）；全国核心（除生鲜能源）2.5%', EU:'11月初值 3.7%（自10月4.0%回落）；核心2.4%明显降温'},
    src:'虚线为2%通胀目标。美国为整体CPI，日本为东京核心/全国核心，各国发布期不完全一致。' },
  pmi:  { label:'制造业PMI', unit:'', ref:50,
    v:{US:55.4, CN:49.4, JP:54.1, EU:53.0},
    note:{US:'ISM，11月（连续11个月扩张；新订单56.9走强、物价70.2回落）', CN:'统计局官方，11月（+0.1回升；财新51.6连续12个月扩张）', JP:'S&P Global，9月，连续9个月扩张', EU:'S&P Global，11月（德国55.1带动，制造业景气延续）'},
    src:'虚线为50荣枯线。' },
  unemp:{ label:'失业率', unit:'%', ref:null,
    v:{US:4.0, CN:5.2, JP:2.4, EU:6.6},
    note:{US:'11月 4.0%（较10月-0.1pp）；11月非农-0.6万（负增长但主要为罢工/政府裁员扰动）', CN:'1-10月城镇调查失业率均值', JP:'10月 2.4%（历史低位）', EU:'10月 6.6%（欧元区劳动力市场依然偏紧）'},
    src:'各国调查口径与参考月不同，见注。' },
  rate: { label:'政策利率', unit:'%', ref:null,
    v:{US:4.13, CN:3.00, JP:1.25, EU:2.50},
    note:{US:'联邦基金利率 4.00–4.25%（12-09加息25bp，年内第二次；点阵图2027年底4.6%=再加两次，1月加息概率约80%）', CN:'LPR 1年期（5年以上3.50%；连续未变）', JP:'BOJ 无担保隔夜利率（12-18会议临近、加息预期高）', EU:'ECB 存款便利利率（12-17会议临近；通胀回落后压力缓解）'},
    src:'美国取区间中值；中国为LPR报价利率而非政策利率，仅作宽松度参照。' }
};"""
rep(s[s.index("const MACRO = {"):s.index("const MTABS")], NEW_MACRO + "\n", "MACRO")

# ---------- 4) TECH + TECH_SIG ----------
NEW_TECH = """const TECH = {
  SPX:  {rsi:36.8, kdjJ:-8.6, macdHist:-0.157, macdCross:'dead', kdjCross:'none', bollPos:0.15, trend:'空头排列', vol:0.83, chg5:-3.13},
  RUT:  {rsi:38.4, kdjJ:-12.3, macdHist:-0.200, macdCross:'dead', kdjCross:'none', bollPos:0.17, trend:'空头排列', vol:0.97, chg5:-4.55},
  CSI300:{rsi:46.7, kdjJ:27.0, macdHist:0.162, macdCross:'none', kdjCross:'none', bollPos:0.54, trend:'站上20日线', vol:0.85, chg5:0.40},
  HSI:  {rsi:40.1, kdjJ:44.7, macdHist:0.094, macdCross:'golden', kdjCross:'golden', bollPos:0.35, trend:'空头排列', vol:0.77, chg5:-0.08},
  N225: {rsi:45.1, kdjJ:5.0, macdHist:0.166, macdCross:'none', kdjCross:'none', bollPos:0.42, trend:'空头排列', vol:0.85, chg5:-1.43},
  SX5E: {rsi:37.9, kdjJ:10.4, macdHist:-0.055, macdCross:'dead', kdjCross:'dead', bollPos:0.20, trend:'空头排列', vol:1.15, chg5:-2.41}
};"""
rep(s[s.index("const TECH = {"):s.index("const TECH_SIG")], NEW_TECH + "\n", "TECH")

NEW_SIG = """const TECH_SIG = {
  SPX:  '空头排列+MACD死叉、RSI 36.8偏弱、近5日-3.1%——FOMC鹰派点阵图+Nscale叫停引爆AI融资担忧，加息落地未能带来喘息，量能萎缩中下跌动能趋缓但右侧未现',
  RUT:  '空头排列+MACD死叉、KDJ超卖区（J值-12）——中小盘跟随大盘回调，1月加息80%定价压制利率敏感型资产，超卖后技术性反弹随时可能但趋势未转',
  CSI300:'站上20日线（六大指数唯一）+MACD红柱——11月PMI回升+政策预期+全球资金轮动，独立走强于全球跌市，右侧信号渐明',
  HSI:  'MACD与KDJ双金叉、RSI 40低位回升——空头排列中率先出现修复信号，南向资金+中国资产轮动是主驱动，20日线得而复失后再度争取',
  N225: '空头排列但RSI 45已自超卖区修复、近5日-1.4%——BOJ 12-18加息压制估值，盈利与日元是企稳前提，高波动阶段',
  SX5E: '空头排列+双死叉、量能放大1.15——跟随美股回调但核心通胀快速回落（2.4%）提供ECB转鸽想象，技术上仍最弱之一'
};"""
rep(s[s.index("const TECH_SIG = {"):s.index("};", s.index("const TECH_SIG = {"))+2], NEW_SIG, "TECH_SIG")

# ---------- 5) RETS ----------
NEW_RETS = """const RETS = [
  {k:'ytd', label:'年初至今', f:'ytd', note:'年初至今：日经225（+16.8%）领先但已自高点回撤18.8%；罗素2000（+7.7%）反超标普500（+4.2%）；沪深300（-13.5%）与恒指（-13.0%）垫底——中国资产的估值折让进一步加深。'},
  {k:'m1',  label:'近1月',   f:'m1',  note:'近1月：全球普跌——欧股（-7.3%）与标普（-6.5%）领跌（AI融资担忧+鹰派点阵图）；沪深300（-0.2%）与恒指（-5.7%）中前者近乎持平，独立行情是12月最大亮点。'},
  {k:'m3',  label:'近3月',   f:'m3',  note:'近3月：六大指数全线收跌，欧股（-10.5%）、恒指（-10.1%）、沪深300（-11.2%）领跌——全球风险资产进入集体回调通道。'},
  {k:'m6',  label:'近6月',   f:'m6',  note:'近6月：无正收益市场——日经（-11.0%）与沪深300（-16.1%）最深；本轮回调已属全球性、跨市场。'},
  {k:'y1',  label:'近1年',   f:'y1',  note:'近1年：日经（+15.6%）与罗素（+4.8%）领先；中国两大指数跌逾12%——日美牛市与中国熊市的分化年，但12月起差距开始收敛。'}
];"""
rep(s[s.index("const RETS = ["):s.index("];", s.index("const RETS = ["))+2], NEW_RETS, "RETS")

# ---------- 6) 曲线 ----------
rep("""  const NOW  = [4.03,4.21,4.26,4.40,4.61,4.68,4.74,4.83,4.95,5.35,5.32]; // 2026-11-03
  const PREV = [3.71,3.70,3.76,3.78,3.95,3.98,4.08,4.26,4.45,5.01,5.02]; // 2026-05-04""",
"""  const NOW  = [4.29,4.36,4.54,4.70,4.78,4.75,4.78,4.84,4.93,5.35,5.30]; // 2026-12-10
  const PREV = [3.69,3.78,3.81,3.85,4.05,4.09,4.18,4.31,4.45,4.96,4.95]; // 2026-06-11""", "curve NOW/PREV")

rep("""  const NOTES = {
    4:'2s10s：+50bp → +34bp；2Y半年+66bp（加息定价集中处）',
    8:'3M10Y维持约+74bp；10Y半年+50bp',
    9:'20Y为全曲线最高（5.35%）；20Y–30Y倒挂-3bp（供给/期限溢价集中处）',
    10:'5s30s由+94bp收窄至+58bp——熊平的主要贡献段'
  };
  const FFR = 3.875;""",
"""  const NOTES = {
    4:'2s10s：+40bp → +15bp（熊平加剧）；2s3s倒挂-3bp',
    8:'1Y半年+85bp（加息定价前移最集中处）；3M10Y由+74bp收窄至+57bp',
    9:'20Y为全曲线最高（5.35%）；20Y–30Y倒挂转为+5bp',
    10:'5s30s由+77bp收窄至+52bp——加息预期主导的压平'
  };
  const FFR = 4.125;""", "curve NOTES/FFR")

rep("""  el('text', {x:W-R-4, y:y(FFR)-5, 'text-anchor':'end', 'font-size':10.5, fill:'var(--ink-3)'}, svg).textContent = '联邦基金利率中值 3.875%（半年前 3.625%）';""",
"""  el('text', {x:W-R-4, y:y(FFR)-5, 'text-anchor':'end', 'font-size':10.5, fill:'var(--ink-3)'}, svg).textContent = '联邦基金利率中值 4.125%（半年前 3.875%）';""", "FFR label")

rep("""  const leg = [ ['2026-10-29（最新）','var(--c-us)'], ['2026-04-29（半年前）','var(--ink-3)'] ];""",
"""  const leg = [ ['2026-12-10（最新）','var(--c-us)'], ['2026-06-11（半年前）','var(--ink-3)'] ];""", "curve legend")

# ---------- 7) 利差 ----------
ig, hy, ccc = md["IG"], md["HY"], md["CCC"]
D_STR = json.dumps([r[0] for r in ig], separators=(",",":")).replace('"',"'")
IG_STR = json.dumps([int(r[1]) for r in ig], separators=(",",":"))
HY_STR = json.dumps([int(r[1]) for r in hy], separators=(",",":"))
CCC_STR = json.dumps([int(r[1]) for r in ccc], separators=(",",":"))
old_d = re.search(r'const D = \[.*?\];', s, re.S).group(0)
rep(old_d, f"const D = {D_STR};", "spread D")
rep(re.search(r'const IG  = \[.*?\];', s, re.S).group(0), f"const IG  = {IG_STR};", "spread IG")
rep(re.search(r'const HY  = \[.*?\];', s, re.S).group(0), f"const HY  = {HY_STR};", "spread HY")
rep(re.search(r'const CCC = \[.*?\];', s, re.S).group(0), f"const CCC = {CCC_STR};", "spread CCC")
rep("yMin:70,  yMax:96", "yMin:70,  yMax:100", "IG yMax")
rep("yMin:250, yMax:360", "yMin:250, yMax:390", "HY yMax")
rep("yMin:820, yMax:1300", "yMin:820, yMax:1420", "CCC yMax")
# 高点标注：HY 全期高点
hy_max = max(int(r[1]) for r in hy); hy_max_date = [r[0] for r in hy if int(r[1])==hy_max][0]
rep("""  const hi = D.indexOf('2026-03-27');
  el('circle', {cx:x(hi), cy:yv(1,HY[hi]), r:3, fill:'var(--c-cn)', stroke:'var(--surface-1)', 'stroke-width':1.5}, svg);
  el('text', {x:x(hi), y:yv(1,HY[hi])-9, 'text-anchor':'middle', 'font-size':10, fill:'var(--ink-3)'}, svg).textContent = '3-27 高点 342bp';""",
f"""  const hi = D.indexOf('{hy_max_date}');
  el('circle', {{cx:x(hi), cy:yv(1,HY[hi]), r:3, fill:'var(--c-cn)', stroke:'var(--surface-1)', 'stroke-width':1.5}}, svg);
  el('text', {{x:x(hi), y:yv(1,HY[hi])-9, 'text-anchor':'middle', 'font-size':10, fill:'var(--ink-3)'}}, svg).textContent = '{hy_max_date[5:].replace('-','/')} 高点 {hy_max}bp';""", "HY高点标注")

# ---------- 8) 黄金/BTC 周序列（renderAlt 内） ----------
def fred(sid):
    with urllib.request.urlopen(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}", timeout=90) as r:
        t = r.read().decode()
    return [(l.split(",")[0], float(l.split(",")[1])) for l in t.strip().split("\n")[1:] if l.split(",")[1] not in ("", ".")]

btc_all = [r for r in fred("CBBTCUSD") if r[0] >= "2025-10-10"]
btc_w = [[d, round(v,0)] for d, v in btc_all if datetime.date.fromisoformat(d).weekday() == 4]

from futu import OpenQuoteContext, KLType, AuType
ctx = OpenQuoteContext(host="127.0.0.1", port=11111)
ret, kl, _ = ctx.request_history_kline("US.GLD", start="2025-10-01", end=datetime.date.today().isoformat(),
                                       ktype=KLType.K_DAY, autype=AuType.QFQ, max_count=400)
ctx.close()
gld_daily = {str(r["time_key"])[:10]: round(float(r["close"]),2) for _, r in kl.iterrows()}
gld_w = [[d, gld_daily[d]] for d in sorted(gld_daily) if datetime.date.fromisoformat(d).weekday() == 4]
# 末点补最新观测（若最新日非周五）
last_gld = sorted(gld_daily)[-1]
if gld_w[-1][0] != last_gld: gld_w.append([last_gld, gld_daily[last_gld]])

D_STR2 = json.dumps([r[0] for r in gld_w], separators=(",",":")).replace('"',"'")
G_STR = json.dumps([r[1] for r in gld_w], separators=(",",":"))
B_STR = json.dumps([int(r[1]) for r in btc_w], separators=(",",":"))
alt_i = s.index("function renderAlt()")
alt_block = s[alt_i:alt_i+8000]
old_d2 = re.search(r'const D = \[.*?\];', alt_block, re.S).group(0)
rep(old_d2, f"const D = {D_STR2};", "alt D")
rep(re.search(r'const GOLD = \[.*?\];', alt_block, re.S).group(0), f"const GOLD = {G_STR};", "alt GOLD")
rep(re.search(r'const BTC  = \[.*?\];', alt_block, re.S).group(0), f"const BTC  = {B_STR};", "alt BTC")

# ---------- 9) 日期横幅 ----------
rep("数据截至 2026-11-04（行情为 11-03/04 收盘，来源见页脚）", "数据截至 2026-12-14（行情为 12-11 美股 / 12-14 中港股收盘，来源见页脚）", "数据截至1")
rep("数据截至 2026-11-04（行情为 11-03/04 收盘，来源见页脚）", "数据截至 2026-12-14（行情为 12-11 美股 / 12-14 中港股收盘，来源见页脚）", "数据截至2", must=False)
s = s.replace("Global Macro & Asset Allocation Review · 2026年11月", "Global Macro & Asset Allocation Review · 2026年12月")
s = s.replace("全球宏观与资产配置分析 · 2026年11月", "全球宏观与资产配置分析 · 2026年12月")
print("title updated")

open(P, "w", encoding="utf-8", newline="\n").write(s)
print("SAVED. GLD周线:", len(gld_w), "末点", gld_w[-1], "| BTC周线:", len(btc_w), "末点", btc_w[-1])
