# -*- coding: utf-8 -*-
"""I18N：新中文串补英文对照 + 旧键更新"""
import sys, io, os, json, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html")
s = open(P, encoding="utf-8").read()

PAIRS = {
# 标题与日期
"全球宏观与资产配置分析 · 2026年12月": "Global Macro & Asset Allocation Review · December 2026",
"数据截至 2026-12-14（行情为 12-11 美股 / 12-14 中港股收盘，来源见页脚）· 所有图表均可悬停查看数值，可切换表格视图":
  "Data as of 2026-12-14 (prices are Dec 11 US / Dec 14 China-HK closes; sources in the footer) · Hover any chart for values; table views available",
# 01 核心判断
"2026年12月，\"鹰派点阵图 + AI融资担忧\"构成双杀：12-09 FOMC加息25bp至4.00–4.25%（年内第二次）本身无悬念，真正的冲击来自点阵图——2027年底中值4.6%，还要再加两次，\"更高更久\"从市场猜测变成官方路径，1月加息概率升至约80%；次日Nscale叫停450亿美元AI数据中心引爆\"资本密集型AI基建如何融资\"的系统性担忧，标普单周-4.8%、纳指-5.9%，全球技术面普遍转入空头排列。而11月CPI\"表面降温\"（能源-4.6%拉低整体至3.7%）掩盖了核心2.9%创5月新高的事实。黑暗中的主线切换：中国资产独立走强——沪深300近1月仅-0.2%、六大指数中唯一站上20日线，恒指MACD+KDJ双金叉，PMI回升+通胀0.6%的政策空间+全球资金轮动三力共振。排序上：中国资产（A股+港股：独立行情+政策期权+深度价值）＞美股中小盘（盈利兑现+利率敏感，但1月加息定价是逆风）＞美股大盘（盈利+30%锚在、回调9.5%后估值改善，AI重定价未完）＞欧股（核心通胀快速回落至2.4%、ECB转鸽想象，技术面最弱）＞日股（盈利完好但BOJ 12-18加息+空头排列，回调最深的主线市场）。":
  "December 2026: a hawkish dot plot plus AI-financing fears delivered a double blow. The Dec 9 hike to 4.00–4.25% was expected — the shock was the dot plot: a 2027 median of 4.6%, two more hikes, turning 'higher for longer' from market guess to official path, with ~80% odds of a January hike. The next day, Nscale halted its $45B AI data center, igniting systemic doubts about how capital-intensive AI infrastructure gets financed; the S&P fell 4.8% in a week and global technicals slid into bear alignment. November CPI 'cooled' on energy (3.7%) but core hit 2.9%, a 5-month high. The ray of light: Chinese assets decoupled to the upside — CSI 300 only -0.2% over the month, the only index above its 20-DMA, with a MACD+KDJ golden cross on the HSI. Ranking: China (A+H: independent rally + policy option + deep value) > US small caps (earnings delivery, rate-sensitive) > US large caps (+30% earnings anchor, AI repricing unfinished) > Europe (core CPI down to 2.4%, ECB dovish option) > Japan (earnings intact but BOJ Dec 18 hike + bear alignment).",
"注：排序依据是配置优先级（盈利动能 × 催化剂 × 确定性 × 拥挤度风险）。中国资产升至第一的核心理由不是技术信号（虽然沪深300是唯一站上20日线者），而是\"全球跌市中的相对韧性+通胀0.6%的全球唯一大宽松空间+估值折让\"三重独立驱动；美股中小盘盈利在兑现（小盘EPS增速高于大盘）、但对1月加息最敏感，故列第二；美股大盘盈利最厚但AI融资担忧的重定价未完；日股的盈利与治理逻辑完好，回调18.8%正在拉开赔率，但BOJ 12-18会议是单一事件风险，等落地。":
  "Note: the ranking reflects allocation priority (earnings momentum × catalysts × conviction × crowding risk). China's rise to first rests not on technicals (though CSI 300 is the only index above its 20-DMA) but on three independent drivers: relative resilience in a global selloff, the world's only large easing option (CPI 0.6%), and a deep valuation discount. US small caps rank second — earnings are being delivered but they are most sensitive to a January hike. US large caps have the thickest earnings but unfinished AI repricing. Japan's logic is intact and an 18.8% drawdown opens odds, but the BOJ Dec 18 meeting is a single-event risk — wait for it.",
# 徽章
"标普500：鹰派点阵图+AI融资担忧的双杀": "S&P 500: hawkish dots + AI financing fears",
"中股：全球跌市中的独立行情 · 右侧信号渐明": "China: independent rally in a global selloff",
"日经225：最强主线的深度回调 · 等BOJ落地": "Nikkei 225: deepest correction among leaders — wait for BOJ",
"斯托克50：跟随全球回调 · 但通胀给了转鸽期权": "EuroStoxx 50: global selloff, but CPI offers a dovish option",
"结论：短久期为王——票息已获官方路径背书，久期切换等点阵图下修": "Verdict: short duration rules — carry is now officially endorsed; extend only when dots are revised down",
"结论：看好投资级别（短久期优先）——HY创年内新高，走阔未止": "Verdict: prefer IG (short duration) — HY at YTD high, widening unfinished",
"结论：下沿已破——分批更谨慎，等企稳信号": "Verdict: floor broken — scale in with more caution, wait for stabilization",
"结论：52周新低——融资环境收紧的直接受害者，等右侧": "Verdict: 52-week low — a direct casualty of tighter financing; wait for the right side",
# 章节desc
"2026年债券市场的关键词仍是\"更高更久\"——而且官方盖章了：12-09 FOMC加息25bp至4.00–4.25%（年内第二次），点阵图2027年底中值4.6%（再加两次）把\"更紧\"从预期变成路径；11月CPI表面降温（能源拉低至3.7%）但核心2.9%创5月新高，1月加息概率约80%。10Y美债12月于4.93%高位、曲线半年\"熊平\"加剧（2s10s收窄至+15bp）；信用利差继续走阔（HY 376bp创年内新高）。两大品类的分析与结论如下。":
  "The keyword for 2026 bonds remains 'higher for longer' — now officially stamped: the Dec 9 hike to 4.00–4.25% came with a dot-plot median of 4.6% for end-2027 (two more hikes). November CPI cooled on energy (3.7%) but core hit 2.9%, and January hike odds are ~80%. The 10Y sits at 4.93% with the bear-flattening steeper (2s10s +15bp); spreads keep widening (HY 376bp, YTD high).",
"2026年的收官阶段，无息资产的处境从\"承压\"恶化到\"破位\"：12-09加息+鹰派点阵图把实际利率与美元双双锁定高位，黄金跌破10月底的前低、创52周新低（现货约$3,750–3,800，较1月历史高点回撤约32%），比特币跌至$47.6k（YTD -46%）；世界黄金协会直言金价全年表现创2013年以来最差、2027年或再跌10%。两大品类的分析如下。":
  "Into year-end, non-yielding assets went from 'pressured' to 'breaking down': the Dec 9 hike and hawkish dots locked real rates and the dollar high; gold broke its October low to a 52-week low (~$3,750–3,800 spot, -32% from January's record) and Bitcoin fell to $47.6k (YTD -46%). The World Gold Council called 2026 the worst year since 2013 and sees another 10% downside in 2027.",
"四大经济体核心指标横向对比——点击切换指标；GDP与CPI口径为最新可得值（见注释），PMI美/欧/中为11月读数、日本为9月，政策利率为12月FOMC（加息落地）后的现行水平。":
  "Cross-economy comparison — click to switch indicators; GDP and CPI are latest available (see notes), PMI is November for US/EU/CN and September for Japan, policy rates reflect the December FOMC (hike delivered).",
}

# 解析并更新 GMR_I18N
m = re.search(r'window\.GMR_I18N = (\{.*?\});\s*</script>', s, re.S)
d = json.loads(m.group(1))
n_add, n_upd = 0, 0
for zh, en in PAIRS.items():
    if zh in d: d[zh] = en; n_upd += 1
    else: d[zh] = en; n_add += 1
# 清理已不存在于正文的旧键（防字典膨胀）
body = s[:m.start()] + s[m.end():]
removed = 0
for k in list(d.keys()):
    if len(k) > 30 and k not in body and "：" in k:
        del d[k]; removed += 1
new_js = "window.GMR_I18N = " + json.dumps(d, ensure_ascii=False, separators=(",",":")) + "\n</script>"
s = s[:m.start()] + new_js + s[m.end():]
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(f"I18N: 新增/更新 {n_add+n_upd} 条，清理陈旧长键 {removed} 条，字典总量 {len(d)}")
