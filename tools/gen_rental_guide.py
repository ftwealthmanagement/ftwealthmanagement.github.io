# -*- coding: utf-8 -*-
"""生成深圳南山租房指南 Word 文档（桌面）"""
import sys, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="ignore")
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

OUT = r"C:\Users\donaldzhang\Desktop\深圳南山租房指南-橡鹿offer入职版.docx"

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

def numbered(t, bold_head=None):
    p = doc.add_paragraph(style="List Number")
    if bold_head:
        r = p.add_run(bold_head); r.bold = True
        r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
    r = p.add_run(t)
    r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
    return p

def make_table(rows, note=None):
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
            if i == 0:
                r.bold = True
    for j in range(len(rows[0])):
        if j > 0:
            for i in range(len(rows)):
                t.cell(i, j).paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    if note:
        p = doc.add_paragraph()
        r = p.add_run(note)
        r.font.size = Pt(9); r.font.color.rgb = GRAY
        r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
    return t

# ---------- 封面 ----------
for _ in range(6):
    doc.add_paragraph()
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("深圳南山租房指南")
r.font.size = Pt(28); r.bold = True; r.font.color.rgb = NAVY
r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("橡鹿机器人 Offer 入职实操版")
r.font.size = Pt(16); r.font.color.rgb = GRAY
r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("适用：南山区工作 · 月到手约12,500–13,000元 · 房租预算2,000–3,500元")
r.font.size = Pt(12); r.font.color.rgb = GRAY
r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("2026年12月")
r.font.size = Pt(11); r.font.color.rgb = GRAY
r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
doc.add_page_break()

# ---------- 一、核心策略 ----------
h1("一、核心策略：先短租，再长约")
para("入职的第一个月不要直接签年约。橡鹿的深圳分公司2025年7月才注册，属于新组建团队——办公场地、通勤路线、加班节奏、团队稳定性都需要实地验证。")
numbered("自如/品牌公寓的可月付短租房（押一付一），先住一个月；", "第一步：")
numbered("问清HR公司具体办公地址/最近的地铁站；沿地铁线倒推住处；", "第二步：")
numbered("晚高峰实地通勤两次、周中周末各看一次意向房源；", "第三步：")
numbered("确认通勤与预算后再签一年期合同。", "第四步：")
para("短租多花的几百块，买的是\u201c不签错地方\u201d的保险。", bold_prefix="一句话：", color=RED)

# ---------- 二、预算 ----------
h1("二、预算锚定")
make_table([
    ["项目", "金额（月）", "说明"],
    ["到手收入", "约12,500–13,000元", "月基本12,800+绩效3,200（系数1.0），扣五险一金及个税后"],
    ["建议房租", "2,000–3,500元", "到手的一到三成；优先控制在2,500以内"],
    ["生活+杂项", "约2,500元", "吃饭、通勤、社交"],
    ["月可存", "约7,000元", "含公积金账户额外沉淀"],
])
para("注：深圳支持无房职工按月提取公积金支付房租（入职第一个月即去办理，可覆盖房租的一小半），实际现金支出可进一步压缩。")

# ---------- 三、区域选择 ----------
doc.add_page_break()
h1("三、按预算选区域（2026年行情）")
make_table([
    ["方案", "区域", "参考价格（月）", "通勤", "适合"],
    ["省钱优先", "西丽 / 大学城（5/7/13号线）", "合租单间1,400–2,300；整租一居2,800–4,000", "到科技园地铁30–40分钟", "想多存钱"],
    ["性价比之选", "桃源村 / 龙井 / 茶光（7号线）", "合租1,800–2,500", "25–35分钟", "平衡型"],
    ["城中村单间", "南头古城 / 白芒 / 留仙洞周边", "一室一厅1,900–2,500", "视位置而定", "最省，需实地验货"],
    ["通勤优先", "科技园 / 科苑 / 深大周边（1号线）", "合租2,200–3,600；整租一居4,500–7,000", "步行或一两站", "加班多、晚归频繁"],
    ["不推荐", "后海 / 深圳湾 / 海上世界", "整租一居5,000起", "—", "超预算，溢价在景观不在通勤"],
], note="数据来源：58同城2026年南山/科技园租金走势、深圳各区租金参考表。")
para("推荐方案：西丽或桃源村合租（7号线沿线）。理由：①橡鹿的岗位大概率在南山写字楼集群（科技园/留仙洞一带），13号线已通至留仙洞—高新中—深大南，西丽出发通勤顺畅；②西丽是南山租金最低的商圈（一室均价约1,900–2,000元起），比科技园周边直接省30–40%。", bold_prefix="推荐：")
para("先问HR办公地在哪个地铁站附近，再沿地铁线倒推住处——这是最重要的一步。", bold_prefix="行动项：", color=RED)

