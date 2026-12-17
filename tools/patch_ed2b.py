# -*- coding: utf-8 -*-
"""修复未命中的7处：spread cap2 / 国债卡body / gold+btc 卡head与facts"""
import sys, io, os, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html")
s = open(P, encoding="utf-8").read()

def rep(old, new, label):
    global s
    if old not in s: print(f"[MISS] {label}"); return
    s = s.replace(old, new, 1); print(f"[ok] {label}")

def rrep(pat, new, label):
    global s
    m = re.search(pat, s, re.S)
    if not m: print(f"[MISS] {label}"); return
    s = s[:m.start()] + new + s[m.end():]; print(f"[ok] {label}")

# 1) spread cap2（实际含 · 两侧空格）
s = s.replace("ICE BofA OAS（FRED口径），2025-11-07 → 2026-11-02，每点为该周最后观测日",
              "ICE BofA OAS（FRED口径），2025-12-05 → 2026-12-10，每点为该周最后观测日", 1)
print("[ok] spread cap2")

# 2) 国债卡 body（Hammack拼写修正后按原文替换）
i = s.index("四因素拆解：</b>①政策利率——10-28 FOMC按兵不动")
j = s.index("</p>", s.index("结论：维持看好短债，长端的配置价值被选举边际抬升"))
NEW_BODY = """四因素拆解：</b>①政策利率——12-09加息落地（12-0全票，Cook与Hammack的加息主张兑现），但点阵图2027年底中值从4.1%大幅上修至4.6%——市场此前定价"明年最多再加一次"，现在是"还要加两次"，<b>这是12月利率资产最重要的边际变化</b>：决议当天市场温和（沃什安抚"通胀没有恶化"、10Y -9bp），但1月加息概率随即升至约80%，前端利率被锁死在高位；②通胀预期——11月CPI表面降温（能源-4.6%拉低整体至3.7%、环比-0.1%为6月来首次转负），但核心2.9%创5月新高、住房环比加速至+0.4%——通胀黏性给了鹰派点阵图底气，"表面降温"不构成政策转向条件；③期限溢价——20Y 5.35%仍为全曲线最高、20Y–30Y倒挂转正+5bp，供给压力的定价痕迹未消；AI资本开支融资潮继续成倍增加公司债供给（2026年预计$1.8万亿）；④供应——QT缩表延续，财政部再融资高峰未过。<b>值得注意的下行风险：若2027年上半年加息集中兑现后经济明显放缓（11月非农已-0.6万），点阵图下修会触发久期行情——但那是2027年中的故事。</b></p>
      <p><b>结论：短久期为王，久期切换需要信号。</b>3M–2Y锁定4.25%–4.8%的票息——这是被官方路径背书的确定性收益；10Y 4.93%的配置价值在鹰派点阵图下被打折，切换久期的信号=点阵图下修或就业数据趋势性走弱，出现前不做左侧。</p>"""
s = s[:i] + NEW_BODY + s[j+4:]
print("[ok] 国债卡body")

# 3) gold card head+lead（h3 起 至 lead 的 </p>）
rrep(r'<h3>黄金 <span class="badge bg-warn">.*?</p>',
"""<h3>黄金 <span class="badge bg-neg">结论：下沿已破——分批更谨慎，等企稳信号</span></h3>
      <p class="lead">12月的破位是基本面驱动而非流动性挤出：加息落地+点阵图上修+美元走强，<b>金价跌破$3,886前低、创52周新低约$3,750</b>；CPI后反弹站回$3,800只是超卖修复。</p>""", "gold head")

# 4) gold facts 块
rrep(r'<div class="facts" style="margin-top:10px;border-top:1px solid var\(--grid\);padding-top:8px">\s*<div class="fact"><span class="k">现价/52周区间</span>.*?</div>\s*</div>',
"""<div class="facts" style="margin-top:10px;border-top:1px solid var(--grid);padding-top:8px">
        <div class="fact"><span class="k">现价/52周区间</span><span class="v">约$3,800（12-10，CPI后反弹）；52周新低约$3,715（12月上旬），较1月历史高点约-32%</span></div>
        <div class="fact"><span class="k">实际利率（逆风）</span><span class="v">加息落地+点阵图2027再加两次——实际利率与美元锁定高位，逆风比10月更强</span></div>
        <div class="fact"><span class="k">12月破位性质</span><span class="v">与10-30的流动性挤出不同：本轮是"政策路径驱动"的估值下移，修复需要利率拐点而非流动性回补</span></div>
        <div class="fact"><span class="k">央行购金</span><span class="v">趋势未变（11月中国央行黄金储备续增）——长期支撑仍在，但不足以对抗短期利率逆风</span></div>
        <div class="fact"><span class="k">机构观点（新）</span><span class="v">世界黄金协会：2026年金价表现料创2013年以来最差、2027年或再跌10%——官方机构罕见明确看跌</span></div>
        <div class="fact"><span class="k">情绪极值</span><span class="v">黄金饰品价格2022年3月以来首次同比转降（中国11月CPI分项-8.5%）——消费端已经在为金价下行定价</span></div>
      </div>""", "gold facts")

# 5) btc card head+lead
rrep(r'<h3>比特币 <span class="badge bg-neg">.*?</p>',
"""<h3>比特币 <span class="badge bg-neg">结论：52周新低——融资环境收紧的直接受害者，等右侧</span></h3>
      <p class="lead">10月初84,479的反弹在加息与AI融资担忧面前彻底夭折：<b>$47.6k创52周新低（12-11）、YTD -46%、单周-10.6%</b>——高利率时代融资依赖型资产的定价正在回归。</p>""", "btc head")

# 6) btc facts 块
rrep(r'<div class="facts" style="margin-top:10px;border-top:1px solid var\(--grid\);padding-top:8px">\s*<div class="fact"><span class="k">现价/年表现</span>.*?</div>\s*</div>',
"""<div class="facts" style="margin-top:10px;border-top:1px solid var(--grid);padding-top:8px">
        <div class="fact"><span class="k">现价/年表现</span><span class="v">$47,606（12-11，FRED口径，52周新低）；YTD -46%、一年约-55%</span></div>
        <div class="fact"><span class="k">周期定位</span><span class="v">2024-04减半后第2年；顶在减半后18个月（2025-10）；下轮减半2028-04</span></div>
        <div class="fact"><span class="k">回撤结构</span><span class="v">峰值114,087（2025-10）→ 58,586（6-30）→ 84,479（10月初反弹）→ <b>47,606（12-11，跌破6月低点、创52周新低）</b></span></div>
        <div class="fact"><span class="k">融资环境（新增主变量）</span><span class="v">点阵图2027再加两次=融资成本高位更久；矿企现金流、杠杆持仓、项目融资三线承压</span></div>
        <div class="fact"><span class="k">ETF资金流</span><span class="v">净流出延续（IBIT单月AUM约-8%、上周全类净流出约$18亿）——边际买家退场判断连续第三个月成立</span></div>
        <div class="fact"><span class="k">历史对照</span><span class="v">减半后熊市第二年的深度下行（对应2015/2022下半年）——周期形态与2018年Q4的相似度在上升</span></div>
      </div>""", "btc facts")

open(P, "w", encoding="utf-8", newline="\n").write(s)
print("SAVED fix")
