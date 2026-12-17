# -*- coding: utf-8 -*-
"""I18N 第四批：按文本节点粒度补全全部未翻译片段（读取 missing_i18n.json）"""
import sys, io, os, json, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html")
s = open(P, encoding="utf-8").read()

T = {
# 核心判断片段
"2026年12月，\"鹰派点阵图 + AI融资担忧\"构成双杀：":"December 2026: a hawkish dot plot plus AI-financing fears delivered a double blow. ",
"12-09 FOMC加息25bp至4.00–4.25%（年内第二次）本身无悬念，真正的冲击来自点阵图——2027年底中值4.6%，还要再加两次，\"更高更久\"从市场猜测变成官方路径，1月加息概率升至约80%；次日Nscale叫停450亿美元AI数据中心引爆\"资本密集型AI基建如何融资\"的系统性担忧，标普单周-4.8%、纳指-5.9%，全球技术面普遍转入空头排列。而11月CPI\"表面降温\"（能源-4.6%拉低整体至3.7%）掩盖了核心2.9%创5月新高的事实。":
 "The Dec 9 hike to 4.00–4.25% was expected — the shock was the dots: a 2027 median of 4.6%, two more hikes, turning 'higher for longer' from market guess to official path, with ~80% January-hike odds. The next day, Nscale halted its $45B AI data center, igniting doubts about how capital-intensive AI infrastructure gets financed; the S&P fell 4.8% in a week and global technicals slid into bear alignment. November CPI 'cooled' on energy (3.7%) but core hit 2.9%, a 5-month high.",
"黑暗中的主线切换：中国资产独立走强":"The ray of light: Chinese assets decoupled to the upside — ",
"——沪深300近1月仅-0.2%、六大指数中唯一站上20日线，恒指MACD+KDJ双金叉，PMI回升+通胀0.6%的政策空间+全球资金轮动三力共振。排序上：":"CSI 300 just -0.2% over the month, the only index of six above its 20-DMA, HSI double golden cross, PMI recovering with 0.6% CPI policy space and global rotation. Ranking: ",
"中国资产（A股+港股：独立行情+政策期权+深度价值）＞美股中小盘（盈利兑现+利率敏感，但1月加息定价是逆风）＞美股大盘（盈利+30%锚在、回调9.5%后估值改善，AI重定价未完）＞欧股（核心通胀快速回落至2.4%、ECB转鸽想象，技术面最弱）＞日股（盈利完好但BOJ 12-18加息+空头排列，回调最深的主线市场）":
 "China (A+H: independent rally + policy option + deep value) > US small caps (earnings delivering, rate-sensitive) > US large caps (+30% earnings anchor, AI repricing unfinished) > Europe (core CPI down to 2.4%, ECB dovish option) > Japan (earnings intact but BOJ Dec 18 hike + bear alignment)",
# 支持因素片段（前缀）
"标普500 Q3盈利+30.2%（连续三季&gt;25%）；博通财报AI收入+245%证明算力需求真实——回调的是估值，不是盈利。":"S&P Q3 earnings +30.2% (third straight quarter >25%); Broadcom's AI revenue +245% proves compute demand is real — valuations repricing, not earnings.",
"六大指数中唯一站上20日线":"the only index of six above its 20-DMA","+MACD红柱——11月PMI回升+政策预期+全球资金轮动，独立走强于全球跌市，右侧信号渐明":" with a bullish MACD histogram — November PMI recovery, policy expectations and global rotation: standing strong in a global selloff",
"全球独有的政策空间":"Globally unique policy space","三力共振的独立行情：①":"Three forces behind the independent rally: ① ","基本面边际改善":"Fundamentals improving at the margin","——11月制造业PMI 49.4（+0.1回升）、财新51.6连续12个月扩张，新订单与生产分项走强；②":"— November manufacturing PMI 49.4 (+0.1 rebound), Caixin 51.6 in a 12th month of expansion, new orders and output strengthening; ② ",
"资金轮动":"Fund flows rotating in","——全球资金从高估值AI链向低估值中国资产轮动，恒指PE约10.1倍、沪深300约13.3倍（历史低区），安全边际足够。地产与内需仍是短板（11月CPI分项中食品-3.7%拖累），但\"估值+政策+轮动\"的三重底部结构正在被市场重新定价。":
 "— Global money is rotating from high-valuation AI into low-valuation China: HSI PE ~10.1x, CSI 300 ~13.3x (historically low). Property and domestic demand remain weak spots (food -3.7% dragged November CPI), but the triple bottom of valuation + policy + rotation is being repriced.",
# 股市卡片段
"标普500报约7,133点（12-10收盘，SPY口径705.29），YTD":"+4.2%","，距10月历史高点回撤":" from October's record, down ",
"，近1月-6.5%——12月成为年内最差单月。":" on the month — December is the year's worst month.",
"两条杀跌主线：①":"Two selloff themes: ① ","12-09 FOMC\"已落地的鹰\"":"the Dec 9 FOMC's 'landed hawk' — ",
"——加息25bp至4.00–4.25%无悬念，点阵图2027年底中值4.6%（再加两次）才是定价冲击，1月加息概率约80%；次日11月CPI\"表面降温\"（能源-4.6%拉低整体至3.7%）却暴露核心2.9%创5月新高、住房环比+0.4%加速——通胀黏性给了鹰派底气；②":
 "— the 25bp hike was a given; the dot-plot median of 4.6% for end-2027 (two more hikes) was the shock, with ~80% January odds. The next day, November CPI 'cooled on the surface' (energy dragged headline to 3.7%) but core hit 2.9%, a 5-month high, with shelter accelerating to +0.4% — sticky inflation emboldens the hawks. ② ",
"AI基建融资担忧":"AI infrastructure financing fears","——英伟达支持的Nscale叫停450亿美元数据中心，市场开始系统性追问数千亿AI资本开支的融资可持续性；英伟达10-Q延迟（内控问题）与Adobe 2027指引低预期加重质疑，但博通财报（AI收入+245%、盘后涨1.5%）证明\"有业绩的AI\"仍在被买单。盈利面未变：Q3 +30.2%、远期PE回调后降至约18.5倍":
 "— NVIDIA-backed Nscale halting its $45B data center has markets systematically questioning the financing of hundreds of billions in AI capex; NVIDIA's delayed 10-Q and Adobe's weak 2027 guide deepen the doubt, though Broadcom (+245% AI revenue, +1.5% after hours) shows 'profitable AI' still gets bought. Earnings are unchanged: Q3 +30.2%, forward PE down to ~18.5x",
"空头排列+MACD死叉、RSI 36.8、布林下轨附近、量能萎缩0.83——下跌动能趋缓但右侧未现；罗素2000 KDJ超卖（J值-12）。":
 "Bear alignment + MACD death cross, RSI 36.8 near the lower Bollinger band, volume shrinking (0.83) — downside momentum easing but no right-side signal; Russell 2000 KDJ deeply oversold (J = -12).",
"判断：不追空——盈利锚与估值改善在累积赔率，但AI重定价未完+1月加息未落地，分批等右侧，右侧信号=20日线收复。":
 "Verdict: don't chase the downside — earnings and improving valuations build the odds, but AI repricing is unfinished and January's hike hasn't landed. Scale in on the right side; the signal is retaking the 20-DMA.",
"沪深300报4,007点（12-14），YTD":"CSI 300 at 4,007 (Dec 14), YTD ","-13.5%但近1月仅":"-13.5% but only ","-0.2%":"-0.2% ","（标普同期-6.5%）——12月全球普跌中的最强韧性；恒指22,299、近1月-5.7%。":" (S&P -6.5%) — the strongest resilience of the global selloff; HSI 22,299, -5.7% on the month.",
"判断：中国资产的独立行情是12月最重要的配置叙事，A股右侧信号渐明、仓位可守可加；港股逢低布局的窗口在变厚。":
 "Verdict: China's independent rally is December's key allocation narrative — A-share right-side signals firming, hold and add; the window for buying HK dips is thickening.",
"日经225报58,772点（12-14），YTD":"Nikkei 225 at 58,772 (Dec 14), YTD ","+16.8%仍全球最高，但距10月高点回撤":"+16.8% still world-best but ","18.8%":"-18.8% from October's peak, ","、近3月-8.2%——最强主线成了回撤最深的主线。":"-8.2% over three months — the strongest theme became the deepest correction.",
"三重压力叠加：①AI重定价——日经作为全球AI硬件链最集中的市场，Nscale叫停与英伟达风波直接冲击半导体权重；②":
 "Three pressures compound: ① AI repricing — the Nikkei is the world's most concentrated AI-hardware market, so the Nscale halt and NVIDIA affair strike its semiconductor weights directly; ② ",
"——东京核心CPI 2.9%（连续3个月超2%目标）、全国核心2.5%，12月加息预期已高，且2027年1月起ETF出售翻倍的缩表路径在压估值；③日元拐点——套息平仓风险外溢全球。基本面并未走坏：制造业PMI 54.1连续扩张、盈利年增约+9.5%，估值TTM约18.3/远期约15.0，较美股折让重新扩大——回调正在拉开赔率。":
 "— Tokyo core CPI 2.9% (3rd month above 2%), nationwide core 2.5%, December hike expectations high, and the BOJ's doubled ETF-sales run-off from January 2027 compresses valuations; ③ the yen inflection — carry-unwind spillovers worldwide. Fundamentals haven't broken: PMI 54.1 still expanding, earnings ~+9.5% y/y, TTM PE ~18.3 / forward ~15.0 — the pullback is opening odds.",
"空头排列但RSI 45已自超卖区修复、MACD红柱初现——下跌动能减弱、但趋势未转。":
 "Bear alignment but RSI 45 has recovered from oversold with an emerging bullish MACD histogram — downside momentum fading, trend not yet turned.",
"判断：中期逻辑完好、回调提供赔率，但12-18 BOJ是单一事件风险——加息落地前不加仓，落地后若不超预期鹰派，分批窗口重新打开。":
 "Verdict: the medium-term logic is intact and the pullback offers odds, but the Dec 18 BOJ is a single-event risk — no adding before the hike lands; if it isn't超-expectations hawkish, the scale-in window reopens.",
"欧股的12月剧本里藏着一个转折：11月调和CPI初值":"Europe's December script hides a turn: November flash HICP ",
"（自10月4.0%回落）、核心":" (down from October's 4.0%), core ","（明显降温）——欧元区的\"能源通胀\"消退得比美国更快，12-17 ECB会议的加息压力大幅缓解、甚至打开2027年转鸽想象；这与美国核心2.9%创5月新高形成鲜明对照。景气面：11月制造业PMI 53.0（德国55.1带动）仍在扩张，Q3盈利+21%（斯托克600口径）托底。估值回调后约16.3倍（5年均值14.6），":
 " (notably cooler) — euro-area 'energy inflation' is fading faster than America's, easing pressure on the Dec 17 ECB and even opening dovish hopes for 2027, in sharp contrast with US core CPI at a 5-month high. PMI 53.0 still expanding (Germany 55.1 leading), Q3 earnings +21% (Stoxx 600) provide support. PE ~16.3x after the pullback (5-yr average 14.6).",
"空头排列+双死叉、量能放大1.15——跟随美股下杀中，六大指数最弱之一。":
 "Bear alignment + double death cross on volume 1.15 — following the US lower, among the weakest of six.",
"判断：核心通胀快速回落是欧股独有的看多期权——若12-17 ECB确认转鸽，欧股可能是2027年第一个获得估值修复的市场；技术上等右侧，叙事上可以开始给客户铺垫。":
 "Verdict: fast-cooling core inflation is Europe's unique call option — if the Dec 17 ECB confirms a dovish turn, European equities could be 2027's first to see valuation repair; wait technically, but start telling clients the story.",
# 债市卡
"12-09加息落地、点阵图2027年再加两次——":"Hike delivered, two more dotted for 2027 — ",
"\"更高更久\"从市场猜测变成官方路径。":"'higher for longer' went from market guess to official path. ",
"12-10曲线：3M 4.36% / 2Y 4.78% / 10Y 4.93% / 30Y 5.30%。":"Dec 10 curve: 3M 4.36% / 2Y 4.78% / 10Y 4.93% / 30Y 5.30%.",
"4.00–4.25%（12-09加息25bp，12-0全票；点阵图2027年底4.6%=再加两次，1月加息概率约80%）":"4.00–4.25% (Dec 9 hike, 12-0 unanimous; dots imply two more to 4.6% end-2027, ~80% January odds)",
"11月CPI 3.7%（能源拉动回落）、核心2.9%创5月新高、住房+0.4%加速——黏性未解":"November CPI 3.7% (energy-driven decline), core 2.9% a 5-month high, shelter accelerating to +0.4% — stickiness unresolved",
"4.93%高位；20Y 5.35%仍为全曲线最高——供给与期限溢价集中处未消":"4.93% high; 20Y 5.35% still the curve's peak — supply and term-premium pricing unchanged",
"AI资本开支融资潮延续（公司债供给压力）+ QT缩表；2026企业债发行预计$1.8万亿":"The AI capex financing wave continues (IG supply pressure) plus QT; 2026 issuance projected at $1.8T",
"临界正斜率：2Y 4.78% / 10Y 4.93% / 30Y 5.30%（2s10s仅+15bp、2s3s倒挂-3bp）":"Critically positive slope: 2Y 4.78% / 10Y 4.93% / 30Y 5.30% (2s10s just +15bp, 2s3s -3bp)",
"半年\"熊平\"加剧：1Y半年+85bp（加息定价前移），3M10Y收窄至+57bp":"Bear-flattening steepened: 1Y +85bp over six months (hike pricing moved forward), 3M10Y narrowed to +57bp",
"①政策利率——12-09加息落地（12-0全票，Cook与Hammack的加息主张兑现），但点阵图2027年底中值从4.1%大幅上修至4.6%——市场此前定价\"明年最多再加一次\"，现在是\"还要加两次\"，":
 "① Policy rate — the Dec 9 hike landed (12-0, Cook and Hammack's dissent vindicated), but the 2027 median jumped from 4.1% to 4.6% — markets had priced 'at most one more hike'; now it's 'two more', ",
"这是12月利率资产最重要的边际变化":"the most important marginal change for rates this month",
"：决议当天市场温和（沃什安抚\"通胀没有恶化\"、10Y -9bp），但1月加息概率随即升至约80%，前端利率被锁死在高位；②通胀预期——11月CPI表面降温（能源-4.6%拉低整体至3.7%、环比-0.1%为6月来首次转负），但核心2.9%创5月新高、住房环比加速至+0.4%——通胀黏性给了鹰派点阵图底气，\"表面降温\"不构成政策转向条件；③期限溢价——20Y 5.35%仍为全曲线最高、20Y–30Y倒挂转正+5bp，供给压力的定价痕迹未消；AI资本开支融资潮继续成倍增加公司债供给（2026年预计$1.8万亿）；④供应——QT缩表延续，财政部再融资高峰未过。":
 ": the day's reaction was muted (Warsh soothed that inflation isn't worsening, 10Y -9bp), but January odds rose to ~80%, locking the front end high; ② Inflation — November CPI cooled on the surface (energy -4.6%, headline -0.1% m/m, first negative since June) but core 2.9% is a 5-month high with shelter at +0.4% — stickiness gives the hawks their dot plot, and 'surface cooling' doesn't justify a pivot; ③ Term premium — 20Y 5.35% remains the curve peak, 20Y–30Y back to +5bp, supply pricing intact; the AI capex financing wave keeps multiplying corporate supply (~$1.8T in 2026); ④ Supply — QT continues and Treasury refunding peaks aren't past.",
"值得注意的下行风险：若2027年上半年加息集中兑现后经济明显放缓（11月非农已-0.6万），点阵图下修会触发久期行情——但那是2027年中的故事。":
 "Downside worth noting: if the first-half 2027 hikes deliver a visible slowdown (November payrolls already -6k), a downward dot revision would trigger a duration rally — but that's a mid-2027 story.",
"3M–2Y锁定4.25%–4.8%的票息——这是被官方路径背书的确定性收益；10Y 4.93%的配置价值在鹰派点阵图下被打折，切换久期的信号=点阵图下修或就业数据趋势性走弱，出现前不做左侧。":
 "3M–2Y locks in 4.25%–4.8% carry — officially-endorsed certainty. 10Y 4.93% is discounted by the hawkish dots; the duration-switch signal is a downward dot revision or trend-weakening jobs data. Until then, no left-side bets.",
"结论：短久期为王，久期切换需要信号。":"Verdict: short duration rules; extending requires a signal.",
"12月的走阔进入了\"第二波\"：":"December's widening entered its 'second wave': ",
"HY 376bp创年内新高（12-10）":"HY 376bp, a YTD high (Dec 10)",
"，CCC 1,381bp、IG 97bp——AI基建融资担忧直接冲击的就是高收益发行人的资本开支融资链。":", CCC 1,381bp, IG 97bp — AI-infrastructure financing fears strike straight at high-yield issuers' capex funding chains.",
"97bp（12-10，ICE BofA口径；脱离全年73–90bp低位区后继续缓慢走阔）":"97bp (Dec 10, ICE BofA; slowly widening after leaving the year's 73–90bp lows)",
"376bp（年内新高）；CCC及以下 1,381bp（自9-18以来+约300bp）":"376bp (YTD high); CCC & below 1,381bp (+~300bp since Sep 18)",
"IG +约20bp / HY +约110bp / CCC +约300bp——加速且未回头":"IG +~20bp / HY +~110bp / CCC +~300bp since Sep 18 — accelerating, no looking back",
"\"更高更久\"获点阵图盖章——久期即风险，信用债内选短久期":"'Higher for longer' now dot-plot certified — duration is risk; stay short within credit",
"AI资本开支推动公司债发行潮（2026年企业债发行预计$1.8万亿，摩根大通）":"AI capex drives the issuance wave ($1.8T projected 2026 corporate supply, JPM)",
"①信用利差——Nscale叫停450亿美元数据中心是本轮走阔的标志性事件：市场开始对\"AI资本开支的钱从哪来\"定价，首当其冲的是高收益与私募信用发行人（融资成本上升+项目回报率存疑）；CCC自9-18走阔约300bp从不回头，HY创年内新高，IG也升至97bp——重定价已从\"最弱借款人\"完成向\"最优质借款人\"的蔓延；先锋集团警告企业债价格未来数月或受冲击（亚马逊/Meta/Alphabet/甲骨文的大额发债在路上）；②久期——点阵图\"2027再加两次\"意味着利率高位维持更久，长久期信用债承担利率+信用双重敞口，而公司债供给潮（$1.8万亿）让买方议价权持续上升——IG 97bp的保护从\"极薄\"修复到\"薄\"，仍不构成足够补偿。":
 "① Spreads — the Nscale halt is this leg's signature event: markets are now pricing 'where does AI capex money come from', hitting high-yield and private-credit issuers first (higher funding costs + doubtful project returns). CCC is +~300bp since Sep 18 without looking back, HY at a YTD high, IG up to 97bp — repricing has spread from the weakest to the highest-quality borrowers; Vanguard warns corporate bonds face pressure as Amazon/Meta/Alphabet/Oracle issuance hits. ② Duration — 'two more hikes' means rates stay higher longer; long credit carries rate + credit exposure while the $1.8T supply wave keeps handing buyers pricing power — IG protection has recovered from 'razor thin' to merely 'thin'.",
"HY 376bp的补偿不足以覆盖\"增长放缓+高利率+融资链断裂\"的三重风险，CCC端重定价仍在进行时；投资级97bp仍处历史低位区，但高质量+短久期使其继续是滞胀环境中的防御性收益来源——用信用质量换利差保护，而不是用久期换收益率；IG破100bp的可能性在上升，届时防御属性将真正接受考验。":
 "HY's 376bp doesn't compensate for the triple risk of slowing growth, high rates and financing-chain breaks; CCC repricing continues. IG at 97bp remains historically tight, but high quality + short duration keeps it the defensive income source in a stagflationary environment — trade credit quality for spread protection, not duration for yield. Odds of IG breaking 100bp are rising; that's when the defensive case gets truly tested.",
"结论：维持看好投资级、短久期优先——并把\"利差继续变宽\"作为基准情形。":"Verdict: stay with IG, short duration first — and treat 'spreads keep widening' as the base case.",
# 图表 caption
"六大指数行情总览（截至 12-11/14 收盘）":"Six-index dashboard (Dec 11/14 closes)",
"标普500/罗素2000/斯托克50为ETF代理价格（SPY 705.29 / IWM 263.25 / FEZ 62.25 美元）；沪深300、恒指、日经为指数点位。PE为TTM口径，来源见页脚。":
 "S&P/Russell/EuroStoxx are ETF proxies (SPY 705.29 / IWM 263.25 / FEZ 62.25 USD); CSI 300, HSI, Nikkei are index points. PE is TTM; sources in footer.",
"年初至今：日经225（+16.8%）领先但已自高点回撤18.8%；罗素2000（+7.7%）反超标普500（+4.2%）；沪深300（-13.5%）与恒指（-13.0%）垫底——中国资产的估值折让进一步加深。":
 "YTD: Nikkei (+16.8%) leads but is -18.8% off its high; Russell 2000 (+7.7%) beats the S&P 500 (+4.2%); CSI 300 (-13.5%) and HSI (-13.0%) at the bottom — China's valuation discount deepens further.",
"基于截至 2026-12-14 的日线数据自算（标准参数：RSI 14 / MACD 12,26,9 / KDJ 9,3,3 / BOLL 20,2 / MA 5,20,60）。美股与斯托克50以ETF日线计算。技术指标为统计描述，非买卖信号。":
 "Computed from daily data through 2026-12-14 (RSI 14 / MACD 12,26,9 / KDJ 9,3,3 / BOLL 20,2 / MA 5,20,60). US and EuroStoxx via ETF dailies. Technicals are descriptions, not signals.",
"形态判读：半年\"熊平\"加剧，加息定价前移到前端。":"Read: bear-flattening steepened over six months; hike pricing moved to the front end.",
"半年维度：曲线上移48–85bp，":"Over six months: the curve shifted up 48–85bp, ",
"1Y升幅最大（+85bp，12月加息落地+2027年再加两次的定价集中区）":"with 1Y up the most (+85bp, where the December hike plus two dotted 2027 hikes concentrate)",
"，2–3Y +70bp，30年仅+35bp；2s10s由+40bp收窄至":", 2–3Y +70bp, 30Y only +35bp; 2s10s narrowed from +40bp to ",
"+15bp":"+15bp","、2s3s出现-3bp微倒挂、3M10Y收窄至+57bp——曲线被加息预期压至临界正斜率；20Y仍为全曲线最高点（5.35%），20Y–30Y倒挂转正为+5bp——供给与期限溢价集中的定价痕迹未消。12月的剧情线：FOMC前夕10Y一度跌破4.98% → ":
 ", 2s3s at a -3bp micro-inversion, 3M10Y at +57bp — hike expectations have pressed the curve to a critically positive slope; 20Y remains the peak (5.35%) with 20Y–30Y back to +5bp — supply and term-premium pricing intact. December's story: 10Y briefly broke 4.98% pre-FOMC → ",
"12-09加息落地+点阵图上修，10Y 12-10收4.93%、2Y 4.78%":"the Dec 9 hike landed with dots revised up; 10Y closed Dec 10 at 4.93%, 2Y at 4.78%",
"——决议当天市场反应温和（标普收平、10Y -9bp），但\"2027年再加两次\"把前端锁死在高位。来源：FRED（DGS系列，2026-12-10 与 2026-06-11）。":
 "— the day's reaction was muted (S&P flat, 10Y -9bp), but 'two more in 2027' locks the front end high. Source: FRED (DGS series, Dec 10 and Jun 11, 2026).",
"形态判读：HY创年内新高，走阔的\"第二波\"仍在进行。":"Read: HY at a YTD high — the 'second wave' of widening continues.",
"CCC及以下较年初+约480bp（约900→1,381bp），自9-18以来+约300bp——":"CCC & below +~480bp YTD (≈900→1,381bp), +~300bp since Sep 18 — ",
"广义高收益升至":"broad high yield at ","376bp（12-10，年内新高）":"376bp (Dec 10, YTD high)",
"，自9-18走阔约110bp——AI基建融资担忧（Nscale叫停+英伟达风波）直接冲击的就是高收益发行人的资本开支融资链；投资级":", +~110bp since Sep 18 — AI-infrastructure financing fears (the Nscale halt + NVIDIA affair) strike high-yield issuers' capex funding chains; IG at ",
"97bp":"97bp",
"，脱离全年的73–90bp低位区后继续缓慢走阔——利差重定价已触及最优质借款人。市场按\"先最弱、后全体\"的顺序展开重定价，与下方卡片的判断一致。来源：ICE BofA指数OAS via FRED（":
 ", slowly widening after leaving the year's 73–90bp lows — repricing has reached the highest-quality borrowers. The market reprices 'weakest first, then everyone', consistent with the cards below. Source: ICE BofA OAS via FRED (",
"三面板共享时间轴、纵轴各自独立（比较形态与斜率而非绝对水平） · 悬停查看同期三档利差 · ICE BofA OAS（FRED口径），2025-12-05 → 2026-12-10，每点为该周最后观测日":
 "Three panels share a time axis; y-axes independent (compare shape and slope, not levels) · Hover for all three spreads · ICE BofA OAS (FRED), Dec 5, 2025 → Dec 10, 2026, weekly last observation",
"蓝线 = 2026-12-10（最新），灰线 = 2026-06-11（半年前）· 悬停对比各期限变化 · 横线为联邦基金利率中值":
 "Blue = 2026-12-10 (latest), grey = 2026-06-11 (six months prior) · Hover to compare tenors · Line marks the fed funds midpoint",
"联邦基金利率中值 4.125%（半年前 3.875%）":"Fed funds midpoint 4.125% (3.875% six months prior)",
"2026-12-10（最新）":"2026-12-10 (latest)","2026-06-11（半年前）":"2026-06-11 (prior)",
# 黄金卡
"约$3,800（12-10，CPI后反弹）；52周新低约$3,715（12月上旬），较1月历史高点约-32%":"~$3,800 (Dec 10, post-CPI bounce); 52-week low ~$3,715 (early December), about -32% from January's record",
"加息落地+点阵图2027再加两次——实际利率与美元锁定高位，逆风比10月更强":"Hike delivered + two more dotted — real rates and the dollar locked high; a stronger headwind than October",
"与10-30的流动性挤出不同：本轮是\"政策路径驱动\"的估值下移，修复需要利率拐点而非流动性回补":
 "Unlike the Oct 30 liquidity squeeze, this is a policy-path-driven de-rating — repair needs a rates inflection, not liquidity backfill",
"趋势未变（11月中国央行黄金储备续增）——长期支撑仍在，但不足以对抗短期利率逆风":
 "The trend is intact (PBoC gold reserves rose again in November) — long-term support remains, but can't beat the near-term rate headwind",
"世界黄金协会：2026年金价表现料创2013年以来最差、2027年或再跌10%——官方机构罕见明确看跌":
 "World Gold Council: 2026 likely gold's worst year since 2013, possibly another -10% in 2027 — a rare explicit bearish call",
"情绪极值":"Sentiment extreme","黄金饰品价格2022年3月以来首次同比转降（中国11月CPI分项-8.5%）——消费端已经在为金价下行定价":
 "Gold jewelry prices turned negative y/y for the first time since March 2022 (China November CPI component -8.5%) — consumers are already pricing the decline",
"①价格趋势——10月底的$3,886\"双底\"在12月被跌破，性质已经变了：10-30是流动性挤出（卖金筹现，历史上修复快），12月是政策路径驱动（点阵图上修+美元走强），这类下移需要利率拐点才能反转；②机构态度的边际变化——世界黄金协会罕见明确看跌（2027年或再跌10%），与此前央行购金的长期叙事形成对冲，说明官方机构也在向利率现实低头；消费端（金饰价格同比转降）已经完成\"金价下行\"的定价；③实际利率——点阵图\"2027再加两次\"意味着实际利率高位维持更久，这是黄金最核心的逆风，比股市风险偏好更主导。":
 "① Trend — October's $3,886 'double bottom' broke in December, and the nature changed: Oct 30 was a liquidity squeeze (sell-gold-for-cash, historically fast to repair); December is policy-path driven (dots up + dollar), which needs a rates inflection to reverse. ② Institutions — the WGC's rare explicit bearishness (another -10% in 2027) now offsets the central-bank-buying narrative; consumers (jewelry prices negative y/y) have already priced the decline. ③ Real rates — 'two more hikes' means real rates stay higher for longer, gold's core headwind, dominating risk appetite.",
"积极面：中国央行购金未停、全球去美元化的记账事实未变——黄金的长期保险属性与短期利率逆风第一次如此明确地对立。":
 "The positive: PBoC buying hasn't stopped and de-dollarization remains a bookkeeping fact — gold's long-term insurance role and its short-term rate headwind have never opposed each other this clearly.",
"结论：下沿已破，分批的纪律要更严——等企稳信号，不接飞刀。":"Verdict: the floor is broken — tighten the scaling discipline. Wait for stabilization; don't catch the knife.",
"操作上从\"回调分批\"降级为\"等企稳分批\"：左侧第一档可从$3,700-3,750的极值区域开始极小仓位试探，真正的分批信号=点阵图下修或实际利率见顶回落；把黄金当作":
 "Operationally, downgrade from 'scale in on dips' to 'scale in on stabilization': a first token tranche may probe the $3,700-3,750 extreme zone, but the real signal is a downward dot revision or real rates topping. Treat gold as ",
"，用时间换空间，而非通胀对冲。":"— trade time for space, not an inflation hedge.",
# BTC卡
"$47,606（12-11，FRED口径，52周新低）；YTD -46%、一年约-55%":"$47,606 (Dec 11, FRED, 52-week low); YTD -46%, about -55% over one year",
"峰值114,087（2025-10）→ 58,586（6-30）→ 84,479（10月初反弹）→":"Peak 114,087 (Oct 2025) → 58,586 (Jun 30) → 84,479 (October bounce) → ",
"47,606（12-11，跌破6月低点、创52周新低）":"47,606 (Dec 11 — below June's low, a 52-week low)",
"融资环境（新增主变量）":"Financing conditions (new key driver)","点阵图2027再加两次=融资成本高位更久；矿企现金流、杠杆持仓、项目融资三线承压":"Two more dotted hikes = funding costs stay higher longer; miners' cash flow, leveraged positions and project financing all pressured",
"净流出延续（IBIT单月AUM约-8%、上周全类净流出约$18亿）——边际买家退场判断连续第三个月成立":"Outflows continue (IBIT AUM about -8% in a month, ~$1.8B all-category outflows last week) — the 'marginal buyer has left' thesis holds for a third month",
"历史对照":"Historical analog","减半后熊市第二年的深度下行（对应2015/2022下半年）——周期形态与2018年Q4的相似度在上升":
 "Post-halving year-two deep decline (2015/H2-2022 analog) — the cycle's resemblance to Q4 2018 keeps rising",
"①价格趋势——10月反弹在84,479夭折后进入第二轮主跌，12月跌破6月低点、创52周新低——\"减半后熊市第二年\"的深度下行形态与2018年Q4的相似度在上升；②融资环境——":
 "① Trend — October's bounce died at 84,479 and the second leg down broke June's low for a 52-week low — the year-two post-halving decline increasingly resembles Q4 2018. ② Financing — ",
"12月的新主变量":"December's new key variable","：点阵图上修意味着融资成本高位更久，而加密是所有大类资产中对融资成本最敏感的（矿企现金流、杠杆持仓、项目融资三线承压），Nscale事件说明连AI基建都在被重新审视融资，加密项目的融资环境只会更差；③ETF资金流——净流出延续（IBIT单月AUM -8%、上周全类净流出约$18亿），边际买家退场的判断连续第三个月成立；④减半周期——下轮减半2028-04，时间上仍远，周期底部区间的形成更可能跟随\"融资环境拐点\"而非\"减半日历\"。":
 ": the upward revision means funding costs stay higher for longer, and crypto is the most funding-cost-sensitive asset class of all (miner cash flow, leveraged positions, project financing). The Nscale affair shows even AI infrastructure is getting its financing re-examined — crypto projects will fare worse. ③ ETF flows — outflows continue (IBIT -8% AUM in a month, ~$1.8B out last week), the marginal-buyer thesis holding for a third month. ④ Halving cycle — April 2028 is far; the cycle bottom will follow the financing-environment inflection, not the halving calendar.",
"黄金与比特币的分道扬镳在12月彻底完成：黄金跌破前低后48小时反弹（还有央行买盘），比特币跌破前低后继续阴跌——主权对冲资产与融资依赖型风险资产的分类，比\"另类资产\"这个筐更有解释力。":
 "The gold-Bitcoin divergence completed in December: gold bounced within 48 hours of breaking its low (central banks still buying); Bitcoin broke its low and kept bleeding — 'sovereign hedge' versus 'financing-dependent risk asset' explains more than the 'alternatives' label ever did.",
"结论：等右侧，门槛较上期再抬高。":"Verdict: wait for the right side; the bar is higher again this month.",
"6月低点$58,586已被跌破，技术支撑失效，下一个观察锚是2024年减半前平台区（$40–45k）；反弹确认信号维持":"June's $58,586 low has broken — technical support has failed; the next anchor is the pre-halving 2024 platform ($40–45k). The confirmation signal remains ",
"ETF净流入连续转正":"consecutive positive ETF inflows",
"（价格门槛不再设定——在融资环境拐点出现前，任何价格反弹都不可信）。高风险偏好者小仓位左侧分批的前提是接受\"再跌15–20%\"的情景。":
 " (no price threshold — before the financing inflection, no price bounce is credible). Small left-side positions require accepting another 15–20% downside.",
# 06 intro
"大行与头部机构最新公开观点的精华摘录——股市、债市、商品各三家，另加亚洲股债六家，每条一至三句。观点归属各机构（日期与口径已标注），分歧本身就是信息：12月的新分歧集中在\"鹰派点阵图买不买账\"——大摩把2027年加息预期上调至三次、施罗德甚至认为利率需升至5%以上，而国盛等中资机构预期2027年下半年转向降息；黄金端世界黄金协会罕见看跌（2027年或再跌10%）；美股目标仍集中于8,000上方、但AI融资担忧让\"最后一程\"的分歧在加大；亚洲的共识度依旧——日股与亚洲信用仍偏多，真正的空方在日债。":
 "Key public calls from major houses — three each on equities, rates and commodities, plus six on Asia. The December split: whether to fight the hawkish dots — Morgan Stanley now sees three hikes in 2027, Schroders thinks rates must go above 5%, while Chinese brokers expect cuts in H2 2027. Gold: the WGC is explicitly bearish. US equity targets still cluster above 8,000 but AI-financing doubts widen the path disagreement; Asia remains consensus-bullish except JGBs.",
# 技术面表格中的量能/状态词
"-8.6 超卖":"-8.6 oversold","-12.3 超卖":"-12.3 oversold","0.77 缩量":"0.77 volume down",
"红柱 0.09%（金叉）":"0.09% histogram (golden cross)","红柱 0.17%":"0.17% histogram",
"绿柱 0.06%（死叉）":"0.06% histogram (death cross)","绿柱 0.16%（死叉）":"0.16% histogram (death cross)","绿柱 0.20%（死叉）":"0.20% histogram (death cross)",
"36.8 中性":"36.8 neutral","37.9 中性":"37.9 neutral","38.4 中性":"38.4 neutral","40.1 中性":"40.1 neutral","46.7 中性":"46.7 neutral",
"者（MACD红柱、RSI 46.7）；恒指MACD+KDJ双金叉但20日线得而复失、RSI 40低位回升——修复信号明确度仅次于A股。":
 "(MACD histogram positive, RSI 46.7); HSI double golden cross but the 20-DMA was lost again, RSI 40 recovering — repair signals second only to A-shares.",
# 图表数据说明
"富途GLD ETF周线（现货代理口径，GLD ≈ 现货 ÷ 10.9，校准随ETF净值漂移）· 2025-10-17 → 2026-12-11 · 悬停查看各周价格":
 "Futu GLD ETF weekly (spot proxy, GLD ≈ spot ÷ 10.9, calibration drifts with NAV) · Oct 17, 2025 → Dec 11, 2026 · Hover for weekly prices",
"FRED CBBTCUSD（Coinbase日收盘，周五采样）· 2025-10-17 → 2026-12-11 · 悬停查看各周价格":
 "FRED CBBTCUSD (Coinbase daily close, Friday-sampled) · Oct 17, 2025 → Dec 11, 2026 · Hover for weekly prices",
"形态判读：冲顶—回落—下沿两度试探—破位下行。":"Read: blow-off top — decline — two floor tests — breakdown.",
"去年10–11月于368附近筑底 → 关税+美债务担忧+油价冲顶的避险共振推升至2月峰值（周收盘483.75，对应现货1月盘中历史高点$5,598）→ 实际利率上行主导回落，6月底两度回测370下方被接住 → 10-30清算式抛售（GLD单周355.78，对应现货约$3,886）→ 选举夜反弹至400上方 →":
 "Bottomed near 368 last Oct–Nov → tariff + US-debt + oil-driven haven bid pushed it to February's peak (weekly close 483.75, spot record $5,598 intraday in January) → real rates drove the decline, with two successful tests below 370 in late June → the Oct 30 liquidation (GLD 355.78, spot ~$3,886) → election-night bounce above 400 → ",
"12月破位：加息落地+鹰派点阵图+美元走强三重压力下，GLD 12月上旬跌至340.79（对应现货约$3,750–3,800，创52周新低）":
 "December breakdown: hike + hawkish dots + stronger dollar — GLD fell to 340.79 in early December (spot ~$3,750–3,800, a 52-week low)",
"，12-10 CPI公布后现货一度反弹站上$3,800。现货口径：52周区间约3,715–5,595，现价约$3,800（12-10），较1月历史高点回撤约32%。来源：富途GLD ETF周线；现货为FRED/市场口径。":
 "; spot bounced back above $3,800 after the Dec 10 CPI. Spot: 52-week range ≈3,715–5,595, now ~$3,800 (Dec 10), about -32% from January's record. Source: Futu GLD weekly; spot per FRED/market.",
"形态判读：反弹夭折后的深度下行，52周新低。":"Read: failed bounce, then a deep slide to a 52-week low.",
"2025年10月底见顶（周五收盘111,666）→ 2月至6月主跌段（-44%）→ 6月底59,996见底 → 10月初反弹至84,479 →":
 "Topped late October 2025 (Friday close 111,666) → Feb–June main decline (-44%) → bottomed at 59,996 in late June → bounced to 84,479 in early October → ",
"11月起第二轮深跌：高利率+融资环境收紧+减半后周期下行的三重叠加，12-11跌至47,606、创52周新低":
 "a second deep leg from November: high rates + tighter financing + post-halving downcycle — 47,606 on Dec 11, a 52-week low",
"，YTD -46%、距2025年10月顶点回撤约57%。作为对照，黄金同期一年约-2%——同样的流动性逆风，落在主权对冲资产与风险资产身上是两个量级。来源：FRED CBBTCUSD。":
 "; YTD -46%, about -57% from the October 2025 top. Gold fell only ~2% over the same year — the same liquidity headwind lands an order of magnitude apart on sovereign hedges versus risk assets. Source: FRED CBBTCUSD.",
# 剩余零散
"ETF资金流":"ETF flows","$47.6k创52周新低（12-11）、YTD -46%、单周-10.6%":"$47.6k, a 52-week low (Dec 11), YTD -46%, -10.6% in a week",
"10月初84,479的反弹在加息与AI融资担忧面前彻底夭折：":"October's bounce to 84,479 died completely against the hike and AI-financing fears: ",
"——高利率时代融资依赖型资产的定价正在回归。":"— the repricing of financing-dependent assets in a high-rate era is underway.",
"12月的破位是基本面驱动而非流动性挤出：加息落地+点阵图上修+美元走强，":"December's breakdown is fundamental, not a liquidity squeeze: hike delivered, dots revised up, dollar stronger — ",
"金价跌破$3,886前低、创52周新低约$3,750":"gold broke the $3,886 prior low to a 52-week low near $3,750",
"；CPI后反弹站回$3,800只是超卖修复。":"; the post-CPI bounce to $3,800 is only an oversold repair.",
"· 行情/K线/52周区间：富途OpenAPI（2026-12-11美股/12-14中港股收盘）；美股与斯托克50以 SPY/IWM/FEZ（美元ETF）代理，斯托克50指数点位为 Morningstar/Euronext 口径。":
 "· Prices/K-lines/52-week ranges: Futu OpenAPI (Dec 11 US / Dec 14 China-HK closes); US and EuroStoxx via SPY/IWM/FEZ USD-ETF proxies; EuroStoxx level per Morningstar/Euronext.",
"仍全球最高，但距10月高点回撤":"still world-best, but ","但近1月仅":"but only ","、近1月-6.5%":"，-6.5% on the month",
"BOJ 12-18加息":"the BOJ Dec 18 hike","11/20 高点 376bp":"11/20 high 376bp",
"Global Macro &amp; Asset Allocation Review · 2026年11月":"Global Macro & Asset Allocation Review · December 2026",
"——8月以来油价走高与长端利率上行构成双重挤压；10Y逼近4.80%→5.0%是\"底线\"，叠加油价&gt;$80将冲击周期股与小盘扩散逻辑。（参考：Yardeni 8,400、RBC 8,150、Evercore提示5–10%回撤情景。）":
 "— Rising oil and long yields since August form a double squeeze; 10Y approaching 4.80%→5.0% is the 'line in the sand', and oil >$80 would hit cyclicals and the small-cap broadening thesis. (Refs: Yardeni 8,400, RBC 8,150, Evercore flags a 5–10% drawdown scenario.)",
}

m = re.search(r'window\.GMR_I18N = (\{.*?\})\s*;?\s*</script>', s, re.S)
d = json.loads(m.group(1))
for zh, en in T.items():
    d[zh] = en
new_js = "window.GMR_I18N = " + json.dumps(d, ensure_ascii=False, separators=(",",":")) + ";\n</script>"
s = s[:m.start()] + new_js + s[m.end():]
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"batch4: {len(T)} 条，字典总量 {len(d)}")

# 复查：missing_i18n 中还剩多少未覆盖
missing = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "missing_i18n.json"), encoding="utf-8"))
still = [k for k in missing if k not in d and k.strip()]
print("missing_i18n 中仍未翻译:", len(still))
for k in still[:25]: print(" ·", k[:90])