# ---------- 四、找房渠道 ----------
h1("四、找房渠道与顺序")
bullet("贝壳/链家、自如——房源真实度最高，合租整租都有；自如可月付，适合过渡。", "第一优先：")
bullet("58同城/安居客个人房源——价格低但钓鱼盘多，明显低于片区行情的直接跳过。", "第二梯队：")
bullet("豆瓣深圳租房小组、小红书转租帖——偶尔有捡漏，但转租需当面核验原合同。", "捡漏渠道：")
bullet("街边中介门店——本地门店对城中村房源最熟，但注意佣金谈价。", "城中村专用：")

# ---------- 五、避坑清单 ----------
doc.add_page_break()
h1("五、看房避坑清单（深圳特色）")
numbered("城中村和部分公寓是商水商电（电约1.5元/度 vs 民电0.7元），夏天空调一个月能差300块——问清电价再签。", "水电性质：")
numbered("要求二房东出示原房东委托书或租赁合同；无凭证的不签。", "二房东风险：")
numbered("深圳常见押二付一，尽量谈到押一付一；押金条留好。", "押金谈判：")
numbered("拍照留存房屋和家电状况（带时间水印），避免退押金扯皮。", "入住留证：")
numbered("提前退租的违约金比例、转租是否收手续费、家电维修责任归属。", "合同三查：")
numbered("看房时间选晚高峰，实地坐一次回程地铁——1号线/13号线早晚高峰的拥挤程度决定每天的生活质量。", "通勤实测：")
numbered("低价钓鱼盘（挂低价吸引看房再推贵的）、看房先收费的、要求年付房租的——一律远离。", "远离三类盘：")

# ---------- 六、制度性省钱 ----------
h1("六、两个制度性省钱安排")
h2("6.1 公积金提取付房租")
para("深圳无房职工可按月提取公积金支付房租，额度不低。入职第一个月、公积金账户正常缴存后即去\u201c粤省事\u201d或i深圳App线上办理——按12,800元基本工资的缴存基数，每月可提取的额度能覆盖房租的一小半。这笔钱不办就等于白放着。")
h2("6.2 应届生/人才补贴")
para("深圳对应届新市民与青年人才有租房补贴类政策（各区口径不同），南山区另有人才安居相关政策。入职时让HR给一份指引清单，符合条件就申请；也可关注\u201c深圳人社\u201d公众号的申报窗口。")

# ---------- 七、行动时间表 ----------
h1("七、入职前后的行动时间表")
make_table([
    ["时间", "行动"],
    ["入职前1个月", "线上锁定2–3个候选区域；预约入职第一周的短租房（可月付）"],
    ["入职第1周", "办入职手续；问HR办公具体地址与地铁站；短租入住"],
    ["第1–2周", "晚高峰实测通勤；周中+周末各看一轮意向房源"],
    ["第3–4周", "确定长租房：核验房东资质、谈押金、签一年期合同"],
    ["第2个月起", "办理公积金提取付房租；申请人才租房补贴（如符合条件）"],
])

# ---------- 八、总结 ----------
h1("八、一句话总结")
para("先短租一个月 → 问清公司办公地铁站 → 沿7/13号线在西丽—桃源村找合租（2,000–2,500元）→ 入职即办公积金提租。每月租房净支出可压到1,500元上下，深圳的\u201c赛道溢价\u201d成本就被压到了最低。")

# ---------- 附 ----------
h1("附：信息来源")
bullet("58同城：2026年深圳南山/科技园租金走势与商圈租金排行")
bullet("深圳各区租金参考表（南山/科技园/西丽等分区域一居/两居/合租价格）")
bullet("深圳租房市场公开避坑指南（商水商电、押金、二房东等常见问题）")
bullet("深圳住房公积金管理中心：无房职工租房提取政策")
p = doc.add_paragraph()
r = p.add_run("注：本指南基于2026年12月的公开市场信息整理，租金随季节与房源波动，签约前请以实地行情为准；仅供个人参考，不构成任何建议。")
r.font.size = Pt(9); r.font.color.rgb = GRAY
r.font.name = "Calibri"; r._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

doc.save(OUT)
print("SAVED:", OUT)
