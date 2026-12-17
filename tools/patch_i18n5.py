# -*- coding: utf-8 -*-
"""I18N 第五批：以EN dump实测文本节点为准的最终补译 + 杂项修正"""
import sys, io, os, json, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html")
s = open(P, encoding="utf-8").read()

T = {
"12月破位性质":"Nature of the December break",
"CCC及以下较年初+约510bp（868→1,381bp），自9-18以来+约300bp——":"CCC & below +~510bp YTD (868→1,381bp), +~300bp since Sep 18 — ",
"Global Macro & Asset Allocation Review · 2026年12月":"Global Macro & Asset Allocation Review · December 2026",
"——11月CPI仅+0.6%（连续两月回落）、PPI +5.3%自7月首次回落，全球唯一有大幅宽松空间的主要经济体；③":"— November CPI just +0.6% (second straight slowdown) and PPI +5.3% (first pullback since July): the only major economy with room for large easing; ③ ",
"——8月以来油价走高与长端利率上行构成双重挤压；10Y逼近4.80%→5.0%是\"底线\"，叠加油价>$80将冲击周期股与小盘扩散逻辑。（参考：Yardeni 8,400、RBC 8,150、Evercore提示5–10%回撤情景。）":
 "— Rising oil and long yields since August form a double squeeze; 10Y approaching 4.80%→5.0% is the \"line in the sand\", and oil >$80 would hit cyclicals and the small-cap broadening thesis. (Refs: Yardeni 8,400, RBC 8,150, Evercore flags a 5–10% drawdown scenario.)",
"——英伟达支持的Nscale叫停450亿美元数据中心，市场开始系统性追问数千亿AI资本开支的融资可持续性；英伟达10-Q延迟（内控问题）与Adobe 2027指引低预期加重质疑，但博通财报（AI收入+245%、盘后涨1.5%）证明\"有业绩的AI\"仍在被买单。盈利面未变：Q3 +30.2%、远期PE回调后降至约18.5倍。":
 "— NVIDIA-backed Nscale halting its $45B data center has markets systematically questioning the financing of hundreds of billions in AI capex; NVIDIA's delayed 10-Q and Adobe's weak 2027 guide deepen the doubt, though Broadcom (+245% AI revenue, +1.5% after hours) shows \"profitable AI\" still gets bought. Earnings are unchanged: Q3 +30.2%, forward PE down to ~18.5x.",
"、2s3s出现-3bp微倒挂、3M10Y收窄至+57bp——曲线被加息预期压至临界正斜率；20Y仍为全曲线最高点（5.35%），20Y–30Y倒挂转正为+5bp——供给与期限溢价集中的定价痕迹未消。12月的剧情线：FOMC前夕10Y一度跌破4.98% →":
 ", 2s3s at a -3bp micro-inversion, 3M10Y at +57bp — hike expectations have pressed the curve to a critically positive slope; 20Y remains the peak (5.35%) with 20Y–30Y back to +5bp — supply and term-premium pricing intact. December's story: 10Y briefly broke 4.98% pre-FOMC → ",
"、CCC 1,381bp、IG 97bp——AI基建融资担忧直接冲击的就是高收益发行人的资本开支融资链。":
 ", CCC 1,381bp, IG 97bp — AI-infrastructure financing fears strike straight at high-yield issuers' capex funding chains.",
"、近1月-6.5%——12月成为年内最差单月。":", -6.5% on the month — December is the year's worst month.",
"全年":"YTD ",
"全年 +18bp":"YTD +18bp","全年 +91bp":"YTD +91bp","全年 +513bp":"YTD +513bp",
"全球跌市中的独立行情 · 右侧信号渐明":"Independent rally in a global selloff · right-side signals firming",
"唯一站上20日线":"only one above its 20-DMA",
"机构观点（新）":"Institutional view (new)",
"标普500 Q3盈利+30.2%（连续三季>25%）；博通财报AI收入+245%证明算力需求真实——回调的是估值，不是盈利。":
 "S&P 500 Q3 earnings +30.2% (third straight quarter >25%); Broadcom's AI revenue +245% proves compute demand is real — it's valuations repricing, not earnings.",
"沪深300是六大指数中":"Among the six indices, the CSI 300 is the ",
"（明显降温）——欧元区的\"能源通胀\"消退得比美国更快，12-17 ECB会议的加息压力大幅缓解、甚至打开2027年转鸽想象；这与美国核心2.9%创5月新高形成鲜明对照。景气面：11月制造业PMI 53.0（德国55.1带动）仍在扩张，Q3盈利+21%（斯托克600口径）托底。估值回调后约16.3倍（5年均值14.6），仍不算便宜但压力减轻。":
 "(notably cooler) — euro-area \"energy inflation\" is fading faster than America's, easing pressure on the Dec 17 ECB and even opening dovish hopes for 2027, in sharp contrast with US core CPI at a 5-month high. PMI 53.0 still expanding (Germany 55.1 leading), with Q3 earnings +21% (Stoxx 600) as support. PE ~16.3x after the pullback (5-yr average 14.6) — still not cheap, but the pressure is easing.",
"；广义高收益升至":"; broad high yield up to ",
}

# ---- 正文修正 ----
def rep(old, new, label):
    global s
    if old not in s: print("[MISS]", label); return
    s = s.replace(old, new, 1); print("[ok]", label)

# 页脚/封面标题月份 11月 -> 12月（正文侧）
n = s.count("Global Macro &amp; Asset Allocation Review · 2026年11月")
s = s.replace("Global Macro &amp; Asset Allocation Review · 2026年11月",
              "Global Macro &amp; Asset Allocation Review · 2026年12月")
print(f"[ok] footer title 11月->12月 ×{n}")
# 其余残留的 2026年11月（正文若有）
n2 = len(re.findall(r'2026年11月', s))
s = re.sub(r'2026年11月', '2026年12月', s)
print(f"[ok] 其他 2026年11月 -> 12月 ×{n2-n}")

# LT('全年 ') -> LT('全年')（去掉尾随空格，匹配字典键）
rep("LT('全年 ') + sgn(chg)", "LT('全年') + sgn(chg)", "LT label fix")

# ---- 字典更新 ----
m = re.search(r'window\.GMR_I18N = (\{.*?\})\s*;?\s*</script>', s, re.S)
d = json.loads(m.group(1))
for zh, en in T.items():
    d[zh] = en
# 修正 batch4 误入中文的英文值
for k, v in d.items():
    if isinstance(v, str) and "isn't超" in v:
        d[k] = v.replace("if it isn't超-expectations hawkish", "if it is not more hawkish than expected")
        print("[ok] fixed 超 in:", k[:40])
new_js = "window.GMR_I18N = " + json.dumps(d, ensure_ascii=False, separators=(",",":")) + ";\n</script>"
s = s[:m.start()] + new_js + s[m.end():]
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"batch5: {len(T)} 条，字典总量 {len(d)}")
