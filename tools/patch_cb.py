# -*- coding: utf-8 -*-
"""央行专区+四经济体卡片 更新至 2026-12 口径"""
import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html")
s = open(P, encoding="utf-8").read()

# ============ A. 四经济体卡片 grid ============
a0 = s.index('<h3><span class="dot" style="background:var(--c-us)"></span>美国 — 增长韧性')
gridA_start = s.rfind('<div class="grid g2"', 0, a0)
h_cb = s.index('<h3>央行专区：最新政策与利率路径前瞻</h3>')
card_cb_start = s.rfind('<div class="card"', 0, h_cb)

NEW_A = """<div class="grid g2" style="margin-top:16px">
    <div class="card eco">
      <h3><span class="dot" style="background:var(--c-us)"></span>美国 — 增长韧性 + 核心再通胀 + 鹰派落地</h3>
      <p>Q3 GDP修正值年化<b>+4.3%</b>（12-23终值待公布；消费与AI投资强劲）；11月CPI同比<b>+3.7%</b>（能源环比-4.6%拉低整体、环比-0.1%为6月来首次转负），但<b>核心2.9%创5月来新高</b>、住房环比加速至+0.4%——通胀黏性给了鹰派底气。劳动力市场信号分化：失业率<b>4.0%</b>，11月非农<b>-0.6万</b>（负增长但主要为罢工/政府裁员扰动）、初请失业金维持低位——招聘放缓但裁员未起。12-09 FOMC加息25bp至<b>4.00–4.25%</b>（12-0全票），点阵图2027年底中值从4.1%大幅上修至<b>4.6%</b>——"更高更久"从市场猜测变成官方路径，1月加息概率约80%。<b>"滞胀式边缘"的判定维持，紧缩正在从风险变成路径。</b></p>
      <div class="facts">
        <div class="fact"><span class="k">GDP（Q3 修正值，年化）</span><span class="v">+4.3%（终值 12-23 公布；消费与AI投资强劲）</span></div>
        <div class="fact"><span class="k">CPI（11月，同比）</span><span class="v">+3.7%（核心2.9%创5月新高、住房+0.4%加速——黏性未解）</span></div>
        <div class="fact"><span class="k">失业率（11月）</span><span class="v">4.0%；非农-0.6万（罢工/政府裁员扰动为主）</span></div>
        <div class="fact"><span class="k">制造业PMI（ISM，11月）</span><span class="v">55.4（连续11个月扩张；新订单56.9走强）</span></div>
        <div class="fact"><span class="k">联邦基金利率</span><span class="v">4.00–4.25%（12-09加息25bp，12-0全票；年内第二次）</span></div>
        <div class="fact"><span class="k">关键日历</span><span class="v">PCE（12-23）、2027年1月FOMC（加息约80%定价）</span></div>
      </div>
    </div>
    <div class="card eco">
      <h3><span class="dot" style="background:var(--c-cn)"></span>中国 — 通胀回落 + PMI回升 + 宽松空间全球独有</h3>
      <p>11月CPI同比<b>+0.6%</b>（连续两月回落）、核心0.8%低位；<b>PPI +5.3%自7月以来首次回落</b>——上游涨价压力边际缓和。制造业PMI回升至<b>49.4</b>（+0.1，仍收缩但止跌）、财新51.6连续12个月扩张、新订单与生产分项走强——"外热内冷"出现边际改善的初步信号。政策端：LPR连续19个月未动，通胀0.6%使中国仍是<b>全球唯一有大幅宽松空间的主要经济体</b>；11月央行黄金储备续增。全球跌市中沪深300近1月仅-0.2%、六大指数唯一站上20日线——"政策空间+估值折让+资金轮动"的三重定价正在展开，12月政策窗口是下一个观察点。</p>
      <div class="facts">
        <div class="fact"><span class="k">GDP（Q3，同比）</span><span class="v">+4.5%（前三季度 +4.6%）</span></div>
        <div class="fact"><span class="k">CPI/PPI（11月，同比）</span><span class="v">+0.6% / +5.3%（PPI自7月首次回落；核心0.8%）</span></div>
        <div class="fact"><span class="k">制造业PMI（官方，11月）</span><span class="v">49.4（+0.1回升；财新51.6连续12个月扩张）</span></div>
        <div class="fact"><span class="k">LPR（1年/5年以上）</span><span class="v">3.00% / 3.50%（连续19个月未变）</span></div>
        <div class="fact"><span class="k">政策空间</span><span class="v">通胀0.6%+PPI回落——全球唯一的大幅宽松空间</span></div>
        <div class="fact"><span class="k">独立行情</span><span class="v">沪深300六大指数唯一站上20日线；央行11月购金续增</span></div>
      </div>
    </div>
    <div class="card eco">
      <h3><span class="dot" style="background:var(--c-jp)"></span>日本 — 通胀超调 + 12-18加息在即 + 股市深度回调</h3>
      <p>11月东京核心CPI <b>2.9%</b>（连续3个月超2%目标）、全国核心（除生鲜能源）<b>2.5%</b>——工资-物价循环继续兑现，<b>12-18加息25bp至1.50%已是基准情形</b>（否则才是意外）；2027年1月起ETF出售翻倍至8,600亿日元/年，正常化从利率扩展到资产负债表。股市在为一切提前定价：<b>日经距10月高点回撤18.8%</b>、近3月-8.2%——AI重定价+日元拐点双杀，但制造业PMI 54.1连续扩张、盈利年增约+9.5%的基本面未变——<b>回调是估值与头寸问题，不是景气问题</b>。</p>
      <div class="facts">
        <div class="fact"><span class="k">核心CPI（11月，同比）</span><span class="v">东京2.9%（连续3个月超2%目标）；全国核心2.5%</span></div>
        <div class="fact"><span class="k">制造业PMI</span><span class="v">54.1（连续扩张；盈利年增约+9.5%）</span></div>
        <div class="fact"><span class="k">BOJ 政策利率</span><span class="v">1.25%（12-18加息至1.50%为基准情形、几乎全定价）</span></div>
        <div class="fact"><span class="k">日经225</span><span class="v">距10月高点-18.8%、近3月-8.2%——最强主线成回撤最深</span></div>
        <div class="fact"><span class="k">估值</span><span class="v">TTM约18.3 / 远期约15.0——较美股折让重新扩大</span></div>
        <div class="fact"><span class="k">缩表</span><span class="v">2027年1月起ETF出售翻倍至8,600亿日元/年</span></div>
      </div>
    </div>
    <div class="card eco">
      <h3><span class="dot" style="background:var(--c-eu)"></span>欧元区 — 通胀快速降温 + 12-17或按兵不动</h3>
      <p>11月调和CPI初值<b>3.7%</b>（自10月4.0%回落）、核心<b>2.4%</b>明显降温——欧元区"能源通胀"消退得比美国更快，<b>12-17 ECB会议的加息压力大幅缓解</b>、甚至打开2027年转鸽想象；这与美国核心2.9%创5月新高形成鲜明对照。实体面：11月制造业PMI <b>53.0</b>（德国55.1带动）仍在扩张，Q3盈利+21%（斯托克600口径）托底。技术面空头排列+双死叉是六大指数最弱之一——<b>但核心通胀快速回落是欧股独有的看多期权</b>。</p>
      <div class="facts">
        <div class="fact"><span class="k">CPI（11月初值，同比）</span><span class="v">3.7%（自10月4.0%回落）；核心2.4%明显降温</span></div>
        <div class="fact"><span class="k">制造业PMI（11月）</span><span class="v">53.0（德国55.1带动，仍在扩张）</span></div>
        <div class="fact"><span class="k">ECB 存款利率</span><span class="v">2.50%（12-17会议：通胀降温、加息压力大幅缓解）</span></div>
        <div class="fact"><span class="k">盈利</span><span class="v">Q3 +21%（斯托克600口径）托底</span></div>
        <div class="fact"><span class="k">政策分化</span><span class="v">ECB转鸽想象 vs 美联储"还要再加两次"——全球最大政策路径分化</span></div>
        <div class="fact"><span class="k">技术面</span><span class="v">空头排列+双死叉——六大指数最弱之一</span></div>
      </div>
    </div>
  </div>

  """
