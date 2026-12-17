# -*- coding: utf-8 -*-
"""月报新增 07 观点复盘节（位于06机构观点之后、页脚之前）+ 导航链接"""
import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "index.html")
s = open(P, encoding="utf-8").read()

# 1) 导航链接
old_nav = '    <a class="link" href="#sec-inst">机构观点</a>'
new_nav = '    <a class="link" href="#sec-inst">机构观点</a>\n    <a class="link" href="#sec-review">观点复盘</a>'
assert old_nav in s
s = s.replace(old_nav, new_nav, 1)
print("[ok] 导航")

# 2) 新增 section（在 </section> 与 <footer> 之间）
i = s.index("<footer>")
NEW = '''
<!-- ===================== 七、观点复盘 ===================== -->
<section id="sec-review">
  <h2 class="sec"><span class="no">07</span>上期观点复盘</h2>
  <p class="sec-desc">观点归因：每期报告发布后，将编辑观点编码为 -2（强空）至 +2（强多）的横截面因子，与前瞻21个交易日的实际收益对照——方向命中率与秩相关（IC）度量观点的历史准确率。本栏目自2026-12期起常设，观点日志持续积累（n期后IC方具统计力）。编码与计算口径：观点分为编者对各期核心判断的量化还原，含主观性。</p>

  <div class="card">
    <h3>2026-11-05期观点复盘（前瞻窗口 11-06 → 12-04）</h3>
    <div style="overflow-x:auto">
    <table class="cfg">
      <tr><th>资产</th><th class="num">观点分</th><th class="num">前瞻21日收益</th><th>判定</th><th>备注</th></tr>
      <tr><td class="v" style="color:var(--good)">短久期美债</td><td class="v">+1.5</td><td class="v" style="color:var(--good)">+0.34%</td><td class="v" style="color:var(--good)">✓ 对</td><td>看多命中——加息周期短久期占优的判断稳定兑现</td></tr>
      <tr><td class="v" style="color:var(--c-neg)">比特币</td><td class="v">-1.0</td><td class="v" style="color:var(--c-neg)">-42.44%</td><td class="v" style="color:var(--good)">✓ 大对</td><td>本期最大单笔命中：减半后周期下行判断兑现为深度回调</td></tr>
      <tr><td class="v" style="color:var(--c-cn)">沪深300</td><td class="v">-1.0</td><td class="v" style="color:var(--c-neg)">-2.96%</td><td class="v" style="color:var(--good)">✓ 对</td><td>看空兑现</td></tr>
      <tr><td class="v">中长久期美债</td><td class="v">-0.5</td><td class="v" style="color:var(--c-neg)">-0.76%</td><td class="v" style="color:var(--good)">✓ 对</td><td>看空兑现</td></tr>
      <tr><td class="v" style="color:var(--c-us)">标普500</td><td class="v">+1.0</td><td class="v" style="color:var(--c-neg)">-1.62%</td><td class="v" style="color:var(--c-neg)">✗ 错</td><td>看多落空——大选后回调</td></tr>
      <tr><td class="v" style="color:var(--c-us)">纳指100</td><td class="v">+1.5</td><td class="v" style="color:var(--c-neg)">-0.45%</td><td class="v" style="color:var(--c-neg)">✗ 错</td><td>看多落空</td></tr>
      <tr><td class="v" style="color:var(--c-jp)">日经225</td><td class="v">+1.5</td><td class="v" style="color:var(--c-neg)">-3.21%</td><td class="v" style="color:var(--c-neg)">✗ 错</td><td>追高型多头连续两期失败</td></tr>
      <tr><td class="v" style="color:var(--c-eu)">原油</td><td class="v">+1.0</td><td class="v" style="color:var(--c-neg)">-8.60%</td><td class="v" style="color:var(--c-neg)">✗ 错</td><td>能源冲击下短期波动放大</td></tr>
      <tr><td class="v" style="color:var(--c-cn)">恒生指数</td><td class="v">0</td><td class="v" style="color:var(--c-neg)">-10.92%</td><td class="v">— 中性</td><td>中性观点不计入命中</td></tr>
      <tr><td class="v" style="color:var(--c-eu)">欧洲斯托克50</td><td class="v">0</td><td class="v" style="color:var(--c-neg)">-2.38%</td><td class="v">— 中性</td><td>同上</td></tr>
      <tr><td class="v">新加坡</td><td class="v">0</td><td class="v" style="color:var(--c-neg)">-6.49%</td><td class="v">— 中性</td><td>同上</td></tr>
      <tr><td class="v" style="color:var(--c-eu)">黄金</td><td class="v">0</td><td class="v" style="color:var(--c-neg)">-7.75%</td><td class="v">— 中性</td><td>同上</td></tr>
    </table>
    </div>
  </div>

  <div class="grid g2" style="margin-top:14px">
    <div class="card eco">
      <h3>累计战绩（10-13、11-05两期，方向性观点 n=17）</h3>
      <div class="facts" style="margin-top:10px">
        <div class="fact"><span class="k">总方向命中率</span><span class="v">8 / 17（47%）——尚低于硬币，样本小无统计力</span></div>
        <div class="fact"><span class="k">看空观点</span><span class="v" style="color:var(--good)">6 / 7（86%）——本期观点的主要alpha来源</span></div>
        <div class="fact"><span class="k">看多观点</span><span class="v" style="color:var(--c-neg)">2 / 10（20%）——唯二命中的均为短久期美债</span></div>
        <div class="fact"><span class="k">每期IC（秩相关）</span><span class="v">10-13期 -0.02 → 11-05期 +0.44（p=0.16）——空头观点开始值钱</span></div>
      </div>
      <p style="font-size:13px;color:var(--ink-2);margin-top:8px">结构性教训：<b>追高型多头观点是弱点</b>（看多日经两期连错、两期看多美股全错），与12-1动量因子在该12资产横截面上"头部反转"的归因结果一致——过去数月"追涨者死"是市场主旋律。<b>行动项：BL模型中多头观点的Ω应赋更大不确定性（降观点权重），看空与债券观点维持现有置信度。</b></p>
    </div>
    <div class="card eco">
      <h3>2026-12-14期观点（已入册，待验证）</h3>
      <div class="facts" style="margin-top:10px">
        <div class="fact"><span class="k">最强多头</span><span class="v">沪深300 +2.0 · 短久期美债 +2.0 · 恒生指数 +1.5</span></div>
        <div class="fact"><span class="k">最强空头</span><span class="v">比特币 -2.0 · 黄金 -1.5</span></div>
        <div class="fact"><span class="k">前瞻窗口</span><span class="v">至2027-01中旬，下期报告揭晓</span></div>
      </div>
      <p style="font-size:13px;color:var(--ink-2);margin-top:8px">本期观察点：①"中国资产独立行情"的+2.0强多头是两期以来第一个非债券的重多头——直接检验本期最核心的主观判断；②黄金-1.5（下沿已破）与比特币-2.0延续空头纪律；③原油+1.0为唯一多头观点中延续上期错误的方向，列为下期复盘重点。</p>
    </div>
  </div>
</section>

'''
s = s[:i] + NEW + s[i:]
print("[ok] 07节插入")

open(P, "w", encoding="utf-8", newline="\n").write(s)
print("SAVED")
