# -*- coding: utf-8 -*-
"""06章机构观点 16卡 更新至 2026-12 口径"""
import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html")
s = open(P, encoding="utf-8").read()

h_stk = s.index('<h3>股市</h3>')
grid_start = s.rfind('<div class="grid g3">', 0, h_stk)
i_tip = s.index('<p style="font-size:13px;color:var(--ink-2)">提示')
card_tip_start = s.rfind('<div class="card"', 0, i_tip)

NEW = """<div class="grid g3">
    <div class="card">
      <h3>股市</h3>
      <div class="inst">
        <div class="i-head"><span class="i-name">高盛 Goldman Sachs</span><span class="i-tag it-pos">看多 · 回报收敛</span><span class="i-date">12月更新</span></div>
        <p>维持年底标普500目标 <b>8,000点</b>（2026 EPS $340、+24%），2027年目标<b>8,700</b>——EPS看$400（+18%，AI资本开支减速使盈利增长降温），但<b>"回调后估值变便宜，即使盈利增长放缓，回报仍为正"</b>：AI融资担忧被定性为估值问题而非盈利问题。</p>
      </div>
      <div class="inst">
        <div class="i-head"><span class="i-name">摩根士丹利 Morgan Stanley</span><span class="i-tag it-pos">看多</span><span class="i-date">11月底/12月</span></div>
        <p>Wilson维持年底 <b>8,000点</b>、2027年底8,700：现价隐含约15%上行——"表象之下的弱势说明我们更接近调整的尾声而非开端"，短期任何额外走弱都是<b>增加敞口的机会</b>；但12月的AI融资风波正在测试这一判断的成色。</p>
      </div>
      <div class="inst">
        <div class="i-head"><span class="i-name">Yardeni Research</span><span class="i-tag it-neg">两个月内两次下调</span><span class="i-date">11-27 / 12月</span></div>
        <p>2026年底目标两个月内两连降：<b>8,400 → 7,900（9月）→ 7,500</b>（11月AI抛售后），2027年看8,500–9,000；不预期衰退、但不排除更深调整——"这是对AI行情的重新定价，不是牛市的终结"。</p>
      </div>
    </div>

    <div class="card">
      <h3>债市</h3>
      <div class="inst">
        <div class="i-head"><span class="i-name">摩根士丹利（利率）</span><span class="i-tag it-neg">最鹰：2027三次加息</span><span class="i-date">12-10</span></div>
        <p>FOMC后把2027年加息预期从一次上调至<b>三次（1月/3月/4月，峰值4.75–5.00%）</b>，超过BofA/巴克莱/UBS（两次）与汇丰（一次）；"对前两次加息的信心相当高，第三次取决于供给侧冲击消退的速度"——PCE到2027年4月前难回3%下方。</p>
      </div>
      <div class="inst">
        <div class="i-head"><span class="i-name">国盛证券（中资）</span><span class="i-tag it-pos">看转鸽：2027下半年降息</span><span class="i-date">12月</span></div>
        <p>与华尔街的加息合唱相反，国盛等中资机构预期<b>2027年下半年美联储转向降息</b>——加息集中兑现后增长与就业走弱（11月非农已-0.6万）将成为主导变量。<b>从大摩的三次加息到中资行的下半年降息，2027年利率路径的街际分歧是多年来最宽的一次。</b></p>
      </div>
      <div class="inst">
        <div class="i-head"><span class="i-name">先锋集团 Vanguard</span><span class="i-tag it-neg">信用警告</span><span class="i-date">12月</span></div>
        <p>警告企业债价格未来数月或受冲击——<b>亚马逊/Meta/Alphabet/甲骨文的大额发债在路上</b>，AI资本开支令2026年企业债发行预计达<b>$1.8万亿（摩根大通）</b>；供给潮让买方议价权上升，IG 97bp的利差保护"从极薄修复到薄"。</p>
      </div>
    </div>

    <div class="card">
      <h3>商品</h3>
      <div class="inst">
        <div class="i-head"><span class="i-name">世界黄金协会</span><span class="i-tag it-mix">2027区间为基准 · 两尾不对称</span><span class="i-date">12-10发布</span></div>
        <p>《Gold Outlook 2027》：2026年-16%创<b>2013年以来最差</b>、较1月$5,500纪录回撤约35%；2027年基准=现价已反映共识、<b>区间震荡</b>；情景：<b>再加息+美元强→再跌10%</b>（无结构性冲击跌超15%不太可能）、增长放缓+降息→<b>反弹10–20%</b>——上行尾部反而更厚；1970年代以来仅三次这种规模的回调，且黄金自1990年代中以来从未连跌两年。</p>
      </div>
      <div class="inst">
        <div class="i-head"><span class="i-name">TD证券</span><span class="i-tag it-mix">支撑$3,200–3,300 · 长多未死</span><span class="i-date">12月</span></div>
        <p>下一主要长期支撑位<b>$3,200–3,300</b>（强调非基准情形）；但2027年Q4均价仍预测<b>$5,000</b>——回调未改长期判断；亚洲黄金ETF前11个月净流入约<b>$190亿</b>、全球约$400亿，需求端并未退场。</p>
      </div>
      <div class="inst">
        <div class="i-head"><span class="i-name">高盛（原油）</span><span class="i-tag it-neg">12月布油上调至$105</span><span class="i-date">11-01</span></div>
        <p>布伦特12月预测从$90上调至<b>$105</b>（WTI $94），2027年基准情形中计入<b>1mb/d全球供应中断准备金</b>（俄乌+中东双重冲突）；ANZ同看$105、UBS $110——<b>油价高企正是美欧核心通胀黏性与"更高更久"的源头</b>。</p>
      </div>
    </div>
  </div>

  <div class="grid g2" style="margin-top:14px">
    <div class="card">
      <h3>亚洲股市</h3>
      <div class="inst">
        <div class="i-head"><span class="i-name">摩根士丹利（中国）</span><span class="i-tag it-pos">接棒看多：沪深300上调至5,400</span><span class="i-date">12月</span></div>
        <p>Laura Wang团队把沪深300目标从4,840（2026年12月）上调至<b>5,400（2027年Q2）</b>、隐含约9%上行——A股Q1盈利miss差距从23.2%收窄至12.5%，中企在全球供应链的主导地位+电商监管带来更理性的竞争格局是支撑。</p>
      </div>
      <div class="inst">
        <div class="i-head"><span class="i-name">高盛（中国）</span><span class="i-tag it-pos">超配 · PPI转正=新盈利周期</span><span class="i-date">12月</span></div>
        <p>维持中国超配，沪深300 12个月目标上调至<b>5,300</b>；<b>PPI转正标志中国工业部门进入新的盈利扩张周期</b>；三条配置线：AI硬件与算力基建、十五五规划受益（先进制造/新能源/生科）、HALO资产与能源安全（电力/油气/电网）。</p>
      </div>
      <div class="inst">
        <div class="i-head"><span class="i-name">野村（日本）</span><span class="i-tag it-mix">下调日经：利率压PER</span><span class="i-date">11-09</span></div>
        <p>日经2026年底目标下调至<b>62,000</b>（自70,000）——下调的不是盈利（盈利预测微升）而是<b>利率上行+AI股高估对PER的压制</b>；下一个历史高点（超越6月的72,366）要到<b>2028年底至2029年初</b>；USD/JPY看2027年末<b>150</b>。</p>
      </div>
    </div>

    <div class="card">
      <h3>亚洲债市</h3>
      <div class="inst">
        <div class="i-head"><span class="i-name">野村（BOJ路径）</span><span class="i-tag it-neg">12月+明年3月各加息25bp</span><span class="i-date">12-10</span></div>
        <p>维持BOJ 12月加息25bp、<b>2027年3月再加息至1.75%</b>的路径；USD/JPY看<b>150</b>（2027年末）——日元趋势升值引发的套息平仓是日债与全球风险资产的共同风险线。</p>
      </div>
      <div class="inst">
        <div class="i-head"><span class="i-name">摩根大通私人银行</span><span class="i-tag it-pos">亚洲信用仍偏多（口径较旧）</span><span class="i-date">2026年中展望</span></div>
        <p>亚洲高收益收益率约<b>7.8%</b>、年内违约近零，未来12个月总回报预计亚洲IG 5.0–5.5%、<b>HY 7–8%</b>（口径：2026年中展望、未更新）——<b>但美国HY 376bp的走阔与AI融资担忧正在测试这一判断，12月是检验期</b>。</p>
      </div>
      <div class="inst">
        <div class="i-head"><span class="i-name">野村（日债）</span><span class="i-tag it-neg">日债承压</span><span class="i-date">12月更新</span></div>
        <p>10Y JGB 9月破<b>3.0%</b>（1996年来首次）后回落至约2.8–3.0%：高市政府143万亿日元创纪录预算请求+BOJ加息路径（12月+3月）叠加，债市"亮起警示灯"、警惕英国"特拉斯时刻"重演——<b>日债仍是亚洲真正的空方</b>。</p>
      </div>
    </div>
  </div>

  """
s = s[:grid_start] + NEW + s[card_tip_start:]

# 提示卡的发布期说明更新
s = s.replace("美股目标多为5–10月间发布", "美股目标多为9–12月间发布", 1)

open(P, "w", encoding="utf-8", newline="\n").write(s)
print("SAVED 机构观点 16卡 2026-12 版")
