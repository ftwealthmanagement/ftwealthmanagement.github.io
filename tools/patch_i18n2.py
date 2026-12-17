# -*- coding: utf-8 -*-
"""I18N 第二批：TECH_SIG + MACRO notes + 章节小结关键句"""
import sys, io, os, json, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html")
s = open(P, encoding="utf-8").read()

PAIRS = {
"空头排列+MACD死叉、RSI 36.8偏弱、近5日-3.1%——FOMC鹰派点阵图+Nscale叫停引爆AI融资担忧，加息落地未能带来喘息，量能萎缩中下跌动能趋缓但右侧未现":
 "Bear alignment + MACD death cross, RSI 36.8 weak, -3.1% over 5 days — hawkish dots plus the Nscale halt ignited AI-financing fears; the hike brought no relief. Downside momentum is fading on shrinking volume, but no right-side signal yet",
"空头排列+MACD死叉、KDJ超卖区（J值-12）——中小盘跟随大盘回调，1月加息80%定价压制利率敏感型资产，超卖后技术性反弹随时可能但趋势未转":
 "Bear alignment + MACD death cross, KDJ deeply oversold (J = -12) — small caps followed the selloff; the ~80% priced January hike weighs on rate-sensitive assets. A technical bounce could come anytime, but the trend hasn't turned",
"站上20日线（六大指数唯一）+MACD红柱——11月PMI回升+政策预期+全球资金轮动，独立走强于全球跌市，右侧信号渐明":
 "Above the 20-DMA (the only one of six) + bullish MACD histogram — November PMI recovery, policy expectations and global rotation: standing strong in a global selloff, right-side signal firming",
"MACD与KDJ双金叉、RSI 40低位回升——空头排列中率先出现修复信号，南向资金+中国资产轮动是主驱动，20日线得而复失后再度争取":
 "MACD + KDJ golden crosses, RSI recovering from 40 — the first repair signals within a bear alignment, driven by southbound flows and China rotation; fighting to retake the 20-DMA",
"空头排列但RSI 45已自超卖区修复、近5日-1.4%——BOJ 12-18加息压制估值，盈利与日元是企稳前提，高波动阶段":
 "Bear alignment but RSI 45 has recovered from oversold, -1.4% over 5 days — the BOJ Dec 18 hike caps valuations; earnings and the yen are the stabilizers. High-volatility phase",
"空头排列+双死叉、量能放大1.15——跟随美股回调但核心通胀快速回落（2.4%）提供ECB转鸽想象，技术上仍最弱之一":
 "Bear alignment + double death cross on rising volume 1.15 — following the US selloff, but fast-cooling core inflation (2.4%) feeds ECB-dovish hopes; still among the weakest technically",
# MACRO v值注释（tooltip）
"11月 3.7%（能源环比-4.6%拉低整体）；核心2.9%创5月来新高、住房环比+0.4%加速": "November 3.7% (energy -4.6% m/m dragged headline); core 2.9%, highest since May, shelter accelerating to +0.4%",
"11月 +0.6%（连续两月回落）；核心0.8%低位；PPI +5.3%自7月首次回落": "November +0.6% (second straight slowdown); core 0.8% low; PPI +5.3%, first pullback since July",
"11月东京核心CPI 2.9%（连续3个月超2%目标）；全国核心（除生鲜能源）2.5%": "November Tokyo core CPI 2.9% (3rd month above 2%); nationwide core (ex-fresh food & energy) 2.5%",
"11月初值 3.7%（自10月4.0%回落）；核心2.4%明显降温": "November flash 3.7% (down from October's 4.0%); core 2.4% cooling notably",
"Q3 环比年化修正值 +4.3%（12-23终值待公布；消费与AI投资强劲）": "Q3 annualized revised +4.3% (final due Dec 23; consumption and AI investment strong)",
"ISM，11月（连续11个月扩张；新订单56.9走强、物价70.2回落）": "ISM, November (11th straight month of expansion; new orders 56.9 stronger, prices 70.2 lower)",
"统计局官方，11月（+0.1回升；财新51.6连续12个月扩张）": "NBS official, November (+0.1 rebound; Caixin 51.6, 12th month of expansion)",
"11月 4.0%（较10月-0.1pp）；11月非农-0.6万（负增长但主要为罢工/政府裁员扰动）": "November 4.0% (-0.1pp vs October); payrolls -6k (negative but largely strike/government layoffs)",
"联邦基金利率 4.00–4.25%（12-09加息25bp，年内第二次；点阵图2027年底4.6%=再加两次，1月加息概率约80%）": "Fed funds 4.00–4.25% (Dec 9 hike, second this year; dots imply two more to 4.6% end-2027, ~80% January odds)",
"虚线为2%通胀目标。美国为整体CPI，日本为东京核心/全国核心，各国发布期不完全一致。": "Dashed line = 2% target. US headline CPI; Japan Tokyo-core/nationwide-core; release dates differ.",
"美Q3为环比年化修正值；日本为财年预测，非季度值。": "US Q3 is annualized revised q/q; Japan is a fiscal-year forecast, not quarterly.",
"虚线为50荣枯线。": "Dashed line = 50 boom-bust line.",
"各国调查口径与参考月不同，见注。": "Survey definitions and reference months differ; see notes.",
"美国取区间中值；中国为LPR报价利率而非政策利率，仅作宽松度参照。": "US = range midpoint; China shows the LPR quote (not a policy rate), for easing context only.",
}

m = re.search(r'window\.GMR_I18N = (\{.*?\})\s*;?\s*</script>', s, re.S)
d = json.loads(m.group(1))
for zh, en in PAIRS.items():
    d[zh] = en
new_js = "window.GMR_I18N = " + json.dumps(d, ensure_ascii=False, separators=(",",":")) + ";"
s = s[:m.start()] + new_js + s[m.end():]
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"I18N batch2: {len(PAIRS)} 条，字典总量 {len(d)}")