s = s[:gridA_start] + NEW_A + s[card_cb_start:]

# ============ B. 央行专区 intro cap ============
i = s.index('<p class="cap" style="margin-top:6px">9月三大央行同月加息')
j = s.index('</p>', i) + 4
NEW_B = """<p class="cap" style="margin-top:6px">12月三大央行剧本分化：Fed 12-09加息落地（4.00–4.25%）且点阵图上修（2027年4.6%=再加两次），BOJ 12-18加息几乎全定价（1.50%），ECB 12-17因通胀快速降温（核心2.4%）加息压力大幅缓解；中国LPR连续19个月未动、宽松空间全球独有。以下前瞻基于各家官方点阵图/预测、路透调查与主流媒体报道，均为预期而非承诺。</p>"""
s = s[:i] + NEW_B + s[j:]

# ============ C. 央行四卡 grid ============
c0 = s.index('<h3><span class="dot" style="background:var(--c-us)"></span>美联储 Fed')
gridC_start = s.rfind('<div class="grid g2">', 0, c0)
h_int = s.index('<h3>整合观察：四个交叉信号')
card_int_start = s.rfind('<div class="card"', 0, h_int)

NEW_C = """<div class="grid g2">
    <div class="card eco">
      <h3><span class="dot" style="background:var(--c-us)"></span>美联储 Fed <span class="badge bg-neg">鹰派落地 · "更高更久"官方化</span></h3>
      <div style="display:flex;align-items:baseline;gap:10px;margin-top:8px">
        <span style="font-size:32px;font-weight:700">4.00–4.25%</span>
        <span style="font-size:12.5px;color:var(--ink-3)">联邦基金利率 · 12-09 加息25bp（12-0全票，Cook与Hammack的加息主张兑现）</span>
      </div>
      <div class="facts">
        <div class="fact"><span class="k">2026年动作</span><span class="v">9-16加息至3.75–4.00% → 10-28按兵不动（两票异议） → 12-09加息至4.00–4.25%</span></div>
        <div class="fact"><span class="k">下次会议</span><span class="v">2027年1月（加息概率约80%）</span></div>
        <div class="fact"><span class="k">近期关键输入</span><span class="v">11月CPI核心2.9%创5月新高；点阵图2027年底中值4.1%→4.6%</span></div>
      </div>
      <p><b>立场：</b>沃什"通胀没有恶化"的安抚未能对冲点阵图——12月点阵图把2027年底中值从4.1%大幅上修至4.6%（还要再加两次），<b>这是12月利率资产最重要的边际变化</b>：决议当天市场温和（10Y -9bp），但1月加息概率随即升至约80%，前端利率被锁死在高位。</p>
      <p><b>利率路径前瞻（12月点阵图中值）：</b>2027年底 <b>4.6%</b>（再加两次）→ 更远端路径待1月SEP更新。<b>最大矛盾：</b>ISM 55.4连续11个月扩张 vs 11月非农-0.6万（罢工/政府裁员扰动）——若2027年上半年加息集中兑现后就业持续走弱，"点阵图下修"会触发久期行情（但那是2027年中的故事）。</p>
    </div>
    <div class="card eco">
      <h3><span class="dot" style="background:var(--c-cn)"></span>中国人民银行 PBoC <span class="badge bg-pos">按兵不动 · 宽松期权全球独有</span></h3>
      <div style="display:flex;align-items:baseline;gap:10px;margin-top:8px">
        <span style="font-size:32px;font-weight:700">3.00%</span>
        <span style="font-size:12.5px;color:var(--ink-3)">1年期LPR（5年以上3.50%）· 自2025年5月起连续19个月未变</span>
      </div>
      <div class="facts">
        <div class="fact"><span class="k">政策利率</span><span class="v">7天逆回购 1.40%（连续19个月未动）</span></div>
        <div class="fact"><span class="k">准备金率</span><span class="v">大型银行 7.50%——仍有降准空间</span></div>
        <div class="fact"><span class="k">最新动作</span><span class="v">结构性工具先行（11-04再贷款利率下调至1%）；11月黄金储备续增</span></div>
      </div>
      <p><b>立场：</b>通胀0.6%、PPI自7月首次回落、PMI 49.4止跌回升——宽松的必要性仍在，但必要性≠紧迫性：央行维持"结构性工具先行、总量宽松后置"。美联储点阵图"2027再加两次"意味着中美利差约束将更长——宽松节奏偏慢。</p>
      <p><b>利率路径前瞻：</b>方向向下、节奏偏慢。<b>中国仍是全球主要经济体中唯一持有"降息期权"的央行</b>——0.6%通胀+PMI回升+全球资金轮动正在把这个期权的行权概率推高；12月政策窗口（中央经济工作会议前后）是下一个观察点，A股/港股的独立行情是宽松期权的市场化预演。</p>
    </div>
    <div class="card eco">
      <h3><span class="dot" style="background:var(--c-jp)"></span>日本央行 BOJ <span class="badge bg-warn">通胀超调 · 12-18加息基准情形</span></h3>
      <div style="display:flex;align-items:baseline;gap:10px;margin-top:8px">
        <span style="font-size:32px;font-weight:700">1.25%</span>
        <span style="font-size:12.5px;color:var(--ink-3)">无担保隔夜利率 · 12-18 会议加息25bp至1.50%为基准情形</span>
      </div>
      <div class="facts">
        <div class="fact"><span class="k">2026年动作</span><span class="v">6-16加至1.00% → 9-18加至1.25%（31年最高） → 10-30按兵不动 → 12-18加息在即</span></div>
        <div class="fact"><span class="k">下次会议</span><span class="v">12-18（加息几乎完全定价）</span></div>
        <div class="fact"><span class="k">通胀与缩表</span><span class="v">11月东京核心2.9%（连续3个月超2%）；2027年1月起ETF出售翻倍至8,600亿日元/年</span></div>
      </div>
      <p><b>立场：</b>植田和男"并非停止加息、将适时调整"——10-30首次确认通胀达标后，11月东京核心2.9%继续超调，12-18落地只是时间问题；<b>真正的新变量是2027年1月起ETF出售翻倍的缩表路径在压估值</b>——正常化从利率扩展到资产负债表。</p>
      <p><b>利率路径前瞻：</b>12-18加息25bp至1.50%是基准情形（否则才是意外）。<b>关键变量是日元：</b>套息平仓风险外溢全球（美元/日元在干预区间内波动）。对日经225而言，-18.8%的回撤已部分定价加息——落地后若不超预期鹰派，分批窗口重新打开；若叠加鹰派指引（2027年再加），则下一段波动刚刚开始。</p>
    </div>
    <div class="card eco">
      <h3><span class="dot" style="background:var(--c-eu)"></span>欧央行 ECB <span class="badge bg-warn">通胀降温 · 12-17或按兵不动</span></h3>
      <div style="display:flex;align-items:baseline;gap:10px;margin-top:8px">
        <span style="font-size:32px;font-weight:700">2.50%</span>
        <span style="font-size:12.5px;color:var(--ink-3)">存款便利利率（MRO 2.65% / 边际借贷 2.90%）· 12-17 会议在即</span>
      </div>
      <div class="facts">
        <div class="fact"><span class="k">2026年动作</span><span class="v">年初2.00% → 6月加至2.25% → 9-10加至2.50% → 10-29按兵不动</span></div>
        <div class="fact"><span class="k">下次会议</span><span class="v">12-17（通胀降温，加息压力大幅缓解）</span></div>
        <div class="fact"><span class="k">通胀与景气</span><span class="v">11月初值3.7%（核心2.4%明显降温）；11月PMI 53.0仍在扩张</span></div>
      </div>
      <p><b>立场：</b>10-29会议把能源冲击列为通胀的主要驱动、拉加德维持"保持警惕"；11月初值给了答案——通胀自4.0%回落至3.7%、核心2.4%快速降温，加息压力大幅缓解、甚至打开2027年转鸽想象——<b>与美联储"还要再加两次"形成全球政策路径的最大分化</b>。</p>
      <p><b>利率路径前瞻：</b>基准情形从"12月加息概率过半"转为<b>"按兵不动+偏鸽表态"</b>——若12-17确认通胀回落趋势，欧股可能是2027年第一个获得估值修复的市场（核心通胀回落是欧股独有的看多期权）。两难大幅缓解：通胀3.7%回落中 vs 增长仍在扩张（PMI 53.0）。</p>
    </div>
  </div>

  """
