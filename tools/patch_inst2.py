# -*- coding: utf-8 -*-
"""06章机构观点：整体重建（修复破损嵌套+两行制头部+Yardeni→德银）"""
import sys, io, os, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html")
s = open(P, encoding="utf-8").read()

# ---------- 1) CSS：两行制头部 ----------
old_css = """.inst .i-head{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
.inst .i-name{font-size:14px;font-weight:650}
.inst .i-date{font-size:11px;color:var(--ink-3);border:1px solid var(--border);border-radius:10px;padding:0 7px}
.inst p{font-size:13px;color:var(--ink-2);margin-top:5px;line-height:1.65}
.inst p b{color:var(--ink-1)}
.inst .i-tag{font-size:11px;border-radius:10px;padding:0 7px;font-weight:600}"""
new_css = """.inst .i-head{display:flex;align-items:baseline;justify-content:space-between;gap:8px}
.inst .i-name{font-size:14px;font-weight:650}
.inst .i-date{font-size:11px;color:var(--ink-3);border:1px solid var(--border);border-radius:10px;padding:0 7px;white-space:nowrap;flex:none}
.inst p{font-size:13px;color:var(--ink-2);margin-top:7px;line-height:1.65}
.inst p b{color:var(--ink-1)}
.inst .i-tag{font-size:11px;border-radius:10px;padding:1px 9px;font-weight:600;display:inline-block;margin-top:6px}"""
assert old_css in s, "CSS 未找到"
s = s.replace(old_css, new_css, 1)
print("[ok] CSS 两行制头部")

# ---------- 2) 整体重建两个 grid（15卡、嵌套完整） ----------
h_stk = s.index('<h3>股市</h3>')
grid_start = s.rfind('<div class="grid g3">', 0, h_stk)
i_tip = s.index('<p style="font-size:13px;color:var(--ink-2)">提示')
card_tip_start = s.rfind('<div class="card"', 0, i_tip)

def inst(name, date, tagcls, tag, body):
    return f'''<div class="inst">
        <div class="i-head"><span class="i-name">{name}</span><span class="i-date">{date}</span></div>
        <div class="i-tag {tagcls}">{tag}</div>
        <p>{body}</p>
      </div>'''

GS_EQ = "维持年底标普500目标 <b>8,000点</b>（2026 EPS $340、+24%），2027年目标<b>8,700</b>——EPS看$400（+18%，AI资本开支减速使盈利增长降温），但<b>\"回调后估值变便宜，即使盈利增长放缓，回报仍为正\"</b>：AI融资担忧被定性为估值问题而非盈利问题。"
MS_EQ = "Wilson维持年底 <b>8,000点</b>、2027年底8,700：现价隐含约15%上行——\"表象之下的弱势说明我们更接近调整的尾声而非开端\"，短期任何额外走弱都是<b>增加敞口的机会</b>；但12月的AI融资风波正在测试这一判断的成色。"
DB_EQ = "Binky Chadha把2027年底目标设在<b>9,000点</b>（与Jefferies并列街最高、高于8,700的主流簇300点），基于\"股票需求 vs 供给\"框架——创纪录回购与私人资金流入股市足以吸收IPO/增发的回暖；去年12月所设的2026年底<b>8,000点</b>已在兑现中。<b>2027年街目标区间7,800（BofA）–9,000，分歧本身就是信息。</b>"
MS_RATE = "FOMC后把2027年加息预期从一次上调至<b>三次（1月/3月/4月，峰值4.75–5.00%）</b>，超过BofA/巴克莱/UBS（两次）与汇丰（一次）；\"对前两次加息的信心相当高，第三次取决于供给侧冲击消退的速度\"——PCE到2027年4月前难回3%下方。"
BARC = "FOMC后把2027年加息预期从\"1月是本轮最后一次\"上调至<b>1月+3月两次</b>；街的分布就此成形：<b>大摩三次、BofA/巴克莱/UBS两次、汇丰一次</b>——点阵图中值（4.6%=两次）恰好落在街分布的中间。<b>从三次到一次，2027年利率路径的街际分歧是多年来最宽的一次，1月SEP是下一个定价锚。</b>"
VANG = "警告企业债价格未来数月或受冲击——<b>亚马逊/Meta/Alphabet/甲骨文的大额发债在路上</b>，AI资本开支令2026年企业债发行预计达<b>$1.8万亿（摩根大通）</b>；供给潮让买方议价权上升，IG 97bp的利差保护\"从极薄修复到薄\"。"
WGC = "《Gold Outlook 2027》：2026年-16%创<b>2013年以来最差</b>、较1月$5,500纪录回撤约35%；2027年基准=现价已反映共识、<b>区间震荡</b>；情景：<b>再加息+美元强→再跌10%</b>（无结构性冲击跌超15%不太可能）、增长放缓+降息→<b>反弹10–20%</b>——上行尾部反而更厚；1970年代以来仅三次这种规模的回调，且黄金自1990年代中以来从未连跌两年。"
UBS_OIL = "布伦特年底目标一个月内两度上调至<b>$110</b>（自$100，更早约$80），2027年各时点全线上移$5（3月$95 → 6月$90 → 9月$85）；逻辑从产量转向<b>物流</b>：中东→中国的VLCC运费从十年常态的$1–3/桶飙至<b>$30–40</b>，战略储备释放已用尽、中国在回补——<b>市场失去了两大缓冲垫，任何新的霍尔木兹扰动都无险可守</b>。"
GS_OIL = "布伦特12月预测从$90上调至<b>$105</b>（WTI $94），2027年基准情形中计入<b>1mb/d全球供应中断准备金</b>（俄乌+中东双重冲突）；ANZ同看$105——<b>油价高企正是美欧核心通胀黏性与\"更高更久\"的源头</b>。"
MS_CN = "Laura Wang团队把沪深300目标从4,840（2026年12月）上调至<b>5,400（2027年Q2）</b>、隐含约9%上行——A股Q1盈利miss差距从23.2%收窄至12.5%，中企在全球供应链的主导地位+电商监管带来更理性的竞争格局是支撑。"
GS_CN = "维持中国超配，沪深300 12个月目标上调至<b>5,300</b>；<b>PPI转正标志中国工业部门进入新的盈利扩张周期</b>；三条配置线：AI硬件与算力基建、十五五规划受益（先进制造/新能源/生科）、HALO资产与能源安全（电力/油气/电网）。"
NOM_JP = "日经2026年底目标下调至<b>62,000</b>（自70,000）——下调的不是盈利（盈利预测微升）而是<b>利率上行+AI股高估对PER的压制</b>；下一个历史高点（超越6月的72,366）要到<b>2028年底至2029年初</b>；USD/JPY看2027年末<b>150</b>。"
NOM_BOJ = "维持BOJ 12月加息25bp、<b>2027年3月再加息至1.75%</b>的路径；USD/JPY看<b>150</b>（2027年末）——日元趋势升值引发的套息平仓是日债与全球风险资产的共同风险线。"
JPM_ASIA = "亚洲高收益收益率约<b>7.8%</b>、年内违约近零，未来12个月总回报预计亚洲IG 5.0–5.5%、<b>HY 7–8%</b>（口径：2026年中展望、未更新）——<b>但美国HY 376bp的走阔与AI融资担忧正在测试这一判断，12月是检验期</b>。"
NOM_JGB = "10Y JGB 9月破<b>3.0%</b>（1996年来首次）后回落至约2.8–3.0%：高市政府143万亿日元创纪录预算请求+BOJ加息路径（12月+3月）叠加，债市\"亮起警示灯\"、警惕英国\"特拉斯时刻\"重演——<b>日债仍是亚洲真正的空方</b>。"

