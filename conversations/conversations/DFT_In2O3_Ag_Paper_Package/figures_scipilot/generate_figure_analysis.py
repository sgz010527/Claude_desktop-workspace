# -*- coding: utf-8 -*-
"""
生成图表分析Word文档（含图片）
分析DFT计算论文中的12张图
"""

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import os

# 图表信息
figures = [
    {
        "编号": "Fig01",
        "中文名": "催化剂结构示意图",
        "英文缩写": "",
        "原文件名": "Fig1_catalyst_structure.pdf",
        "新文件名": "Fig01_催化剂结构示意图.pdf",
        "图片文件": "Fig1_catalyst_structure.png",
        "内容分析": "展示了Ag掺杂In₂O₃催化剂的晶体结构模型。包括In₂O₃基体的晶格结构、Ag₄团簇在In₂O₃(110)表面的吸附位点，以及优化后的几何构型。通过该图可以直观观察Ag原子与In₂O₃表面的相互作用方式和界面结构特征。",
        "关键信息": "In₂O₃(110)表面、Ag₄团簇、吸附位点、界面结构"
    },
    {
        "编号": "Fig02",
        "中文名": "吸附构型图",
        "英文缩写": "",
        "原文件名": "Fig2_adsorption_configs.pdf",
        "新文件名": "Fig02_吸附构型图.pdf",
        "图片文件": "Fig2_adsorption_configs.png",
        "内容分析": "展示了CO₂分子在不同催化剂表面上的各种吸附构型。包括CO₂在纯In₂O₃表面和Ag掺杂In₂O₃表面的不同吸附模式（线性、弯曲、解离等），以及对应的吸附几何参数（键长、键角）。该图揭示了Ag掺杂对CO₂吸附行为的调控作用。",
        "关键信息": "CO₂吸附构型、吸附模式、键长键角、几何参数"
    },
    {
        "编号": "Fig03",
        "中文名": "吸附能柱状图",
        "英文缩写": "",
        "原文件名": "Fig3_adsorption_energy.pdf",
        "新文件名": "Fig03_吸附能柱状图.pdf",
        "图片文件": "Fig3_adsorption_energy.png",
        "内容分析": "以柱状图形式对比了CO₂在不同催化剂表面的吸附能大小。吸附能计算公式为Eads = E(surface+adsorbate) - E(surface) - E(adsorbate)。负值表示放热吸附过程，绝对值越大表示吸附越强。该图直观展示了Ag掺杂对CO₂吸附能力的增强效果。",
        "关键信息": "吸附能(Eads)、纯In₂O₃、Ag/In₂O₃、对比分析"
    },
    {
        "编号": "Fig04",
        "中文名": "反应能量剖面图",
        "英文缩写": "",
        "原文件名": "Fig4_energy_profile.pdf",
        "新文件名": "Fig04_反应能量剖面图.pdf",
        "图片文件": "Fig4_energy_profile.png",
        "内容分析": "展示了CO₂分解反应的完整能量剖面。包括反应物、中间体、过渡态和产物的相对能量，以及各基元反应步骤的活化能(Ea)和反应能(ΔE)。该图揭示了反应的速率决定步骤和热力学驱动力，是评估催化性能的核心图表。",
        "关键信息": "能量剖面、活化能(Ea)、反应能(ΔE)、速率决定步骤"
    },
    {
        "编号": "Fig05",
        "中文名": "过渡态结构图",
        "英文缩写": "TS",
        "原文件名": "Fig5_transition_state.pdf",
        "新文件名": "Fig05_过渡态结构图(TS).pdf",
        "图片文件": "Fig5_transition_state.png",
        "内容分析": "展示了CO₂分解反应中各过渡态的几何结构。通过CI-NEB方法搜索得到的过渡态构型，标注了关键的断裂/形成化学键及其长度。过渡态的结构特征解释了反应的能垒来源，为理解催化机理提供了微观结构信息。",
        "关键信息": "过渡态(TS)、CI-NEB方法、键断裂/形成、反应机理"
    },
    {
        "编号": "Fig06",
        "中文名": "态密度图",
        "英文缩写": "DOS",
        "原文件名": "Fig6_dos.pdf",
        "新文件名": "Fig06_态密度图(DOS).pdf",
        "图片文件": "Fig6_dos.png",
        "内容分析": "展示了催化剂体系的电子态密度分布。包括总态密度(TDOS)和分波态密度(PDOS)，分析了In、Ag、O、C等原子的轨道贡献。DOS图揭示了费米能级附近的电子结构特征，以及Ag掺杂对In₂O₃电子结构的调控作用。",
        "关键信息": "态密度(DOS)、TDOS、PDOS、费米能级、电子结构"
    },
    {
        "编号": "Fig07",
        "中文名": "差分电荷密度图",
        "英文缩写": "",
        "原文件名": "Fig7_charge_density.pdf",
        "新文件名": "Fig07_差分电荷密度图.pdf",
        "图片文件": "Fig7_charge_density.png",
        "内容分析": "展示了CO₂吸附前后的差分电荷密度分布。差分电荷密度Δρ = ρ(体系) - ρ(表面) - ρ(吸附质)，正值区域表示电子积累，负值区域表示电子消耗。该图直观展示了电荷转移方向和程度，揭示了CO₂活化的电子机制。",
        "关键信息": "差分电荷密度(Δρ)、电荷转移、电子积累/消耗、活化机制"
    },
    {
        "编号": "Fig08",
        "中文名": "催化剂性能对比图",
        "英文缩写": "",
        "原文件名": "Fig8_comparison.pdf",
        "新文件名": "Fig08_催化剂性能对比图.pdf",
        "图片文件": "Fig8_comparison.png",
        "内容分析": "综合对比了不同催化剂体系的CO₂分解催化性能。包括吸附能、活化能、反应能等关键参数的对比，以及不同Ag负载量或掺杂方式对催化性能的影响。该图从多个维度评估了催化剂的优劣，为催化剂设计提供参考。",
        "关键信息": "性能对比、吸附能、活化能、催化活性"
    },
    {
        "编号": "Fig09",
        "中文名": "COHP分析图",
        "英文缩写": "COHP",
        "原文件名": "Fig9_cohp.pdf",
        "新文件名": "Fig09_COHP分析图.pdf",
        "图片文件": "Fig9_cohp.png",
        "内容分析": "展示了晶体轨道哈密顿布居(COHP)分析结果。COHP分析用于评估化学键的强度和成键/反键特征。该图展示了关键化学键（如C-O、Ag-O、In-O等）的COHP曲线，揭示了不同能量区间内的成键和反键贡献，为理解催化活性的电子起源提供依据。",
        "关键信息": "COHP、成键/反键、化学键强度、电子结构"
    },
    {
        "编号": "Fig10",
        "中文名": "收敛性测试图",
        "英文缩写": "",
        "原文件名": "Fig10_convergence.pdf",
        "新文件名": "Fig10_收敛性测试图.pdf",
        "图片文件": "Fig10_convergence.png",
        "内容分析": "展示了DFT计算参数的收敛性测试结果。包括截断能(cutoff energy)和k点网格的收敛性测试，确保计算参数设置合理。该图验证了计算结果的可靠性，表明所选参数能够保证足够的计算精度。",
        "关键信息": "收敛性测试、截断能、k点网格、计算精度"
    },
    {
        "编号": "Fig11",
        "中文名": "温度影响图",
        "英文缩写": "",
        "原文件名": "Fig11_temperature.pdf",
        "新文件名": "Fig11_温度影响图.pdf",
        "图片文件": "Fig11_temperature.png",
        "内容分析": "展示了温度对CO₂分解反应的影响。基于DFT计算数据，通过热力学分析（如Gibbs自由能计算）评估不同温度下的反应可行性和选择性。该图将DFT结果与实际反应条件相关联，为实验条件优化提供理论指导。",
        "关键信息": "温度效应、Gibbs自由能、热力学分析、反应条件"
    },
    {
        "编号": "Fig12",
        "中文名": "d带中心图",
        "英文缩写": "",
        "原文件名": "Fig12_dband.pdf",
        "新文件名": "Fig12_d带中心图.pdf",
        "图片文件": "Fig12_dband.png",
        "内容分析": "展示了催化剂的d带中心(εd)分析结果。根据d带理论，d带中心位置与催化活性密切相关。该图分析了Ag掺杂前后In₂O₃体系的d带中心变化，建立了d带中心与CO₂吸附/活化性能之间的关联，为催化剂设计提供电子结构描述符。",
        "关键信息": "d带中心(εd)、d带理论、催化活性描述符、电子结构"
    }
]