s = s[:gridC_start] + NEW_C + s[card_int_start:]

# ============ D. 整合观察 card ============
i = s.index('<p style="font-size:13.5px;color:var(--ink-2);margin-top:8px">')
i = s.index('<b style="color:var(--ink-1)">① 政策利率全面抬升', i)
j = s.index('</p>', i) + 4
NEW_D = """<b style="color:var(--ink-1)">① 政策利率的全球分化在12月成型。</b>美国4.00–4.25%且"还要再加两次"（1月约80%定价）→ 欧元区2.50%且通胀降温、转鸽想象浮现 → 日本1.25%且12-18加息在即 → 中国3.0% LPR"可降未降"——Fed的"更高更久"与ECB的转鸽期权同月出现，10Y美债4.93%高位对全球估值的约束未解除。<br>
      <b style="color:var(--ink-1)">② 通胀的"两种世界"在强化。</b>西方黏性（美核心2.9%创5月新高、日东京核心2.9%）vs 中国独自低通胀（CPI 0.6%、PPI 5.3%回落）——中国的宽松期权与全球紧缩尾声的组合，是中国资产独立行情的宏观底座。
      <b style="color:var(--ink-1)">③ 制造业共振：AI引擎的燃料正被重新审视。</b>美55.4 / 日54.1 / 欧53.0 仍在扩张，中国49.4（+0.1回升）——全球共振引擎（AI资本开支+再库存）未变，但Nscale事件让市场开始追问引擎的燃料来源（融资可持续性）。
      <b style="color:var(--ink-1)">④ 分裂政府 + 鹰派点阵图：利率路径压倒财政叙事。</b>中期选举后的"财政收缩+监管收紧"定价与12月点阵图"2027再加两次"叠加——利率路径成为估值的主导变量，这也是"黄金破位、BTC腰斩、短债为王"的共同宏观背景。"""
s = s[:i] + NEW_D + s[j:]

open(P, "w", encoding="utf-8", newline="\n").write(s)
print("SAVED 央行专区+四经济体卡片 2026-12 版")
