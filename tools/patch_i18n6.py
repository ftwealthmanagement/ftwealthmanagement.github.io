# -*- coding: utf-8 -*-
"""I18N 第六批：央行专区+四经济体卡片（以 missing_i18n3.json 实测键为准，引号归一化匹配）"""
import sys, io, os, json, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
BASE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(os.path.dirname(BASE), "index.html")
s = open(P, encoding="utf-8").read()

# 我方翻译（键按引号无关方式书写，脚本会归一化后与实测片段配对）
T = {
# ===== 美国卡 =====
"美国 — 增长韧性 + 核心再通胀 + 鹰派落地":"US — resilient growth + core reflation + hawkish delivery",
"Q3 GDP修正值年化":"Q3 GDP annualized revision ",
"（12-23终值待公布；消费与AI投资强劲）；11月CPI同比":" (final due Dec 23; consumption and AI investment strong); November CPI y/y ",
"（能源环比-4.6%拉低整体、环比-0.1%为6月来首次转负），但":" (energy -4.6% m/m dragged headline; -0.1% m/m, first negative since June), but ",
"核心2.9%创5月来新高":"core 2.9%, highest since May",
"、住房环比加速至+0.4%——通胀黏性给了鹰派底气。劳动力市场信号分化：失业率":", shelter accelerating to +0.4% — sticky inflation emboldens the hawks. Mixed labor signals: unemployment ",
"，11月非农":"； November payrolls ".replace("；","; "),
"-0.6万":"-6k",
"（负增长但主要为罢工/政府裁员扰动）、初请失业金维持低位——招聘放缓但裁员未起。12-09 FOMC加息25bp至":" (negative but largely strike/government layoffs); jobless claims still low — hiring slowing, layoffs not starting. The Dec 9 FOMC hiked 25bp to ",
"（12-0全票），点阵图2027年底中值从4.1%大幅上修至":" (12-0 unanimous), with the dot-plot 2027 median revised sharply up from 4.1% to ",
"——\"更高更久\"从市场猜测变成官方路径，1月加息概率约80%。":" — 'higher for longer' went from market guess to official path; ~80% January odds.",
"\"滞胀式边缘\"的判定维持，紧缩正在从风险变成路径。":"The 'stagflationary edge' call stands — tightening is turning from risk into path.",
"GDP（Q3 修正值，年化）":"GDP (Q3 revised, annualized)",
"+4.3%（终值 12-23 公布；消费与AI投资强劲）":"+4.3% (final Dec 23; consumption and AI investment strong)",
"CPI（11月，同比）":"CPI (Nov, y/y)",
"+3.7%（核心2.9%创5月新高、住房+0.4%加速——黏性未解）":"+3.7% (core 2.9% a 5-month high, shelter +0.4% — stickiness unresolved)",
"失业率（11月）":"Unemployment (Nov)",
"4.0%；非农-0.6万（罢工/政府裁员扰动为主）":"4.0%; payrolls -6k (mostly strike/government layoffs)",
"制造业PMI（ISM，11月）":"Manufacturing PMI (ISM, Nov)",
"55.4（连续11个月扩张；新订单56.9走强）":"55.4 (11th month of expansion; new orders 56.9 stronger)",
"4.00–4.25%（12-09加息25bp，12-0全票；年内第二次）":"4.00–4.25% (Dec 9 hike, 12-0 unanimous; second this year)",
"关键日历":"Key calendar",
"PCE（12-23）、2027年1月FOMC（加息约80%定价）":"PCE (Dec 23), January 2027 FOMC (~80% hike odds priced)",
# ===== 中国卡 =====
"中国 — 通胀回落 + PMI回升 + 宽松空间全球独有":"China — inflation easing + PMI rebounding + globally unique easing space",
"11月CPI同比":"November CPI y/y ",
"（连续两月回落）、核心0.8%低位；":" (second straight slowdown), core 0.8% low; ",
"PPI +5.3%自7月以来首次回落":"PPI +5.3%, the first pullback since July",
"——上游涨价压力边际缓和。制造业PMI回升至":" — upstream price pressure easing at the margin. Manufacturing PMI back to ",
"（+0.1，仍收缩但止跌）、财新51.6连续12个月扩张、新订单与生产分项走强——\"外热内冷\"出现边际改善的初步信号。政策端：LPR连续19个月未动，通胀0.6%使中国仍是":" (+0.1, still contracting but stabilizing), Caixin 51.6 in a 12th month of expansion with new orders and output strengthening — first signs of marginal improvement in 'hot abroad, cold at home'. Policy: LPR unchanged for 19 months, and 0.6% inflation keeps China ",
"全球唯一有大幅宽松空间的主要经济体":"the only major economy with room for large easing",
"；11月央行黄金储备续增。全球跌市中沪深300近1月仅-0.2%、六大指数唯一站上20日线——\"政策空间+估值折让+资金轮动\"的三重定价正在展开，12月政策窗口是下一个观察点。":"; PBoC gold reserves rose again in November. CSI 300 just -0.2% over the month in a global selloff, the only index of six above its 20-DMA — the triple pricing of policy space + valuation discount + rotation is unfolding; the December policy window is the next watch point.",
"CPI/PPI（11月，同比）":"CPI/PPI (Nov, y/y)",
"+0.6% / +5.3%（PPI自7月首次回落；核心0.8%）":"+0.6% / +5.3% (PPI's first pullback since July; core 0.8%)",
"制造业PMI（官方，11月）":"Manufacturing PMI (official, Nov)",
"49.4（+0.1回升；财新51.6连续12个月扩张）":"49.4 (+0.1 rebound; Caixin 51.6, 12th month of expansion)",
"3.00% / 3.50%（连续19个月未变）":"3.00% / 3.50% (unchanged for 19 months)",
"政策空间":"Policy space",
"通胀0.6%+PPI回落——全球唯一的大幅宽松空间":"0.6% inflation + PPI pullback — the world's only large easing option",
"独立行情":"Independent rally",
"沪深300六大指数唯一站上20日线；央行11月购金续增":"CSI 300 the only one of six above its 20-DMA; PBoC gold buying continued in November",
# ===== 日本卡 =====
"日本 — 通胀超调 + 12-18加息在即 + 股市深度回调":"Japan — inflation overshooting + Dec 18 hike imminent + deep equity correction",
"11月东京核心CPI":"November Tokyo core CPI ",
"（连续3个月超2%目标）、全国核心（除生鲜能源）":" (3rd month above the 2% target), nationwide core (ex-fresh food & energy) ",
"——工资-物价循环继续兑现，":" — the wage-price cycle keeps delivering, ",
"12-18加息25bp至1.50%已是基准情形":"a Dec 18 hike of 25bp to 1.50% is already the base case",
"（否则才是意外）；2027年1月起ETF出售翻倍至8,600亿日元/年，正常化从利率扩展到资产负债表。股市在为一切提前定价：":" (the surprise would be no hike); ETF sales double from January 2027 to ¥860bn/year — normalization is extending from rates to the balance sheet. Equities are pricing it all ahead of time: ",
"日经距10月高点回撤18.8%":"the Nikkei is -18.8% from October's peak",
"、近3月-8.2%——AI重定价+日元拐点双杀，但制造业PMI 54.1连续扩张、盈利年增约+9.5%的基本面未变——":", -8.2% over three months — an AI repricing + yen inflection double blow, though PMI 54.1 still expanding and earnings ~+9.5% y/y: ",
"回调是估值与头寸问题，不是景气问题":"the correction is a valuation and positioning problem, not a cycle problem",
"核心CPI（11月，同比）":"Core CPI (Nov, y/y)",
"东京2.9%（连续3个月超2%目标）；全国核心2.5%":"Tokyo 2.9% (3rd month above 2%); nationwide core 2.5%",
"制造业PMI":"Manufacturing PMI",
"54.1（连续扩张；盈利年增约+9.5%）":"54.1 (still expanding; earnings ~+9.5% y/y)",
"BOJ 政策利率":"BOJ policy rate",
"1.25%（12-18加息至1.50%为基准情形、几乎全定价）":"1.25% (a Dec 18 hike to 1.50% is the base case, almost fully priced)",
"日经225":"Nikkei 225",
"距10月高点-18.8%、近3月-8.2%——最强主线成回撤最深":"-18.8% from October's peak, -8.2% over three months — the strongest theme became the deepest correction",
"估值":"Valuation",
"TTM约18.3 / 远期约15.0——较美股折让重新扩大":"TTM ~18.3 / forward ~15.0 — the US discount has widened again",
"缩表":"Run-off",
"2027年1月起ETF出售翻倍至8,600亿日元/年":"ETF sales double to ¥860bn/year from January 2027",
# ===== 欧元区卡 =====
"欧元区 — 通胀快速降温 + 12-17或按兵不动":"Euro area — inflation cooling fast + Dec 17 hold likely",
"11月调和CPI初值":"November flash HICP ",
"（自10月4.0%回落）、核心":" (down from October's 4.0%), core ",
"明显降温——欧元区\"能源通胀\"消退得比美国更快，":" cooling notably — euro-area 'energy inflation' is fading faster than America's, ",
"12-17 ECB会议的加息压力大幅缓解":"sharply easing hike pressure on the Dec 17 ECB meeting",
"、甚至打开2027年转鸽想象；这与美国核心2.9%创5月新高形成鲜明对照。实体面：11月制造业PMI ":", even opening dovish hopes for 2027 — a stark contrast with US core CPI at a 5-month high. Real economy: November manufacturing PMI ",
"（德国55.1带动）仍在扩张，Q3盈利+21%（斯托克600口径）托底。技术面空头排列+双死叉是六大指数最弱之一——":" (Germany 55.1 leading) still expanding, with Q3 earnings +21% (Stoxx 600) as support. Technically bear alignment + double death cross is among the weakest of six — ",
"但核心通胀快速回落是欧股独有的看多期权":"but fast-cooling core inflation is Europe's unique call option",
"CPI（11月初值，同比）":"CPI (Nov flash, y/y)",
"3.7%（自10月4.0%回落）；核心2.4%明显降温":"3.7% (down from 4.0%); core 2.4% cooling notably",
"制造业PMI（11月）":"Manufacturing PMI (Nov)",
"53.0（德国55.1带动，仍在扩张）":"53.0 (Germany 55.1 leading, still expanding)",
"ECB 存款利率":"ECB deposit rate",
"2.50%（12-17会议：通胀降温、加息压力大幅缓解）":"2.50% (Dec 17 meeting: inflation cooling, hike pressure sharply reduced)",
"盈利":"Earnings",
"Q3 +21%（斯托克600口径）托底":"Q3 +21% (Stoxx 600) providing support",
"政策分化":"Policy divergence",
"ECB转鸽想象 vs 美联储\"还要再加两次\"——全球最大政策路径分化":"ECB dovish hopes vs the Fed's 'two more hikes' — the world's biggest policy-path divergence",
"技术面":"Technicals",
"空头排列+双死叉——六大指数最弱之一":"bear alignment + double death cross — among the weakest of six",
# ===== 央行专区 intro =====
"12月三大央行剧本分化：Fed 12-09加息落地（4.00–4.25%）且点阵图上修（2027年4.6%=再加两次），BOJ 12-18加息几乎全定价（1.50%），ECB 12-17因通胀快速降温（核心2.4%）加息压力大幅缓解；中国LPR连续19个月未动、宽松空间全球独有。以下前瞻基于各家官方点阵图/预测、路透调查与主流媒体报道，均为预期而非承诺。":"The December scripts diverge: the Fed delivered on Dec 9 (4.00–4.25%) with dots revised up (4.6% end-2027 = two more hikes), the BOJ's Dec 18 hike is almost fully priced (1.50%), and the ECB's Dec 17 hike pressure has eased sharply on fast-cooling inflation (core 2.4%); China's LPR is unchanged for 19 months with globally unique easing space. Forward views below are based on official dot plots/projections, Reuters surveys and major media — expectations, not commitments.",
# ===== Fed 卡 =====
"鹰派落地 · \"更高更久\"官方化":"Hawkish delivery · 'higher for longer' officialized",
"联邦基金利率 · 12-09 加息25bp（12-0全票，Cook与Hammack的加息主张兑现）":"Fed funds · Dec 9 hike, 25bp (12-0 unanimous, Cook and Hammack's hike call vindicated)",
"9-16加息至3.75–4.00% → 10-28按兵不动（两票异议） → 12-09加息至4.00–4.25%":"Sep 16 hike to 3.75–4.00% → Oct 28 hold (two dissents) → Dec 9 hike to 4.00–4.25%",
"下次会议":"Next meeting",
"2027年1月（加息概率约80%）":"January 2027 (~80% hike odds)",
"近期关键输入":"Recent key inputs",
"11月CPI核心2.9%创5月新高；点阵图2027年底中值4.1%→4.6%":"November core CPI 2.9%, a 5-month high; dots 2027 median 4.1%→4.6%",
"沃什\"通胀没有恶化\"的安抚未能对冲点阵图——12月点阵图把2027年底中值从4.1%大幅上修至4.6%（还要再加两次），":"Warsh's reassurance that inflation isn't worsening couldn't offset the dots — the December plot revised the 2027 median sharply from 4.1% to 4.6% (two more hikes). ",
"这是12月利率资产最重要的边际变化":"This is December's most important marginal change for rates",
"：决议当天市场温和（10Y -9bp），但1月加息概率随即升至约80%，前端利率被锁死在高位。":": the day's reaction was muted (10Y -9bp), but January odds rose to ~80% immediately, locking the front end high.",
"利率路径前瞻（12月点阵图中值）：":"Rate path outlook (December dot-plot medians): ",
"2027年底 ":"End-2027 ",
"（再加两次）→ 更远端路径待1月SEP更新。":" (two more hikes) → the path beyond awaits the January SEP.",
"最大矛盾：":"Biggest tension: ",
"ISM 55.4连续11个月扩张 vs 11月非农-0.6万（罢工/政府裁员扰动）——若2027年上半年加息集中兑现后就业持续走弱，\"点阵图下修\"会触发久期行情（但那是2027年中的故事）。":"ISM 55.4 in an 11th month of expansion vs November payrolls -6k (strike/government layoffs) — if jobs keep weakening after the H1 2027 hikes land, a downward dot revision would trigger a duration rally (but that's a mid-2027 story).",
# ===== PBoC 卡 =====
"按兵不动 · 宽松期权全球独有":"On hold · globally unique easing option",
"1年期LPR（5年以上3.50%）· 自2025年5月起连续19个月未变":"1Y LPR (5Y+ 3.50%) · unchanged since May 2025, 19 straight months",
"7天逆回购 1.40%（连续19个月未动）":"7-day reverse repo 1.40% (unchanged for 19 months)",
"结构性工具先行（11-04再贷款利率下调至1%）；11月黄金储备续增":"Structural tools first (Nov 4 relending rate cut to 1%); gold reserves rose again in November",
"通胀0.6%、PPI自7月首次回落、PMI 49.4止跌回升——宽松的必要性仍在，但必要性≠紧迫性：央行维持\"结构性工具先行、总量宽松后置\"。美联储点阵图\"2027再加两次\"意味着中美利差约束将更长——宽松节奏偏慢。":"Inflation 0.6%, PPI's first pullback since July, PMI 49.4 stabilizing — easing is still necessary, but necessary ≠ urgent: the PBoC keeps 'structural tools first, aggregate easing later'. The Fed's 'two more hikes' means the China-US rate constraint lasts longer — easing stays slow-paced.",
"方向向下、节奏偏慢。":"Direction down, pace slow.",
"中国仍是全球主要经济体中唯一持有\"降息期权\"的央行":"China remains the only major-economy central bank holding a 'rate-cut option'",
"——0.6%通胀+PMI回升+全球资金轮动正在把这个期权的行权概率推高；12月政策窗口（中央经济工作会议前后）是下一个观察点，A股/港股的独立行情是宽松期权的市场化预演。":" — 0.6% inflation, a PMI rebound and global rotation are raising the odds of exercising it; the December policy window (around the Central Economic Work Conference) is next, and the A/H independent rally is the market's rehearsal of the easing option.",
# ===== BOJ 卡 =====
"通胀超调 · 12-18加息基准情形":"Inflation overshoot · Dec 18 hike is the base case",
"无担保隔夜利率 · 12-18 会议加息25bp至1.50%为基准情形":"Overnight rate · a Dec 18 hike of 25bp to 1.50% is the base case",
"6-16加至1.00% → 9-18加至1.25%（31年最高） → 10-30按兵不动 → 12-18加息在即":"Jun 16 to 1.00% → Sep 18 to 1.25% (31-year high) → Oct 30 hold → Dec 18 hike imminent",
"12-18（加息几乎完全定价）":"Dec 18 (hike almost fully priced)",
"通胀与缩表":"Inflation & run-off",
"11月东京核心2.9%（连续3个月超2%）；2027年1月起ETF出售翻倍至8,600亿日元/年":"November Tokyo core 2.9% (3rd month above 2%); ETF sales double to ¥860bn/year from January 2027",
"植田和男\"并非停止加息、将适时调整\"——10-30首次确认通胀达标后，11月东京核心2.9%继续超调，12-18落地只是时间问题；":"Ueda's 'not done hiking, will adjust in due course' — after October's first formal confirmation of the inflation target being met, Tokyo core at 2.9% keeps overshooting, so Dec 18 is only a matter of time; ",
"真正的新变量是2027年1月起ETF出售翻倍的缩表路径在压估值":"the real new variable is the doubled ETF-sales run-off from January 2027 compressing valuations",
"——正常化从利率扩展到资产负债表。":" — normalization is extending from rates to the balance sheet.",
"12-18加息25bp至1.50%是基准情形（否则才是意外）。":"A Dec 18 hike of 25bp to 1.50% is the base case (the surprise would be no hike).",
"关键变量是日元：":"The key variable is the yen: ",
"套息平仓风险外溢全球（美元/日元在干预区间内波动）。对日经225而言，-18.8%的回撤已部分定价加息——落地后若不超预期鹰派，分批窗口重新打开；若叠加鹰派指引（2027年再加），则下一段波动刚刚开始。":"carry-unwind spillovers are going global (USD/JPY trading within the intervention band). For the Nikkei, the -18.8% drawdown has already priced part of the hike — if the delivery isn't more hawkish than expected, the scale-in window reopens; with hawkish guidance (more in 2027), the next leg of volatility is just beginning.",
# ===== ECB 卡 =====
"通胀降温 · 12-17或按兵不动":"Inflation cooling · Dec 17 hold likely",
"存款便利利率（MRO 2.65% / 边际借贷 2.90%）· 12-17 会议在即":"Deposit rate (MRO 2.65% / marginal 2.90%) · Dec 17 meeting imminent",
"年初2.00% → 6月加至2.25% → 9-10加至2.50% → 10-29按兵不动":"2.00% at start → Jun to 2.25% → Sep 10 to 2.50% → Oct 29 hold",
"12-17（通胀降温，加息压力大幅缓解）":"Dec 17 (inflation cooling, hike pressure sharply reduced)",
"通胀与景气":"Inflation & activity",
"11月初值3.7%（核心2.4%明显降温）；11月PMI 53.0仍在扩张":"November flash 3.7% (core 2.4% cooling notably); November PMI 53.0 still expanding",
"10-29会议把能源冲击列为通胀的主要驱动、拉加德维持\"保持警惕\"；11月初值给了答案——通胀自4.0%回落至3.7%、核心2.4%快速降温，加息压力大幅缓解，甚至打开2027年转鸽想象——":"The Oct 29 meeting named the energy shock as the main inflation driver and Lagarde stayed 'vigilant'; November's flash provided the answer — inflation down from 4.0% to 3.7%, core 2.4% cooling fast, hike pressure sharply reduced and dovish 2027 hopes opening — ",
"与美联储\"还要再加两次\"形成全球政策路径的最大分化。":"the sharpest global policy divergence from the Fed's 'two more hikes'.",
"基准情形从\"12月加息概率过半\"转为":"The base case shifts from 'December hike odds above half' to ",
"\"按兵不动+偏鸽表态\"":"'hold + dovish tone'",
"——若12-17确认通胀回落趋势，欧股可能是2027年第一个获得估值修复的市场（核心通胀回落是欧股独有的看多期权）。两难大幅缓解：通胀3.7%回落中 vs 增长仍在扩张（PMI 53.0）。":" — if Dec 17 confirms the disinflation trend, European equities could be 2027's first to see valuation repair (fast-cooling core inflation is Europe's unique call option). The dilemma has eased sharply: inflation 3.7% and falling vs growth still expanding (PMI 53.0).",
# ===== 整合观察 =====
"① 政策利率的全球分化在12月成型。":"① Global policy-rate divergence took shape in December. ",
"美国4.00–4.25%且\"还要再加两次\"（1月约80%定价）→ 欧元区2.50%且通胀降温、转鸽想象浮现 → 日本1.25%且12-18加息在即 → 中国3.0% LPR\"可降未降\"——Fed的\"更高更久\"与ECB的转鸽期权同月出现，10Y美债4.93%高位对全球估值的约束未解除。":"The US at 4.00–4.25% with 'two more hikes' (~80% January odds) → the euro area at 2.50% with cooling inflation and dovish hopes → Japan at 1.25% with a Dec 18 hike imminent → China's 3.0% LPR 'could cut but hasn't' — the Fed's 'higher for longer' and the ECB's dovish option appeared in the same month, and 10Y UST at 4.93% still constrains global valuations.",
"② 通胀的\"两种世界\"在强化。":"② The 'two worlds' of inflation are strengthening. ",
"西方黏性（美核心2.9%创5月新高、日东京核心2.9%）vs 中国独自低通胀（CPI 0.6%、PPI 5.3%回落）——中国的宽松期权与全球紧缩尾声的组合，是中国资产独立行情的宏观底座。":"Western stickiness (US core 2.9% a 5-month high, Tokyo core 2.9%) vs China's low inflation alone (CPI 0.6%, PPI 5.3% easing) — China's easing option meeting the tail of global tightening is the macro foundation of the independent China rally.",
"③ 制造业共振：AI引擎的燃料正被重新审视。":"③ Manufacturing alignment: the AI engine's fuel is being re-examined. ",
"美55.4 / 日54.1 / 欧53.0 仍在扩张，中国49.4（+0.1回升）——全球共振引擎（AI资本开支+再库存）未变，但Nscale事件让市场开始追问引擎的燃料来源（融资可持续性）。":"US 55.4 / Japan 54.1 / Europe 53.0 still expanding, China 49.4 (+0.1 rebound) — the global engine (AI capex + restocking) is unchanged, but the Nscale affair has markets asking where the fuel comes from (financing sustainability).",
"④ 分裂政府 + 鹰派点阵图：利率路径压倒财政叙事。":"④ Divided government + hawkish dots: the rate path overwhelms the fiscal story. ",
"中期选举后的\"财政收缩+监管收紧\"定价与12月点阵图\"2027再加两次\"叠加——利率路径成为估值的主导变量，这也是\"黄金破位、BTC腰斩、短债为王\"的共同宏观背景。":"The post-midterm pricing of 'fiscal contraction + tighter regulation' stacked on the December dots' 'two more in 2027' — the rate path has become the dominant valuation variable, the common macro backdrop to 'gold breaking down, BTC halved, short duration ruling'.",
}

def norm(t):
    return re.sub(r'[\s""\'\'"‘’“”]', '', t)

segs = json.load(open(os.path.join(BASE, "missing_i18n3.json"), encoding="utf-8"))
tnorm = {}
for zh, en in T.items():
    k = norm(zh)
    if k in tnorm and tnorm[k] != en:
        print("[WARN] 重复归一键:", zh[:40])
    tnorm[k] = (zh, en)

m = re.search(r'window\.GMR_I18N = (\{.*?\})\s*;?\s*</script>', s, re.S)
d = json.loads(m.group(1))
added, unmatched = 0, []
for seg in segs:
    k = norm(seg)
    if k in tnorm:
        d[seg] = tnorm[k][1]; added += 1
    else:
        unmatched.append(seg)
new_js = "window.GMR_I18N = " + json.dumps(d, ensure_ascii=False, separators=(",",":")) + ";\n</script>"
s = s[:m.start()] + new_js + s[m.end():]
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"matched {added}/{len(segs)}，未匹配 {len(unmatched)}：")
for u in unmatched: print(" ·", u[:120])
