# -*- coding: utf-8 -*-
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# 配色方案
WHITE = RGBColor(255, 255, 255)
DARK = RGBColor(33, 37, 41)
BLUE = RGBColor(0, 102, 179)
LIGHT_BLUE = RGBColor(220, 235, 250)
ACCENT = RGBColor(0, 153, 76)
GRAY = RGBColor(108, 117, 125)
LIGHT_GRAY = RGBColor(248, 249, 250)

def add_bg(slide, color=WHITE):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_shape(slide, left, top, width, height, fill_color, line_color=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    shape.shadow.inherit = False
    return shape

def add_text_box(slide, left, top, width, height, text, font_size=14, color=DARK, bold=False, alignment=PP_ALIGN.LEFT):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.alignment = alignment
    return txBox

def add_title_bar(slide, text, subtitle=''):
    bar = add_shape(slide, Inches(0), Inches(0), Inches(13.333), Inches(1.2), BLUE)
    add_text_box(slide, Inches(0.6), Inches(0.15), Inches(12), Inches(0.7), text, 32, WHITE, True, PP_ALIGN.LEFT)
    if subtitle:
        add_text_box(slide, Inches(0.6), Inches(0.75), Inches(12), Inches(0.4), subtitle, 16, RGBColor(200,220,240), False, PP_ALIGN.LEFT)

def add_bullet_list(slide, left, top, width, height, items, font_size=15, color=DARK):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = item
        p.font.size = Pt(font_size)
        p.font.color.rgb = color
        p.space_after = Pt(6)
        p.level = 0

# ==================== 封面 ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, WHITE)
add_shape(slide, Inches(0), Inches(0), Inches(13.333), Inches(7.5), BLUE)
add_shape(slide, Inches(0.5), Inches(0.5), Inches(12.333), Inches(6.5), WHITE)

add_text_box(slide, Inches(1), Inches(1.5), Inches(11.333), Inches(1.2),
    'CO2加氢制甲醇逆催化剂研究进展', 40, BLUE, True, PP_ALIGN.CENTER)
add_text_box(slide, Inches(1), Inches(3.0), Inches(11.333), Inches(0.8),
    '——五篇文献综述与实验方案探讨', 24, GRAY, False, PP_ALIGN.CENTER)

add_shape(slide, Inches(5.5), Inches(4.2), Inches(2.3), Inches(0.06), BLUE)
add_text_box(slide, Inches(1), Inches(4.6), Inches(11.333), Inches(0.5),
    '重点：草酸盐共沉淀法 | 共沉淀法 | 浸渍法', 18, DARK, False, PP_ALIGN.CENTER)
add_text_box(slide, Inches(1), Inches(5.8), Inches(11.333), Inches(0.5),
    '组会文献汇报', 16, GRAY, False, PP_ALIGN.CENTER)

# ==================== 目录 ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, '汇报目录')

items = [
    ('01', '五篇文献核心内容速览'),
    ('02', '制备方法对比：草酸盐共沉淀 vs 共沉淀 vs 浸渍'),
    ('03', '五篇文献共性分析'),
    ('04', '各文献独特创新点'),
    ('05', '实验方案建议'),
]
for i, (num, text) in enumerate(items):
    y = Inches(1.6 + i * 1.05)
    add_shape(slide, Inches(1), y, Inches(0.9), Inches(0.7), BLUE)
    add_text_box(slide, Inches(1), y + Inches(0.1), Inches(0.9), Inches(0.5), num, 24, WHITE, True, PP_ALIGN.CENTER)
    add_text_box(slide, Inches(2.2), y + Inches(0.12), Inches(10), Inches(0.5), text, 20, DARK, False)

# ==================== 文献1 ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, '文献1', 'Bai et al., Appl. Catal. B, 2025 — Cu-supported nano-ZrZnOx inverse catalyst')

# 左侧卡片
add_shape(slide, Inches(0.5), Inches(1.5), Inches(6), Inches(5.5), LIGHT_GRAY, RGBColor(220,220,220))
add_text_box(slide, Inches(0.8), Inches(1.6), Inches(5.5), Inches(0.4), '核心发现', 20, BLUE, True)
add_bullet_list(slide, Inches(0.8), Inches(2.1), Inches(5.5), Inches(4.5), [
    '• 还原时Zn、Zr迁移到Cu表面形成非晶ZnOx-ZrOx薄层',
    '• 薄层稳定Cu+活性位点，抑制Cu烧结',
    '• 200°C甲醇产率3.0 gMeOH/gcat/h，选择性>98%',
    '• 220°C下100h稳定性测试无失活',
    '• Zn/Zr=0.4为最优比例',
], 14)

# 右侧卡片
add_shape(slide, Inches(6.8), Inches(1.5), Inches(6), Inches(2.5), RGBColor(255,248,230), RGBColor(230,200,150))
add_text_box(slide, Inches(7.1), Inches(1.6), Inches(5.5), Inches(0.4), '制备方法：草酸盐共沉淀法', 18, RGBColor(180,120,0), True)
add_bullet_list(slide, Inches(7.1), Inches(2.1), Inches(5.5), Inches(1.8), [
    '• Cu/Zr/Zr硝酸盐溶于乙醇',
    '• 草酸乙醇溶液70°C沉淀',
    '• 老化2h → 350°C焙烧4h → 200°C还原4h',
], 13)

add_shape(slide, Inches(6.8), Inches(4.3), Inches(6), Inches(2.7), RGBColor(230,245,230), RGBColor(150,200,150))
add_text_box(slide, Inches(7.1), Inches(4.4), Inches(5.5), Inches(0.4), '创新点', 18, ACCENT, True)
add_bullet_list(slide, Inches(7.1), Inches(4.9), Inches(5.5), Inches(1.8), [
    '• 首次将三元ZrZnOx负载于Cu构建逆催化剂',
    '• 实现200°C低温高效甲醇合成',
], 14)

# ==================== 文献2 ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, '文献2', 'Wang et al., Appl. Surf. Sci., 2025 — Cu-ZrO2界面结构深入解析')

add_shape(slide, Inches(0.5), Inches(1.5), Inches(6), Inches(5.5), LIGHT_GRAY, RGBColor(220,220,220))
add_text_box(slide, Inches(0.8), Inches(1.6), Inches(5.5), Inches(0.4), '核心发现', 20, BLUE, True)
add_bullet_list(slide, Inches(0.8), Inches(2.1), Inches(5.5), Inches(4.5), [
    '• Cu2+在焙烧时占据ZrO2晶格位，形成Cu-O-Zr键',
    '• 还原后Cu迁移到表面形成纳米Cu颗粒',
    '• ZrO2表面Cu+是甲醇合成关键活性位',
    '• CO2在氧空位吸附形成碳酸盐中间体',
    '• H2在Cu0解离后溢流到界面加氢',
], 14)

add_shape(slide, Inches(6.8), Inches(1.5), Inches(6), Inches(2.5), RGBColor(255,248,230), RGBColor(230,200,150))
add_text_box(slide, Inches(7.1), Inches(1.6), Inches(5.5), Inches(0.4), '制备方法：共沉淀法(NaOH/KOH)', 18, RGBColor(180,120,0), True)
add_bullet_list(slide, Inches(7.1), Inches(2.1), Inches(5.5), Inches(1.8), [
    '• Cu/Zr硝酸盐溶于水，NaOH/KOH沉淀',
    '• pH=9-10，80°C老化，洗涤干燥焙烧还原',
], 13)

add_shape(slide, Inches(6.8), Inches(4.3), Inches(6), Inches(2.7), RGBColor(230,245,230), RGBColor(150,200,150))
add_text_box(slide, Inches(7.1), Inches(4.4), Inches(5.5), Inches(0.4), '创新点', 18, ACCENT, True)
add_bullet_list(slide, Inches(7.1), Inches(4.9), Inches(5.5), Inches(1.8), [
    '• 原位XAS+NAP-XPS揭示界面原子级演化',
    '• 阐明Cu占据Zr晶格位→还原迁移的机制',
], 14)

# ==================== 文献3 ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, '文献3', 'Chen et al., Chem. Eng. J., 2025 — 非破坏性疏水工程逆催化剂')

add_shape(slide, Inches(0.5), Inches(1.5), Inches(6), Inches(5.5), LIGHT_GRAY, RGBColor(220,220,220))
add_text_box(slide, Inches(0.8), Inches(1.6), Inches(5.5), Inches(0.4), '核心发现', 20, BLUE, True)
add_bullet_list(slide, Inches(0.8), Inches(2.1), Inches(5.5), Inches(4.5), [
    '• K+修饰调控Cu粒径至~5.2 nm最优',
    '• 适量K+增加氧空位，过量覆盖活性位',
    '• 疏水表面加速水脱附，保护Cu+不被氧化',
    '• 240°C STY达198.2 gMeOH/gcat/h',
    '• Cu-ZrO2体系该条件最佳性能之一',
], 14)

add_shape(slide, Inches(6.8), Inches(1.5), Inches(6), Inches(2.5), RGBColor(255,248,230), RGBColor(230,200,150))
add_text_box(slide, Inches(7.1), Inches(1.6), Inches(5.5), Inches(0.4), '制备方法：草酸盐共沉淀 + 浸渍', 18, RGBColor(180,120,0), True)
add_bullet_list(slide, Inches(7.1), Inches(2.1), Inches(5.5), Inches(1.8), [
    '• 先草酸盐共沉淀制备Cu-ZrO2载体',
    '• 再KNO3等体积浸渍引入K+',
], 13)

add_shape(slide, Inches(6.8), Inches(4.3), Inches(6), Inches(2.7), RGBColor(230,245,230), RGBColor(150,200,150))
add_text_box(slide, Inches(7.1), Inches(4.4), Inches(5.5), Inches(0.4), '创新点', 18, ACCENT, True)
add_bullet_list(slide, Inches(7.1), Inches(4.9), Inches(5.5), Inches(1.8), [
    '• 首次提出"非破坏性疏水工程"概念',
    '• 碱金属浸渍实现水管理提升稳定性',
], 14)

# ==================== 文献4 ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, '文献4', 'Li et al., Chem. Eng. J., 2025 — HKUST-1衍生ZnOx-Cu界面催化剂')

add_shape(slide, Inches(0.5), Inches(1.5), Inches(6), Inches(5.5), LIGHT_GRAY, RGBColor(220,220,220))
add_text_box(slide, Inches(0.8), Inches(1.6), Inches(5.5), Inches(0.4), '核心发现', 20, BLUE, True)
add_bullet_list(slide, Inches(0.8), Inches(2.1), Inches(5.5), Inches(4.5), [
    '• MOF前驱体实现Zn原子级分散，避免ZnO团聚',
    '• Cu-5Zn产率501.2 gMeOH/gCu/h，选择性94%',
    '• DFT：ZnOx-Cu界面稳定HCOO*和H3CO*',
    '• ZnOx向Cu电子转移增强CO2活化',
    '• 5wt% Zn为最优负载量',
], 14)

add_shape(slide, Inches(6.8), Inches(1.5), Inches(6), Inches(2.5), RGBColor(255,248,230), RGBColor(230,200,150))
add_text_box(slide, Inches(7.1), Inches(1.6), Inches(5.5), Inches(0.4), '制备方法：MOF辅助(类浸渍/离子交换)', 18, RGBColor(180,120,0), True)
add_bullet_list(slide, Inches(7.1), Inches(2.1), Inches(5.5), Inches(1.8), [
    '• HKUST-1浸泡Zn(NO3)2溶液离子交换',
    '• N2 500°C碳化 → 空气350°C除碳 → 还原',
], 13)

add_shape(slide, Inches(6.8), Inches(4.3), Inches(6), Inches(2.7), RGBColor(230,245,230), RGBColor(150,200,150))
add_text_box(slide, Inches(7.1), Inches(4.4), Inches(5.5), Inches(0.4), '创新点', 18, ACCENT, True)
add_bullet_list(slide, Inches(7.1), Inches(4.9), Inches(5.5), Inches(1.8), [
    '• MOF模板法实现ZnOx在Cu上原子级分散',
    '• 创新结合MOF化学与催化',
], 14)

# ==================== 文献5 ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, '文献5', 'Zhang et al., ACS Catal., 2025 — 氧空位在逆催化剂中的关键作用')

add_shape(slide, Inches(0.5), Inches(1.5), Inches(6), Inches(5.5), LIGHT_GRAY, RGBColor(220,220,220))
add_text_box(slide, Inches(0.8), Inches(1.6), Inches(5.5), Inches(0.4), '核心发现', 20, BLUE, True)
add_bullet_list(slide, Inches(0.8), Inches(2.1), Inches(5.5), Inches(4.5), [
    '• 氧空位是CO2吸附活化的关键位点',
    '• CO2在氧空位形成碳酸盐→迁移到界面加氢',
    '• 氧空位优先稳定甲醇路径而非RWGS',
    '• Zn:Zr=5:5时产率最高3.07 gMeOH/gcat/h',
    '• TPD+DFT验证氧空位-选择性构效关系',
], 14)

add_shape(slide, Inches(6.8), Inches(1.5), Inches(6), Inches(2.5), RGBColor(255,248,230), RGBColor(230,200,150))
add_text_box(slide, Inches(7.1), Inches(1.6), Inches(5.5), Inches(0.4), '制备方法：草酸盐共沉淀法', 18, RGBColor(180,120,0), True)
add_bullet_list(slide, Inches(7.1), Inches(2.1), Inches(5.5), Inches(1.8), [
    '• Cu/Zn/Zr前驱体溶于乙醇',
    '• 草酸乙醇沉淀 → 焙烧 → 还原',
], 13)

add_shape(slide, Inches(6.8), Inches(4.3), Inches(6), Inches(2.7), RGBColor(230,245,230), RGBColor(150,200,150))
add_text_box(slide, Inches(7.1), Inches(4.4), Inches(5.5), Inches(0.4), '创新点', 18, ACCENT, True)
add_bullet_list(slide, Inches(7.1), Inches(4.9), Inches(5.5), Inches(1.8), [
    '• 实验+DFT系统阐明氧空位关键机制',
    '• 建立氧空位-甲醇选择性构效关系',
], 14)

# ==================== 制备方法对比 ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, '制备方法对比', '草酸盐共沉淀法 vs 共沉淀法 vs 浸渍法')

# 三列卡片
methods = [
    ('草酸盐共沉淀法', RGBColor(0, 102, 179), [
        '文献：1, 3(载体), 5',
        '沉淀剂：草酸/乙醇',
        '溶剂：乙醇',
        '特点：颗粒均匀、多孔',
        '优势：多组分一步混合',
        '局限：工艺参数敏感',
    ]),
    ('共沉淀法', RGBColor(0, 153, 76), [
        '文献：2',
        '沉淀剂：NaOH/KOH',
        '溶剂：水',
        '特点：pH精确可控',
        '优势：廉价易得',
        '局限：Na+/K+残留风险',
    ]),
    ('浸渍法', RGBColor(204, 102, 0), [
        '文献：3(K+), 4(Zn2+)',
        '方式：等体积/离子交换',
        '载体：预制氧化物',
        '特点：操作简便',
        '优势：不破坏载体结构',
        '局限：高负载分散度下降',
    ]),
]

for i, (title, color, items) in enumerate(methods):
    x = Inches(0.5 + i * 4.2)
    add_shape(slide, x, Inches(1.5), Inches(3.9), Inches(5.5), LIGHT_GRAY, RGBColor(220,220,220))
    header = add_shape(slide, x, Inches(1.5), Inches(3.9), Inches(0.7), color)
    add_text_box(slide, x, Inches(1.55), Inches(3.9), Inches(0.6), title, 20, WHITE, True, PP_ALIGN.CENTER)
    add_bullet_list(slide, x + Inches(0.2), Inches(2.4), Inches(3.5), Inches(4.2), items, 14)

# ==================== 共性分析 ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, '五篇文献共性分析')

sections = [
    ('催化体系', [
        '• 均聚焦CO2加氢逆催化剂体系',
        '• Cu-氧化物界面为核心活性位',
        '• Cu+/Cu0协同：Cu0解离H2，Cu+活化CO2',
    ]),
    ('制备方法', [
        '• 草酸盐共沉淀法最常用(3篇)',
        '• 均涉及焙烧-还原后处理',
        '• 200-280°C, 3-5 MPa固定床评价',
    ]),
    ('表征手段', [
        '• XRD/TEM/XPS/TPR为标配',
        '• 原位光谱(XAS/NAP-XPS/DRIFTS)广泛使用',
        '• DFT计算揭示反应机理',
    ]),
    ('关键共识', [
        '• 小粒径Cu(<10nm)利于高活性',
        '• 氧空位对CO2活化至关重要',
        '• 适当氧化物比例是优化关键',
    ]),
]

for i, (title, items) in enumerate(sections):
    col = i % 2
    row = i // 2
    x = Inches(0.5 + col * 6.4)
    y = Inches(1.5 + row * 2.9)
    add_shape(slide, x, y, Inches(6.1), Inches(2.6), LIGHT_GRAY, RGBColor(220,220,220))
    add_shape(slide, x, y, Inches(6.1), Inches(0.55), BLUE)
    add_text_box(slide, x, y + Inches(0.05), Inches(6.1), Inches(0.45), title, 18, WHITE, True, PP_ALIGN.CENTER)
    add_bullet_list(slide, x + Inches(0.3), y + Inches(0.65), Inches(5.5), Inches(1.8), items, 13)

# ==================== 创新点对比表 ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, '各文献独特创新点对比')

# 表格
rows_data = [
    ['文献', '独特之处', '创新点', '方法'],
    ['1-Bai', '三元ZrZnOx负载于Cu', '首次Cu/ZrZnOx逆催化,200°C低温高效', '草酸盐共沉淀'],
    ['2-Wang', '原位光谱揭示界面', 'Cu占据Zr晶格位→迁移,Cu+来源机制', '共沉淀法'],
    ['3-Chen', '疏水工程解决水失活', 'K+非破坏性修饰,水脱附保护Cu+', '草酸盐+浸渍'],
    ['4-Li', 'MOF前驱体原子级分散', 'HKUST-1模板,Zn2+交换避免团聚', 'MOF辅助'],
    ['5-Zhang', '氧空位系统研究', '实验+DFT阐明氧空位构效关系', '草酸盐共沉淀'],
]

table = slide.shapes.add_table(len(rows_data), 4, Inches(0.5), Inches(1.5), Inches(12.3), Inches(5.0)).table

for i, row_data in enumerate(rows_data):
    for j, cell_text in enumerate(row_data):
        cell = table.cell(i, j)
        cell.text = cell_text
        p = cell.text_frame.paragraphs[0]
        p.font.size = Pt(14)
        if i == 0:
            p.font.bold = True
            p.font.color.rgb = WHITE
            cell.fill.solid()
            cell.fill.fore_color.rgb = BLUE
        else:
            p.font.color.rgb = DARK
            if i % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = LIGHT_GRAY
        p.alignment = PP_ALIGN.CENTER

table.columns[0].width = Inches(1.5)
table.columns[1].width = Inches(3.5)
table.columns[2].width = Inches(5.3)
table.columns[3].width = Inches(2.0)

# ==================== 实验方案1 ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, '实验方案1', '草酸盐共沉淀法制备Cu-ZrZnOx逆催化剂（复现文献1/5）')

add_shape(slide, Inches(0.5), Inches(1.5), Inches(12.3), Inches(5.5), LIGHT_GRAY, RGBColor(220,220,220))
add_text_box(slide, Inches(0.8), Inches(1.6), Inches(11.5), Inches(0.4), '目标：复现并优化三元Cu-ZrZnOx逆催化剂体系', 18, BLUE, True)

steps = [
    '① Cu(NO3)2、ZrO(NO3)2、Zn(NO3)2按Cu:Zr:Zn=1:x:y溶于无水乙醇',
    '② 草酸溶于乙醇作沉淀剂，70°C滴加沉淀',
    '③ 老化2h → 过滤洗涤 → 80°C干燥12h',
    '④ 350°C空气焙烧4h',
    '⑤ 200°C H2/Ar还原4h',
    '⑥ 固定床评价：200-240°C, 3 MPa, H2/CO2=3:1',
]
add_bullet_list(slide, Inches(0.8), Inches(2.2), Inches(11.5), Inches(4.5), steps, 16)

add_shape(slide, Inches(0.5), Inches(5.7), Inches(12.3), Inches(1.1), RGBColor(255,248,230), RGBColor(230,200,150))
add_text_box(slide, Inches(0.8), Inches(5.8), Inches(11.5), Inches(0.8),
    '关键变量：Zn/Zr比例(0.1-0.5)、沉淀温度、焙烧温度、还原条件', 15, RGBColor(150,100,0))

# ==================== 实验方案2 ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, '实验方案2', '共沉淀+浸渍法制备K+修饰Cu-ZrO2疏水催化剂（结合文献2/3）')

add_shape(slide, Inches(0.5), Inches(1.5), Inches(12.3), Inches(5.5), LIGHT_GRAY, RGBColor(220,220,220))
add_text_box(slide, Inches(0.8), Inches(1.6), Inches(11.5), Inches(0.4), '目标：制备疏水性Cu-ZrO2逆催化剂', 18, BLUE, True)

steps2 = [
    '① 共沉淀法制备Cu-ZrO2载体（NaOH沉淀, pH=10）',
    '② 充分洗涤去除Na+残留',
    '③ KNO3溶液等体积浸渍（K/Cu=0.01-0.05）',
    '④ 干燥 → 焙烧 → 还原',
    '⑤ 探究K+含量对疏水性和催化性能的影响',
]
add_bullet_list(slide, Inches(0.8), Inches(2.2), Inches(11.5), Inches(4.5), steps2, 16)

add_shape(slide, Inches(0.5), Inches(5.7), Inches(12.3), Inches(1.1), RGBColor(255,248,230), RGBColor(230,200,150))
add_text_box(slide, Inches(0.8), Inches(5.8), Inches(11.5), Inches(0.8),
    '关键变量：K+负载量、洗涤程度、接触角测量、水脱附速率', 15, RGBColor(150,100,0))

# ==================== 实验方案3 ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_title_bar(slide, '实验方案3', 'MOF前驱体策略制备ZnOx-Cu界面催化剂（借鉴文献4）')

add_shape(slide, Inches(0.5), Inches(1.5), Inches(12.3), Inches(5.5), LIGHT_GRAY, RGBColor(220,220,220))
add_text_box(slide, Inches(0.8), Inches(1.6), Inches(11.5), Inches(0.4), '目标：探索MOF模板法对比传统方法的优势', 18, BLUE, True)

steps3 = [
    '① 合成HKUST-1前驱体',
    '② 浸泡于Zn(NO3)2溶液（不同浓度），Zn2+离子交换',
    '③ N2气氛500°C碳化 → 空气350°C除碳',
    '④ H2/Ar还原',
    '⑤ 对比传统浸渍法，评估界面分散度差异',
]
add_bullet_list(slide, Inches(0.8), Inches(2.2), Inches(11.5), Inches(4.5), steps3, 16)

add_shape(slide, Inches(0.5), Inches(5.7), Inches(12.3), Inches(1.1), RGBColor(255,248,230), RGBColor(230,200,150))
add_text_box(slide, Inches(0.8), Inches(5.8), Inches(11.5), Inches(0.8),
    '关键变量：Zn2+浸泡浓度、碳化温度、MOF结构完整性', 15, RGBColor(150,100,0))

# ==================== 总结 ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_shape(slide, Inches(0), Inches(0), Inches(13.333), Inches(7.5), BLUE)
add_shape(slide, Inches(0.5), Inches(0.5), Inches(12.333), Inches(6.5), WHITE)

add_text_box(slide, Inches(1), Inches(1.2), Inches(11.333), Inches(0.8), '总结与展望', 36, BLUE, True, PP_ALIGN.CENTER)
add_shape(slide, Inches(5.5), Inches(2.1), Inches(2.3), Inches(0.06), BLUE)

conclusions = [
    '1. 逆催化剂（Cu-氧化物界面）是CO2加氢制甲醇的前沿方向',
    '2. 草酸盐共沉淀法是最成熟、最常用的制备手段',
    '3. 氧空位和Cu+活性位是催化性能的核心要素',
    '4. 浸渍法可作为辅助手段引入助剂（K+疏水、Zn分散等）',
    '5. MOF前驱体策略为界面调控提供新思路',
    '',
    '下一步：基于三种制备方法，系统优化Cu-ZrZnOx逆催化剂体系',
]
add_bullet_list(slide, Inches(1.5), Inches(2.5), Inches(10.3), Inches(4), conclusions, 17)

add_text_box(slide, Inches(1), Inches(6.0), Inches(11.333), Inches(0.5), '谢谢！欢迎讨论', 24, GRAY, False, PP_ALIGN.CENTER)

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'CO2加氢文献汇报_新版.pptx')
prs.save(output_path)
print('PPT已保存：' + output_path)
