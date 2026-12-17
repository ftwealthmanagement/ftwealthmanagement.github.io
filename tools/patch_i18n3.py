# -*- coding: utf-8 -*-
"""I18N 第三批：矩阵/因素/卡片/图表caption 全量补译"""
import sys, io, os, json, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html")
s = open(P, encoding="utf-8").read()

P3 = {
# 支持因素/风险
"盈利仍是锚":"Earnings remain the anchor","博通财报AI收入+245%证明算力需求真实——回调的是估值，不是盈利。":"Broadcom's AI revenue +245% proves compute demand is real — it's valuations repricing, not earnings.",
"中国资产独立行情":"Chinese assets decouple to the upside","沪深300近1月-0.2%、恒指双金叉、11月PMI回升至49.4——全球跌市中唯一走出右侧信号的市场。":"CSI 300 just -0.2% over the month, HSI double golden cross, November PMI back to 49.4 — the only market printing right-side signals amid a global selloff.",
"中国政策空间全球独有":"China's policy space is globally unique","CPI仅0.6%、PPI回落，全球唯一有大幅宽松空间的主要经济体；A股/港股估值折让达历史极值区。":"CPI at just 0.6% with PPI rolling over — the only major economy with room for large easing; A/H valuations at historic-deep discounts.",
"通胀降温的方向未变":"The disinflation direction is intact","11月CPI环比-0.1%（能源拉动）、欧元区核心降至2.4%——供给冲击消退的中期趋势仍在，尽管核心黏性尚存。":"November CPI -0.1% m/m (energy-driven), euro-area core down to 2.4% — the supply-shock unwind continues, though core stickiness remains.",
"美联储过度紧缩":"Fed overtightening","点阵图2027年再加两次、1月加息概率约80%——11月核心CPI 2.9%创5月新高、住房+0.4%加速，\"过度紧缩→增长放缓\"的滞胀风险在累积（11月非农已-0.6万）。":"Dots imply two more hikes in 2027, ~80% January odds — core CPI 2.9% (5-month high) with shelter accelerating; stagflation risk is building (November payrolls already -6k).",
"AI基建融资链断裂风险":"AI infrastructure financing-chain risk","Nscale叫停$45B数据中心是首张多米诺——数千亿资本开支依赖融资的市场正被重新定价，英伟达10-Q风波与Adobe指引失色加重质疑。":"Nscale halting its $45B data center is the first domino — a market financing hundreds of billions of capex is being repriced; the NVIDIA 10-Q affair and Adobe's weak guide deepen the doubt.",
"日元拐点正在兑现":"The yen inflection is arriving","东京核心CPI 2.9%、12-18 BOJ加息预期高——日经回撤18.8%只是预演，趋势性日元升值会引发套息平仓外溢。":"Tokyo core CPI 2.9% with a BOJ hike expected Dec 18 — the Nikkei's 18.8% drawdown is a preview; a sustained yen rally would trigger carry-unwind spillovers.",
"信用利差走阔未止":"Spread widening unfinished","HY 376bp创年内新高、CCC 1,381bp、IG 97bp脱离全年低位区——\"先最弱、后全体\"的重定价继续蔓延，融资环境收紧与AI资本开支互相挤压。":"HY at 376bp (YTD high), CCC 1,381bp, IG 97bp off the year's lows — the 'weakest first, then everyone' repricing continues; tighter financing and AI capex are squeezing each other.",
# 矩阵观点列
"等BOJ落地 · 回调分批":"Wait for BOJ, then scale in","回调分批 · 等右侧":"Scale in on dips — wait for the right side","中性 · 相对持有":"Neutral — hold relatively",
"中性 · 关注转鸽期权":"Neutral — watch the dovish option","右侧信号渐明 · 可守可加":"Right-side signal firming — hold and add",
"短久期为王（久期切换等点阵图下修）":"Short duration rules (extend only when dots revise down)",
"防御持有 · 预期利差走宽":"Defensive hold — expect wider spreads",
"下沿已破 · 分批更谨慎":"Floor broken — scale in with more caution","等右侧（门槛已抬高）":"Wait for the right side (bar raised)",
# 矩阵核心逻辑（10条）
"YTD +16.8%仍全球最高、估值折让扩大，盈利与治理逻辑完好；但回撤18.8%+空头排列，12-18 BOJ加息是单一事件风险，落地前不抢":"YTD +16.8% still world-best with a wider valuation discount; earnings and governance intact — but an 18.8% drawdown in bear alignment, and the Dec 18 BOJ hike is a single-event risk. Don't front-run it",
"Q3盈利+30.2%是锚、回调9.5%后远期PE降至约18.5倍；但AI融资担忧重定价未完+1月加息约80%定价，右侧信号未现（空头排列、RSI 36.8）":"Q3 earnings +30.2% is the anchor, forward PE down to ~18.5x after a 9.5% pullback — but AI-financing repricing is unfinished with ~80% January hike odds; no right-side signal yet (bear alignment, RSI 36.8)",
"YTD +7.7%仍反超标普，小盘盈利在兑现；但1月加息定价直接压制利率敏感型资产，超卖后可能技术性反弹、趋势未转":"YTD +7.7% still beats the S&P with small-cap earnings delivering — but January-hike pricing directly pressures rate-sensitive assets; oversold bounce possible, trend not turned",
"核心通胀快速回落至2.4%、12-17 ECB会议可能出现鸽派转向；但技术面最弱（空头排列+双死叉），盈利托底+估值不贵":"Core CPI quickly down to 2.4% and the Dec 17 ECB could pivot dovish — but technically among the weakest (bear alignment + double death cross); earnings support, valuations not rich",
"MACD+KDJ双金叉、PE约10.1倍；中国独立行情+南向资金是主驱动，全球跌市中的相对韧性正在吸引轮动资金":"MACD+KDJ golden crosses, PE ~10.1x; the China rally and southbound flows are the drivers — relative resilience in a global selloff is attracting rotation money",
"六大指数中唯一站上20日线；11月PMI回升+CPI 0.6%政策空间+PE 13.3历史低区分位——独立行情的引擎在自身政策而非外部流动":"The only index of six above its 20-DMA; November PMI recovery + 0.6% CPI policy space + PE at 13.3 (historically low percentile) — this rally runs on domestic policy, not external liquidity",
"加息落地+点阵图2027再加两次：2Y 4.78%/3M 4.25%的短端票息得到官方路径背书；10Y 4.93%配置价值在改善，但鹰派点阵图下久期风险未消化——切换信号=点阵图下修或衰退数据":"Hike delivered + two more dotted for 2027: the 2Y 4.78%/3M 4.25% carry is officially endorsed; 10Y 4.93% is improving value but duration risk is undigested — switch signals are a downward dot revision or recession data",
"IG 97bp仍在历史低位区、HY 376bp创年内新高——AI资本开支融资潮遇上风险偏好收缩，\"先最弱、后全体\"的重定价未止；高质量短久期仍为防御首选":"IG 97bp still historically tight, HY 376bp a YTD high — the AI capex financing wave meets shrinking risk appetite; 'weakest first, then everyone' is unfinished. High-quality short duration stays the defensive choice",
"12月跌破前低（GLD 340.79、现货约$3,750–3,800，52周新低）、较1月高点回撤约32%；实际利率高企+协会看跌（2027年或再跌10%）——央行购金是长期支撑，短期等企稳信号再分批":"December broke the prior low (GLD 340.79, spot ~$3,750–3,800, a 52-week low), -32% from January's high; high real rates plus the WGC's bearish call (another -10% in 2027) — central-bank buying is long-term support, but wait for stabilization before scaling in",
"$47.6k创52周新低、YTD -46%、单周-10.6%——高利率+融资环境收紧+减半后周期下行的三重叠加；确认信号=ETF净流入连续转正，门槛较上期更高":"$47.6k, a 52-week low; YTD -46%, -10.6% in a week — high rates + tighter financing + post-halving cycle downswing; the confirmation signal remains consecutive positive ETF inflows, bar higher than last month",
# 跟踪信号列
"12-18 BOJ、USDJPY、AI融资链新闻":"Dec 18 BOJ, USDJPY, AI-financing news","1月FOMC、AI融资链、10Y美债":"January FOMC, AI financing chain, 10Y Treasury",
"1月FOMC、小盘盈利兑现、初请失业金":"January FOMC, small-cap earnings delivery, jobless claims",
"12-17 ECB、能源价格、Q3盈利":"Dec 17 ECB, energy prices, Q3 earnings","南向净流入、20日线收复、美债利率":"Southbound flows, retaking the 20-DMA, Treasury yields",
"12月政策窗口、PMI、地产销售":"December policy window, PMI, property sales",
"1月FOMC点阵图、非农、PCE（12-23）":"January FOMC dots, payrolls, PCE (Dec 23)",
"IG是否破100bp、HY/CCC斜率、公司债供给":"Whether IG breaks 100bp, HY/CCC slope, IG supply",
"实际利率、美元指数、央行购金数据":"Real rates, dollar index, central-bank gold data",
"ETF日度资金流、监管立法、融资环境":"Daily ETF flows, regulation, financing conditions",
# 卡片 lead
"标普500报约7,133点（12-10收盘，SPY口径705.29），YTD +4.2%，距10月历史高点回撤9.5%、近1月-6.5%——12月成为年内最差单月。":"S&P 500 ~7,133 (Dec 10; SPY 705.29), YTD +4.2%, -9.5% from October's record, -6.5% on the month — December is the worst month of the year.",
"沪深300报4,007点（12-14），YTD -13.5%但近1月仅-0.2%（标普同期-6.5%）——12月全球普跌中的最强韧性；恒指22,299、近1月-5.7%。":"CSI 300 at 4,007 (Dec 14), YTD -13.5% but only -0.2% over the month (S&P -6.5%) — the strongest resilience of the global selloff; HSI 22,299, -5.7% on the month.",
"日经225报58,772点（12-14），YTD +16.8%仍全球最高，但距10月高点回撤18.8%、近3月-8.2%——最强主线成了回撤最深的主线。":"Nikkei 225 at 58,772 (Dec 14), YTD +16.8% still world-best, but -18.8% from October's peak and -8.2% over three months — the strongest theme became the deepest correction.",
"斯托克50报约5,700点（12-11，欧元口径62.25美元ETF），距8月纪录高点回撤约13.5%、近1月-7.3%——跟随美股的深度回调。":"EuroStoxx 50 ~5,700 (Dec 11; FEZ 62.25 in USD), ~13.5% below August's record, -7.3% on the month — a deep US-led correction.",
"12-09加息落地、点阵图2027年再加两次——\"更高更久\"从市场猜测变成官方路径。12-10曲线：3M 4.36% / 2Y 4.78% / 10Y 4.93% / 30Y 5.30%。":"The Dec 9 hike landed with two more dotted for 2027 — 'higher for longer' went from market guess to official path. Dec 10 curve: 3M 4.36% / 2Y 4.78% / 10Y 4.93% / 30Y 5.30%.",
"12月的走阔进入了\"第二波\"：HY 376bp创年内新高（12-10）、CCC 1,381bp、IG 97bp——AI基建融资担忧直接冲击的就是高收益发行人的资本开支融资链。":"December's widening entered its second wave: HY 376bp a YTD high (Dec 10), CCC 1,381bp, IG 97bp — AI-infrastructure financing fears strike straight at high-yield issuers' capex funding chains.",
"12月的破位是基本面驱动而非流动性挤出：加息落地+点阵图上修+美元走强，金价跌破$3,886前低、创52周新低约$3,750；CPI后反弹站回$3,800只是超卖修复。":"December's breakdown is fundamental, not a liquidity squeeze: hike delivered, dots revised up, dollar stronger — gold broke the $3,886 prior low to a 52-week low near $3,750; the post-CPI bounce to $3,800 is only an oversold repair.",
"10月初84,479的反弹在加息与AI融资担忧面前彻底夭折：$47.6k创52周新低（12-11）、YTD -46%、单周-10.6%——高利率时代融资依赖型资产的定价正在回归。":"October's bounce to 84,479 died against the hike and AI-financing fears: $47.6k, a 52-week low (Dec 11), YTD -46%, -10.6% in a week — the repricing of financing-dependent assets in a high-rate era is underway.",
}

m = re.search(r'window\.GMR_I18N = (\{.*?\})\s*;?\s*</script>', s, re.S)
d = json.loads(m.group(1))
for zh, en in P3.items():
    d[zh] = en
new_js = "window.GMR_I18N = " + json.dumps(d, ensure_ascii=False, separators=(",",":")) + ";\n</script>"
s = s[:m.start()] + new_js + s[m.end():]
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"I18N batch3: {len(P3)} 条，字典总量 {len(d)}")