NEW = f'''<div class="grid g3">
    <div class="card">
      <h3>股市</h3>
      {inst("高盛 Goldman Sachs", "12月更新", "it-pos", "看多 · 回报收敛", GS_EQ)}
      {inst("摩根士丹利 Morgan Stanley", "11月底/12月", "it-pos", "看多", MS_EQ)}
      {inst("德意志银行 Deutsche Bank", "11月底/12月", "it-pos", "2027年最乐观：9,000点", DB_EQ)}
    </div>

    <div class="card">
      <h3>债市</h3>
      {inst("摩根士丹利（利率）", "12-10", "it-neg", "最鹰：2027三次加息", MS_RATE)}
      {inst("巴克莱 Barclays", "12-10", "it-neg", "上调至两次：1月+3月", BARC)}
      {inst("先锋集团 Vanguard", "12月", "it-neg", "信用警告", VANG)}
    </div>

    <div class="card">
      <h3>商品</h3>
      {inst("世界黄金协会", "12-10发布", "it-mix", "2027区间为基准 · 两尾不对称", WGC)}
      {inst("UBS（原油）", "10-27/28", "it-neg", "年底布油上调至$110", UBS_OIL)}
      {inst("高盛（原油）", "11-01", "it-neg", "12月布油上调至$105", GS_OIL)}
    </div>
  </div>

  <div class="grid g2" style="margin-top:14px">
    <div class="card">
      <h3>亚洲股市</h3>
      {inst("摩根士丹利（中国）", "12月", "it-pos", "接棒看多：沪深300上调至5,400", MS_CN)}
      {inst("高盛（中国）", "12月", "it-pos", "超配 · PPI转正=新盈利周期", GS_CN)}
      {inst("野村（日本）", "11-09", "it-mix", "下调日经：利率压PER", NOM_JP)}
    </div>

    <div class="card">
      <h3>亚洲债市</h3>
      {inst("野村（BOJ路径）", "12-10", "it-neg", "12月+明年3月各加息25bp", NOM_BOJ)}
      {inst("摩根大通私人银行", "2026年中展望", "it-pos", "亚洲信用仍偏多（口径较旧）", JPM_ASIA)}
      {inst("野村（日债）", "12月更新", "it-neg", "日债承压", NOM_JGB)}
    </div>
  </div>

  '''
s = s[:grid_start] + NEW + s[card_tip_start:]

# ---------- 3) 校验嵌套 ----------
seg = s[s.index('<section id="sec-inst">'):]
seg = seg[:seg.index('</section>')+12]
for kw in ["先锋集团", "高盛（原油）", "德意志银行", "Yardeni", "国盛", "TD证券"]:
    print(f"  {kw}: {seg.count(kw)}")
assert seg.count("<div") == seg.count("</div>"), f"div 不平衡: {seg.count('<div')} vs {seg.count('</div>')}"
print("[ok] div 嵌套平衡")

open(P, "w", encoding="utf-8", newline="\n").write(s)
print("SAVED 重建完成")
