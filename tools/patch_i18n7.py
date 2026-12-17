# -*- coding: utf-8 -*-
"""I18N 第七批：机构观点16卡（引号归一化匹配 missing_i18n4.json）"""
import sys, io, os, json, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
BASE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(os.path.dirname(BASE), "index.html")
s = open(P, encoding="utf-8").read()

T = {
"看多 · 回报收敛":"Bullish · converging returns",
"12月更新":"Dec update",
"（2026 EPS $340、+24%），2027年目标":" (2026 EPS $340, +24%); 2027 target ",
"——EPS看$400（+18%，AI资本开支减速使盈利增长降温），但":" — EPS $400 (+18%, growth cooling as AI capex decelerates), but ",
"\"回调后估值变便宜，即使盈利增长放缓，回报仍为正\"":"'cheaper valuations after the selloff should keep returns positive even as profit growth cools'",
"：AI融资担忧被定性为估值问题而非盈利问题。":": AI-financing fears are framed as a valuation problem, not an earnings one.",
"11月底/12月":"late Nov / December",
"Wilson维持年底":"Wilson keeps the year-end ",
"、2027年底8,700：现价隐含约15%上行——\"表象之下的弱势说明我们更接近调整的尾声而非开端\"，短期任何额外走弱都是":", and 8,700 for end-2027, ~15% implied upside — 'the weakness under the hood suggests we're closer to the end of the correction than the beginning'; any further short-term weakness is ",
"增加敞口的机会":"an opportunity to add exposure",
"；但12月的AI融资风波正在测试这一判断的成色。":"; but December's AI-financing turmoil is testing that call.",
"两个月内两次下调":"Two cuts in two months",
"11-27 / 12月":"Nov 27 / December",
"2026年底目标两个月内两连降：":"Year-end 2026 target cut twice in two months: ",
"8,400 → 7,900（9月）→ 7,500":"8,400 → 7,900 (Sep) → 7,500",
"（11月AI抛售后），2027年看8,500–9,000；不预期衰退、但不排除更深调整——\"这是对AI行情的重新定价，不是牛市的终结\"。":" (after November's AI selloff); 2027 at 8,500–9,000. No recession expected but a deeper drawdown isn't ruled out — 'a repricing of the AI trade, not the end of the bull market'.",
"摩根士丹利（利率）":"Morgan Stanley (rates)",
"最鹰：2027三次加息":"Most hawkish: three 2027 hikes",
"FOMC后把2027年加息预期从一次上调至":"After the FOMC, raised its 2027 hike forecast from one to ",
"三次（1月/3月/4月，峰值4.75–5.00%）":"three (Jan/Mar/Apr, peaking at 4.75–5.00%)",
"，超过BofA/巴克莱/UBS（两次）与汇丰（一次）；\"对前两次加息的信心相当高，第三次取决于供给侧冲击消退的速度\"——PCE到2027年4月前难回3%下方。":", above BofA/Barclays/UBS (two) and HSBC (one); 'reasonably high confidence in the first two hikes, the third depends on how fast supply-side shocks fade' — core PCE isn't seen back below 3% before April 2027.",
"国盛证券（中资）":"Guosen Securities (China)",
"看转鸽：2027下半年降息":"Dovish turn: cuts in H2 2027",
"12月":"December",
"与华尔街的加息合唱相反，国盛等中资机构预期":"Against Wall Street's hiking chorus, Guosen and other China-based brokers expect ",
"2027年下半年美联储转向降息":"the Fed to pivot to cuts in H2 2027",
"——加息集中兑现后增长与就业走弱（11月非农已-0.6万）将成为主导变量。":" — once the hikes land in bunches, weakening growth and jobs (November payrolls already -6k) become the dominant variable.",
"从大摩的三次加息到中资行的下半年降息，2027年利率路径的街际分歧是多年来最宽的一次。":"From MS's three hikes to Chinese brokers' H2 cuts — the street's 2027 rate-path disagreement is the widest in years.",
"先锋集团 Vanguard":"Vanguard",
"信用警告":"Credit warning",
"警告企业债价格未来数月或受冲击——":"Warns corporate bond prices may come under pressure in the months ahead — ",
"亚马逊/Meta/Alphabet/甲骨文的大额发债在路上":"large issuance from Amazon/Meta/Alphabet/Oracle is on the way",
"，AI资本开支令2026年企业债发行预计达":"AI capex puts projected 2026 corporate issuance at ",
"$1.8万亿（摩根大通）":"$1.8T (JPMorgan)",
"；供给潮让买方议价权上升，IG 97bp的利差保护\"从极薄修复到薄\"。":"the supply wave hands buyers pricing power, and IG's 97bp spread protection has gone 'from razor thin to thin'.",
"世界黄金协会":"World Gold Council",
"2027区间为基准 · 两尾不对称":"2027 range as base · asymmetric tails",
"12-10发布":"Dec 10 release",
"《Gold Outlook 2027》：2026年-16%创":"Gold Outlook 2027: 2026's -16% is ",
"2013年以来最差":"the worst since 2013",
"、较1月$5,500纪录回撤约35%；2027年基准=现价已反映共识、":", about -35% from January's $5,500 record; the 2027 base case = current prices already reflect consensus, ",
"区间震荡":"rangebound trade",
"；情景：":"scenarios: ",
"再加息+美元强→再跌10%":"more hikes + strong dollar → another -10%",
"（无结构性冲击跌超15%不太可能）、增长放缓+降息→":" (a drop beyond 15% is unlikely without a structural shock), slowing growth + cuts → ",
"反弹10–20%":"a 10–20% rebound",
"——上行尾部反而更厚；1970年代以来仅三次这种规模的回调，且黄金自1990年代中以来从未连跌两年。":" — the upside tail is actually fatter; only three corrections of this size since the 1970s, and gold hasn't had two straight losing years since the mid-1990s.",
"TD证券":"TD Securities",
"支撑$3,200–3,300 · 长多未死":"Support $3,200–3,300 · long-term bull intact",
"下一主要长期支撑位":"The next major long-term support ",
"（强调非基准情形）；但2027年Q4均价仍预测":" (explicitly not the base case); but its Q4 2027 average forecast remains ",
"——回调未改长期判断；亚洲黄金ETF前11个月净流入约":" — the correction hasn't changed the long-term call; Asian gold ETFs took in about ",
"$190亿":"$19bn",
"、全球约$400亿，需求端并未退场。":" over 11 months, ~$40bn globally — demand hasn't left.",
"高盛（原油）":"Goldman Sachs (oil)",
"12月布油上调至$105":"Dec Brent raised to $105",
"布伦特12月预测从$90上调至":"December Brent forecast raised from $90 to ",
"（WTI $94），2027年基准情形中计入":" (WTI $94), with the 2027 base case including a ",
"1mb/d全球供应中断准备金":"1mb/d global supply-disruption allowance",
"（俄乌+中东双重冲突）；ANZ同看$105、UBS $110——":" (Russia-Ukraine + Middle East); ANZ also sees $105, UBS $110 — ",
"油价高企正是美欧核心通胀黏性与\"更高更久\"的源头":"elevated oil is the source of US/EU core stickiness and 'higher for longer'",
"摩根士丹利（中国）":"Morgan Stanley (China)",
"接棒看多：沪深300上调至5,400":"Taking over the bull call: CSI 300 raised to 5,400",
"Laura Wang团队把沪深300目标从4,840（2026年12月）上调至":"Laura Wang's team raised its CSI 300 target from 4,840 (Dec 2026) to ",
"5,400（2027年Q2）":"5,400 (Q2 2027)",
"、隐含约9%上行——A股Q1盈利miss差距从23.2%收窄至12.5%，中企在全球供应链的主导地位+电商监管带来更理性的竞争格局是支撑。":", ~9% implied upside — the A-share Q1 earnings miss gap narrowed from 23.2% to 12.5%, with Chinese firms' supply-chain dominance and more rational e-commerce competition as support.",
"高盛（中国）":"Goldman Sachs (China)",
"超配 · PPI转正=新盈利周期":"Overweight · PPI positive = new earnings cycle",
"维持中国超配，沪深300 12个月目标上调至":"Stays overweight China with the CSI 300 12-month target raised to ",
"PPI转正标志中国工业部门进入新的盈利扩张周期":"PPI turning positive marks China's industrial sector entering a new earnings-expansion cycle",
"；三条配置线：AI硬件与算力基建、十五五规划受益（先进制造/新能源/生科）、HALO资产与能源安全（电力/油气/电网）。":"; three allocation lines: AI hardware & compute infrastructure, 15th Five-Year Plan beneficiaries (advanced manufacturing / new energy / biotech), and HALO assets & energy security (power / oil & gas / grid).",
"野村（日本）":"Nomura (Japan)",
"下调日经：利率压PER":"Nikkei cut: rates compress the PER",
"日经2026年底目标下调至":"Nikkei end-2026 target cut to ",
"（自70,000）——下调的不是盈利（盈利预测微升）而是":" (from 70,000) — the cut isn't about earnings (those were nudged up) but ",
"利率上行+AI股高估对PER的压制":"rising rates + rich AI valuations compressing the PER",
"；下一个历史高点（超越6月的72,366）要到":"the next record high (beyond June's 72,366) isn't seen until ",
"2028年底至2029年初":"late 2028 to early 2029",
"；USD/JPY看2027年末":"USD/JPY seen at ",
"野村（BOJ路径）":"Nomura (BOJ path)",
"12月+明年3月各加息25bp":"25bp hikes in December and March",
"维持BOJ 12月加息25bp、":"Keeps its call for a BOJ 25bp hike in December and ",
"2027年3月再加息至1.75%":"another to 1.75% in March 2027",
"的路径；USD/JPY看":"with USD/JPY seen at ",
"（2027年末）——日元趋势升值引发的套息平仓是日债与全球风险资产的共同风险线。":" (end-2027) — carry unwinds from a trending yen are the shared risk line for JGBs and global risk assets.",
"亚洲信用仍偏多（口径较旧）":"Still bullish Asia credit (older vintage)",
"亚洲高收益收益率约":"Asian high yield yields about ",
"（口径：2026年中展望、未更新）——":" (2026 mid-year outlook, not updated) — ",
"但美国HY 376bp的走阔与AI融资担忧正在测试这一判断，12月是检验期":"but US HY at 376bp and AI-financing fears are testing the call; December is the test",
"10Y JGB 9月破":"The 10Y JGB broke ",
"（1996年来首次）后回落至约2.8–3.0%：高市政府143万亿日元创纪录预算请求+BOJ加息路径（12月+3月）叠加，债市\"亮起警示灯\"、警惕英国\"特拉斯时刻\"重演——":" (first since 1996) in September before easing to ~2.8–3.0%: the record ¥143tn budget request plus the BOJ path (Dec + Mar) keeps the market's 'warning lights' on — watch for a UK Truss-moment replay — ",
"日债仍是亚洲真正的空方":"JGBs remain Asia's true bear case",
"提示：机构目标与预测基于其发布时点的信息与假设（美股目标多为9–12月间发布，债券与商品观点时间各异，均已标注），且可能随数据快速调整；本栏目仅为公开观点汇编，不构成任何机构对本页面立场的背书，也不构成投资建议。":"Note: targets and forecasts reflect each institution's information and assumptions at publication (US equity targets mostly Sep–Dec; bond and commodity views vary and are all dated), and may change quickly with the data. This section is a compilation of public views — not an endorsement by any institution of this page, and not investment advice.",
}

def norm(t):
    return re.sub(r'[\s""''"\'‘’“”]', '', t)

segs = json.load(open(os.path.join(BASE, "missing_i18n4.json"), encoding="utf-8"))
tnorm = {}
for zh, en in T.items():
    k = norm(zh)
    if k in tnorm and tnorm[k] != en: print("[WARN] dup-norm:", zh[:40])
    tnorm[k] = en

m = re.search(r'window\.GMR_I18N = (\{.*?\})\s*;?\s*</script>', s, re.S)
d = json.loads(m.group(1))
added, unmatched = 0, []
for seg in segs:
    if seg == "中": continue
    k = norm(seg)
    if k in tnorm: d[seg] = tnorm[k]; added += 1
    else: unmatched.append(seg)
new_js = "window.GMR_I18N = " + json.dumps(d, ensure_ascii=False, separators=(",",":")) + ";\n</script>"
s = s[:m.start()] + new_js + s[m.end():]
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"matched {added}/{len(segs)-1}，未匹配 {len(unmatched)}：")
for u in unmatched: print(" ·", u[:130])