# 获取脚本所在目录
script_dir = os.path.dirname(os.path.abspath(__file__))

# 创建Word文档
doc = Document()

# 设置文档样式
style = doc.styles['Normal']
font = style.font
font.name = '宋体'
font.size = Pt(12)

# 标题
title = doc.add_heading('DFT计算论文图表分析报告', level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# 副标题
subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = subtitle.add_run('Ag掺杂In₂O₃催化CO₂分解 - 12张图表详细分析')
run.font.size = Pt(14)
run.font.color.rgb = RGBColor(100, 100, 100)

doc.add_paragraph()

# 摘要
doc.add_heading('摘要', level=1)
summary = doc.add_paragraph()
summary.add_run('本报告对Ag掺杂In₂O₃催化CO₂分解DFT计算论文中的12张图表进行详细分析。')
summary.add_run('图表涵盖催化剂结构、吸附性能、反应机理、电子结构等多个维度，')
summary.add_run('系统展示了DFT计算在催化研究中的应用。')
summary.add_run('\n\n关键词：DFT、In₂O₃、Ag掺杂、CO₂分解、催化机理')

doc.add_page_break()

# 图表目录
doc.add_heading('图表目录', level=1)

# 创建目录表格
toc_table = doc.add_table(rows=len(figures)+1, cols=3)
toc_table.style = 'Light Grid Accent 1'
toc_table.alignment = WD_TABLE_ALIGNMENT.CENTER

# 表头
hdr_cells = toc_table.rows[0].cells
hdr_cells[0].text = '编号'
hdr_cells[1].text = '图表名称'
hdr_cells[2].text = '原文件名'

for i, fig in enumerate(figures):
    row_cells = toc_table.rows[i+1].cells
    row_cells[0].text = fig['编号']
    row_cells[1].text = fig['中文名']
    row_cells[2].text = fig['原文件名']

doc.add_page_break()

# 详细分析（每页一张图）
doc.add_heading('图表详细分析', level=1)

for i, fig in enumerate(figures):
    # 图表标题
    heading = doc.add_heading(f'{fig["编号"]} - {fig["中文名"]}', level=2)

    # 插入图片
    img_path = os.path.join(script_dir, fig['图片文件'])
    if os.path.exists(img_path):
        # 添加图片，宽度设置为14cm，保持比例
        doc.add_picture(img_path, width=Cm(14))
        # 图片居中
        last_paragraph = doc.paragraphs[-1]
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_paragraph()

    # 文件信息
    info_para = doc.add_paragraph()
    info_para.add_run('文件信息').bold = True
    doc.add_paragraph(f'• 原文件名：{fig["原文件名"]}')
    doc.add_paragraph(f'• 新文件名：{fig["新文件名"]}')
    if fig['英文缩写']:
        doc.add_paragraph(f'• 英文缩写：{fig["英文缩写"]}')

    doc.add_paragraph()

    # 内容分析
    analysis_para = doc.add_paragraph()
    analysis_para.add_run('内容分析').bold = True
    doc.add_paragraph(fig['内容分析'])

    doc.add_paragraph()

    # 关键信息
    key_para = doc.add_paragraph()
    key_para.add_run('关键信息').bold = True
    doc.add_paragraph(fig['关键信息'])

    if i < len(figures) - 1:
        doc.add_page_break()

# 保存文档
output_path = os.path.join(script_dir, '图表分析报告.docx')
doc.save(output_path)
print(f"Word文档已生成：{output_path}")
