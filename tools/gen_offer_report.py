# -*- coding: utf-8 -*-
"""生成 offer 选择分析报告 Word 文档（桌面）"""
import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

OUT = r"C:\Users\donaldzhang\Desktop\offer选择分析报告-冼家耀-中鹏数电vs橡鹿机器人.docx"

doc = Document()

# ---------- 全局样式 ----------
style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(10.5)
style.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

NAVY = RGBColor(0x1F, 0x38, 0x64)
GRAY = RGBColor(0x59, 0x59, 0x59)
RED = RGBColor(0xC0, 0x3A, 0x2B)

def h1(t):
    p = doc.add_heading(level=1)
    r = p.add_run(t)
    r.font.color.rgb = NAVY; r.font.size = Pt(15); r.font.name = "Calibri"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
    return p

def h2(t):
    p = doc.add_heading(level=2)
    r = p.add_run(t)
    r.font.color.rgb = NAVY; r.font.size = Pt(12.5); r.font.name = "Calibri"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
    return p

def para(t, bold_prefix=None, size=10.5, color=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    if bold_prefix:
        r = p.add_run(bold_prefix)
        r.bold = True
        r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
        if color: r.font.color.rgb = color
    r = p.add_run(t)
    r.font.size = Pt(size); r.font.name = "Calibri"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
    if color: r.font.color.rgb = color
    return p

def bullet(t, bold_head=None):
    p = doc.add_paragraph(style="List Bullet")
    if bold_head:
        r = p.add_run(bold_head); r.bold = True
        r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
    r = p.add_run(t)
    r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
    return p

def make_table(rows, header_bold=True):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, cell in enumerate(row):
            c = t.cell(i, j)
            c.text = ""
            p = c.paragraphs[0]
            r = p.add_run(str(cell))
            r.font.size = Pt(9.5); r.font.name = "Calibri"
            r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
            if i == 0 and header_bold:
                r.bold = True
    for j in range(len(rows[0])):
        if j > 0:
            for i in range(len(rows)):
                t.cell(i, j).paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    return t

# ---------- 封面 ----------
for _ in range(6):
    doc.add_paragraph()
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Offer 选择分析报告")
r.font.size = Pt(28); r.bold = True; r.font.color.rgb = NAVY
r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("中鹏数电（佛山） vs 橡鹿机器人（深圳）")
r.font.size = Pt(16); r.font.color.rgb = GRAY
r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("候选人：冼家耀 · 机械工程师岗位（2027届硕士校招）")
r.font.size = Pt(12); r.font.color.rgb = GRAY
r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("2026年12月")
r.font.size = Pt(11); r.font.color.rgb = GRAY
r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
doc.add_page_break()

# ---------- 结论摘要 ----------
h1("摘要与结论")
para("本报告基于两家公司的公开信息尽调、候选人简历评估与双方薪资方案，对中鹏数电（佛山）与橡鹿机器人（深圳）两个 offer 进行综合比较。核心结论如下：")
bullet("从职业匹配度看，橡鹿明显更适合——候选人硕士方向（先进机器人技术）、核心项目（仿人灵巧手结构设计与仿真）、技能栈（SolidWorks/Creo、Ansys、STM32、公差分析）与橡鹿的机器人本体结构研发岗位逐条对应；中鹏的配电设备属于成熟行业机械设计，机器人相关技能将在三年内折旧。", "赛道匹配：")
bullet("算上中鹏包吃包住（4人宿舍+三餐），两家头三年的年存款能力基本打平（橡鹿约9–10万 vs 中鹏约10–11万）——橡鹿的薪资优势在存钱维度上并不成立，20.5万年包买的是赛道而非现金。", "薪酬测算：")
bullet("第3–10年两条路径显著分化：机器人赛道3年跳槽可达25–35万年薪，配电设备赛道约15–18万且跳槽半径限于广佛电力设备圈。", "长期路径：")
bullet("首选橡鹿，但需入职前问清团队定岗、绩效系数分布与未来期权窗口；同时建议拿着橡鹿的20.5万与中鹏谈一次——若中鹏能给到15k/月或书面确认定岗智能成套/数据中心供电新产品线，天秤可回摆。", "建议：")

doc.add_page_break()

# ---------- 一、公司概况 ----------
h1("一、两家公司概况")

h2("1.1 中鹏数电（广东）电气集团股份有限公司 —— 配电设备\u201c小巨人\u201d")
para("2010年4月成立，总部佛山南海（集团总部在金融高新区，制造基地在狮山/丹灶），注册资本9,000万元（实缴6,000万），董事长黄书胡，参保员工约412人。非上市、未引入外部融资，股东以黄氏家族及员工持股平台为主。")
para("主营业务：干式变压器、油浸式变压器、组合式变压器、预装式变电站、开关柜、电能质量装置等配电设备，正向\u201c智能配电+光储充一体化\u201d解决方案转型。客户包括南方电网、国家电网、碧桂园、时代地产等，为南方电网配网设备供应商前三强，节能型智能配电干式变压器细分市场占有率全国第一。")
para("技术与资质：国家级专精特新\u201c小巨人\u201d、广东省制造业单项冠军；累计230余项国家专利；IEC变压器技术委员会及全国变压器标准化技术委员会成员；建成全球首个配电技术\u201c双温老化实验室\u201d；与清华、北大、西安交大、华南理工有产学研合作。")
para("近期大事：2026年10月29日，投资超10亿元的智能制造产业园在南海狮山全面投产（产能扩至原来的3倍），央视《中国新闻》专题报道。董事长提出2026年营收目标超17亿元、2028年冲击30亿元（此前年销售约7亿+）。新增产能对准\u201c算电协同\u201d——数据中心不间断供电、半导体精密生产、光储充等场景，并有出海布局（印尼等市场，IP68防水设备可在水深3米下带电运行72小时）。")
para("行业背景：\u201c十五五\u201d全国电网投资5万亿以上、配电网占比过半，叠加AI数据中心带来的算电协同需求，公司是佛山南海\u201c电力设备智造千亿产业集群\u201d启动项目企业之一。")

h2("1.2 橡鹿机器人 —— 商用AI炒菜机器人龙头")
para("注册主体为橡鹿机器人（北京）有限公司（台港澳法人独资，Robot Robot-X Hong Kong持股98.7%），江苏公司总部在无锡（2022年惠山经开区签约，总投资1.6亿美元），深圳分公司2025年7月成立（南山区，主要承担研发招聘）。2021/2022年创立，聚焦 Robot + Service，阶段性战略为 Robot + Food。")
para("创始团队：老K（郭庆）——达达集团董事长、原美团最高决策层S-team成员、销售委员会执行主席；杨建成——董事长/产品研发者，曾任香格里拉集团CTO，北京大学微米/纳米加工技术国家重点实验室特聘研究员。")
para("核心产品与模式：自研AI炒菜机器人\u201c美膳狮\u201d（小钢炮/中钢炮/火箭炮系列），交付模式为\u201c机器人+菜谱程序+后厨智能管理系统\u201d闭环；商业模式核心是数据飞轮——机器人进真实厨房产生烹饪过程数据→训练烹饪AI模型→能力反哺机器人→进入更多厨房。")
para("市场地位：月出货量1,000+台，行业断层领先（第二名约200台），炒菜机器人市场份额约60–70%；覆盖中国近350城及海外20多个国家，落地3,000个品牌、13,000家门店，累计服务近6亿人次；沉淀近百万道中华美食数字菜谱；新加坡70–80%有爆炒业务的中餐厅已批量装机。")
para("融资与动向：源码资本（天使）→腾讯+IDG领投Pre-A→京东两次投资→2026年4月完成3亿元融资（亦庄国投产业升级基金领投，琥珀、九安、海棠跟投）。2026年7月与海尔智家联合发布家用全自主烹饪机器人CR3；2026年12月与自贡市签约建西南总部；2025年12月参与制定首个商用智能炒菜机国标。")
para("行业增速：2025年商用AI炒菜机器人市场规模77.2亿元、同比+68%，预计2026年达131亿元、2026–2030年CAGR约70%，潜在市场空间测算约4,700亿元（含海外中餐及西餐场景）。")

h2("1.3 一句话对比")
para("中鹏数电是\u201c传统制造业升级+电网投资周期\u201d的盈利型选手（营收7亿→17亿目标，稳定但增长依赖电网资本开支）；橡鹿是\u201c具身智能在餐饮场景规模化落地\u201d的成长型龙头（出货断层第一、腾讯/京东/亦庄国投背书，但仍在投入期）。")

# ---------- 二、候选人画像与匹配度 ----------
doc.add_page_break()
h1("二、候选人画像与匹配度分析")

h2("2.1 候选人画像（冼家耀）")
bullet("佛山大学机械工程硕士（2024.09–2027.06，2027届校招），方向为先进机器人技术；本科广东海洋大学机械设计制造及其自动化（成绩前15%）。")
bullet("核心项目：柔顺欠驱动仿人灵巧手开发——结构设计+运动学/静力学建模+Ansys仿真优化（5轮迭代）+STM32嵌入式控制，抓取实验覆盖20+种典型工件、成功率98.5%；EI会议论文1篇已见刊、SCI一区在审、实用新型专利1项受理中。")
bullet("实习：中国热带农业科学院农机研究所——新型肥料播撒机械结构方案设计，2D/3D绘图、BOM清单、DFMEA/PFMEA文档、可制造性评审、样机验收，具备量产工程流程经验。")
bullet("工具链：SolidWorks/Creo/AutoCAD、Matlab、C语言、STM32嵌入式、Ansys静力学、公差分析、3D打印样件验证、加工工艺对接。")
bullet("地域：广东人，求学轨迹（广东海洋大学→佛山大学）显示珠三角发展意向。")

h2("2.2 与两家公司的匹配度")
bullet("橡鹿深圳分公司正在招聘机械结构研发（岗位要求：齿轮/丝杠/同步带传动方案、电机与传感器选型、批量产品研发）。候选人的灵巧手项目（结构+仿真+嵌入式+样机验证+产业化基础）几乎逐条对应；硕士研究方向即为先进机器人技术。", "橡鹿——匹配度高：")
bullet("变压器/箱变/开关柜属于成熟行业的机械设计，结构迭代慢、以工艺和成本为导向；候选人的机器人方向、STM32、仿真优化能力用不上多少。三年后简历标签为\u201c配电设备结构工程师\u201d，再回机器人赛道难度很大。", "中鹏——匹配度中等：")

make_table([
    ["维度", "橡鹿（深圳）", "中鹏数电（佛山）"],
    ["技能匹配", "★★★★★ 机器人本体，全对口", "★★☆ 成熟设备结构设计"],
    ["赛道增速", "+68%/年，具身智能早期", "电网投资周期，稳"],
    ["薪资预期", "年包20.5w（12薪+年终1个月基本工资）", "转正10–12k/月+奖金补贴"],
    ["稳定性", "创业公司，融资烧钱期", "盈利、家族企业，稳定"],
    ["地理", "深圳（租房贵，离家稍远）", "佛山（家门口，包吃住）"],
    ["3–5年后跳槽", "机器人/具身智能圈，路宽", "电力设备圈，路窄"],
    ["第一份工作标签", "机器人结构工程师", "配电设备结构工程师"],
])

# ---------- 三、薪酬测算 ----------
doc.add_page_break()
h1("三、薪酬与生活成本测算")

h2("3.1 双方薪资方案")
make_table([
    ["项目", "橡鹿机器人（深圳南山）", "中鹏数电（佛山狮山）"],
    ["月薪构成", "基本12,800 + 绩效3,200×系数(0.8–1.5)", "试用期9,000；转正10,000–12,000"],
    ["年终", "12薪 + 年底1个月基本工资", "未明确（有项目奖、全勤奖等）"],
    ["名义年包", "19.7万（0.8）–20.5万（1.0）–22.4万（1.5）", "约13–14.5万+奖金补贴"],
    ["股权激励", "无（校招无期权）", "无"],
    ["住房", "自理（南山单间约2,500–3,500/月）", "免费4人/间宿舍"],
    ["餐饮", "自理（约2,000/月）", "免费三餐+下午茶"],
    ["社保福利", "五险一金", "五险一金+全勤奖/项目奖/节日福利"],
])

h2("3.2 年存款能力测算（关键发现）")
para("深圳到手估算：月扣五险一金及个税后约12,500–13,000元；月生活成本（房租2,500–3,500+餐饮2,000+杂项1,000）约5,500–6,000元；年可存约9–10万元。")
para("佛山到手估算：按11,000元月薪，扣完后约9,200元/月；包吃包住，月支出约1,000元（周末餐、交通、社交）；年可存约10–11万元（含奖金可能更高）。")
make_table([
    ["", "橡鹿（深圳）", "中鹏（佛山）"],
    ["名义年包", "20.5万", "约13–14.5万+奖金"],
    ["月到手", "约12,500–13,000", "约9,200"],
    ["月生活成本", "约5,500–6,000", "约1,000（包吃住）"],
    ["年可存现金", "约9–10万", "约10–11万"],
])
para("结论：算上包吃包住，中鹏头三年的存款能力基本打平甚至略胜橡鹿。\u201c橡鹿钱多\u201d的直觉在存钱维度上不成立——20.5万年包买的是赛道，而非现金。", bold_prefix="关键发现：", color=RED)

h2("3.3 两份薪资单里的信号")
bullet("中鹏的offer话术是\u201c学员制\u201d而非普通劳动合同：\u201c学员在培训期间因考评淘汰或自动离职，薪资按出勤天数结算\u201d——意味着集中培训期+考评淘汰机制。必须问清：培训期时长、历史淘汰率、结业后定岗部门（智能成套/数据中心供电新产品线 vs 传统变压器结构组，直接决定三年后的简历）。\u201c转正10,000–12,000根据试用期表现定\u201d大概率按10,000谈，需有心理预期。", "中鹏——学员制信号：")
bullet("年包20.5万对深圳机器人行业校招属中等偏上但不顶级（头部具身智能公司SP offer可达25–30万）；绩效系数0.8–1.5说明月度考评动真格，KPI压力需有预期；无期权可再谈——入职一年后有无绩效授予窗口、调薪节奏、绩效系数历史分布。", "橡鹿——无期权信号：")

# ---------- 四、长期路径 ----------
doc.add_page_break()
h1("四、长期路径对比（第3–10年）")
para("头三年存款打平，但两条路径从第3年开始分化：")
make_table([
    ["时间", "橡鹿路径", "中鹏路径"],
    ["第1–3年", "存款约30万，标签\u201c机器人结构工程师\u201d", "存款约32万，标签\u201c配电设备结构工程师\u201d"],
    ["第3年跳槽/调薪", "深圳机器人圈：25–35万年薪可达", "佛山制造业：15–18万，跳槽半径限于广佛电力设备圈"],
    ["第5–10年", "具身智能若起量，人力溢价持续上行", "电网投资周期稳定，个人带宽有限"],
])
para("另两个非金钱因素：其一，候选人的硕士方向、论文、专利全部是机器人本体——中鹏三年会让这些资产折旧；其二，佛山4人间宿舍 vs 深圳独立租房，也是25岁年轻人生活品质与独立性的隐性需求。")
para("机器人→电力的职业门永远开着，反过来这扇门基本是单向的——第一份工作的赛道标签，比眼前的稳定更值钱。", bold_prefix="核心逻辑：", color=RED)

# ---------- 五、建议 ----------
h1("五、结论与建议")
h2("5.1 总体建议")
para("首选橡鹿，但带着清醒的预期：头三年是\u201c少存一点钱买赛道\u201d，而不是\u201c多赚很多钱\u201d。", bold_prefix="")
h2("5.2 入职前必须问清的问题（橡鹿）")
bullet("深圳团队规模与负责人背景——是本体研发主力团队还是卫星分支？带教mentor是谁？")
bullet("定岗产品线：商用美膳狮还是海尔家用CR3？（前者现金流好，后者是公司战略赌注）")
bullet("绩效系数（0.8–1.5）的历史分布：多数人拿1.0还是1.2？月度考评KPI构成？")
bullet("薪资结构细节：社保公积金缴纳基数与比例；调薪节奏（机器人公司普遍每年10–20%涨幅）。")
bullet("期权：入职一年后是否有绩效授予窗口？台港澳架构下授予的是哪家主体权益？")
h2("5.3 入职前必须问清的问题（中鹏）")
bullet("学员制细节：培训期多长？历史淘汰率？考评标准？")
bullet("结业定岗部门——务必落到书面：智能成套/数据中心供电新产品线，还是传统变压器结构组？")
bullet("转正薪资能否书面明确，而非\u201c根据表现定\u201d？")
bullet("项目奖的考核口径与历史发放水平。")
h2("5.4 谈判策略")
para("拿着橡鹿的20.5万年包与中鹏谈一次：若中鹏愿意给到15k/月或书面确认定岗新产品线，天秤可回摆；若中鹏不愿加价，说明\u201c10–12k+学员制\u201d就是全部诚意，更无必要回头。")
h2("5.5 什么情况下选中鹏也合理")
para("若候选人家庭在佛山、父母强烈需要其在身边，或本人风险偏好很低，选中鹏不丢人——存款能力确实不差且稳定。但前提是把定岗部门谈死在纸面上，避免进入传统变压器结构组导致技能钝化。")

# ---------- 附：信息来源 ----------
h1("附：主要信息来源")
bullet("中鹏数电官网 gdzhongpeng.com；企查查工商信息")
bullet("佛山新闻网（2026-11）：中鹏数电智能制造产业园投产，读懂佛山正在下的千亿棋局")
bullet("CCTV4《中国新闻》（2026-10-30）：广东佛山抢抓\u201c六张网\u201d机遇 电力装备产业扩产出海")
bullet("橡鹿机器人官网 flygood.top；百度百科（北京/江苏公司词条）")
bullet("餐里眼研究院《中国商用AI炒菜机器人报告》（凤凰网转载）：橡鹿月出货量断层领先")
bullet("凤凰网（2026-12）：橡鹿机器人落户自贡建设西南总部")
bullet("候选人简历：冼家耀-求职简历-机械工程师.pdf（2026-12）")
p = doc.add_paragraph()
r = p.add_run("免责声明：本报告基于截至2026年12月的公开信息整理，供个人职业决策参考；不构成任何投资建议。")
r.font.size = Pt(9); r.font.color.rgb = GRAY
r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

doc.save(OUT)
print("SAVED:", OUT)
