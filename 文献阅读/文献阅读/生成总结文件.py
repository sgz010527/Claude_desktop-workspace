# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

doc = Document()

# 设置默认字体
style = doc.styles['Normal']
font = style.font
font.name = '宋体'
font.size = Pt(12)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')

# ===== 封面 =====
for _ in range(6):
    doc.add_paragraph('')

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run('CO2加氢制甲醇反相催化剂文献综述')
run.font.size = Pt(26)
run.font.bold = True
run.font.color.rgb = RGBColor(0, 51, 102)

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = subtitle.add_run('——草酸盐法、共沉淀法与浸渍法的比较研究')
run.font.size = Pt(16)
run.font.color.rgb = RGBColor(100, 100, 100)

doc.add_paragraph('')
info = doc.add_paragraph()
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = info.add_run('组会文献汇报\n2026年6月')
run.font.size = Pt(14)

doc.add_page_break()

# ===== 目录 =====
h = doc.add_heading('目  录', level=1)
h.alignment = WD_ALIGN_PARAGRAPH.CENTER

toc_items = [
    '一、五篇文献逐篇精读总结',
    '    1.1 文献一：Cu-ZrO2反相催化剂界面结构研究（草酸盐法）',
    '    1.2 文献二：Cu/ZrZnOx低温反相催化剂（共沉淀法）',
    '    1.3 文献三：HKUST-1衍生ZnOx-Cu催化剂（MOF衍生法）',
    '    1.4 文献四：氧空位在反相催化剂中的关键作用（草酸盐法）',
    '    1.5 文献五：反相催化剂的非破坏性疏水工程（浸渍法）',
    '二、五篇文献共性分析',
    '三、五篇文献独特之处',
    '四、五篇文献创新点汇总',
    '五、三种制备方法比较',
    '六、实验方案建议',
]
for item in toc_items:
    p = doc.add_paragraph(item)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.space_before = Pt(2)

doc.add_page_break()

# ===== 第一部分：五篇文献逐篇精读总结 =====
doc.add_heading('一、五篇文献逐篇精读总结', level=1)

# --- 文献一 ---
doc.add_heading('1.1 文献一：Cu-ZrO2反相催化剂界面结构研究', level=2)

doc.add_heading('基本信息', level=3)
p = doc.add_paragraph()
p.add_run('标题：').bold = True
p.add_run('Insights into the interfacial structure of Cu-ZrO2 catalysts for methanol synthesis from CO2 hydrogenation - Effects of Cu-supported nano-ZrO2 inverse interface')
p = doc.add_paragraph()
p.add_run('期刊：').bold = True
p.add_run('ACS Catalysis, 2024, 14, 11078-11089')
p = doc.add_paragraph()
p.add_run('通讯作者：').bold = True
p.add_run('Tao Zhang, Xin Zhang')
p = doc.add_paragraph()
p.add_run('DOI：').bold = True
p.add_run('10.1021/acscatal.4c02855')

doc.add_heading('研究背景与目的', level=3)
doc.add_paragraph('Cu/ZrO2催化剂是CO2加氢制甲醇的重要体系，但界面结构与催化性能之间的构效关系尚不清楚。本文旨在通过草酸盐辅助法制备具有不同界面结构的Cu-ZrO2催化剂，深入揭示Cu负载纳米ZrO2反相界面对催化性能的影响机制。')

doc.add_heading('制备方法', level=3)
doc.add_paragraph('采用草酸盐辅助凝胶共沉淀法（oxalate-gel co-precipitation method）。以Cu(NO3)2·3H2O和ZrO(NO3)2·xH2O为金属前驱体，草酸（H2C2O4）为沉淀剂，在乙醇-水混合溶剂中进行共沉淀。通过调节Cu/Zr比例（1:1, 2:1, 3:1, 4:1）制备系列催化剂。沉淀物经陈化、洗涤、干燥后，在空气中350°C焙烧4h，再在H2/Ar气氛中250°C还原2h得到最终催化剂。')

doc.add_heading('关键表征结果', level=3)
doc.add_paragraph('（1）XRD：所有催化剂均显示Cu和t-ZrO2相，Cu/Zr比例增加时Cu衍射峰增强，t-ZrO2峰减弱。')
doc.add_paragraph('（2）TEM/HRTEM：确认了Cu纳米颗粒负载ZrO2的反相结构，观察到Cu(111)与t-ZrO2(101)的清晰界面。')
doc.add_paragraph('（3）XPS：Cu0/Cu+比例随Cu/Zr比例变化，Cu+物种与界面氧空位相关。')
doc.add_paragraph('（4）CO2-TPD：催化剂表面存在弱碱性位和强碱性位，Cu2Zr1样品具有最多的中等强度碱性位。')
doc.add_paragraph('（5）H2-TPR：还原峰位置和强度与Cu-ZrO2相互作用强度有关。')

doc.add_heading('催化性能', level=3)
doc.add_paragraph('在240°C、3 MPa、H2/CO2=3:1、GHSV=9000 mL·g-1·h-1条件下评价。Cu2Zr1催化剂表现最优：CO2转化率约12%，甲醇选择性约78%，甲醇时空产率约286 g·kgcat-1·h-1。适度的Cu-ZrO2界面面积和合适的Cu+/Cu0比例是高性能的关键。')

doc.add_heading('核心结论', level=3)
doc.add_paragraph('（1）成功制备了Cu负载纳米ZrO2的反相结构催化剂。')
doc.add_paragraph('（2）Cu-ZrO2界面是CO2吸附和活化的关键活性位点。')
doc.add_paragraph('（3）Cu2Zr1催化剂具有最优的界面结构和Cu+/Cu0比例，表现出最佳催化性能。')
doc.add_paragraph('（4）提出了界面处CO2吸附、活化、加氢生成甲醇的反应机理。')

doc.add_page_break()

# --- 文献二 ---
doc.add_heading('1.2 文献二：Cu/ZrZnOx低温反相催化剂', level=2)

doc.add_heading('基本信息', level=3)
p = doc.add_paragraph()
p.add_run('标题：').bold = True
p.add_run('Cu-supported nano-ZrZnOx as a highly active inverse catalyst for low temperature methanol synthesis from CO2 hydrogenation')
p = doc.add_paragraph()
p.add_run('期刊：').bold = True
p.add_run('Fuel, 2024, 371, 131919')
p = doc.add_paragraph()
p.add_run('通讯作者：').bold = True
p.add_run('Tao Zhang, Xin Zhang')
p = doc.add_paragraph()
p.add_run('DOI：').bold = True
p.add_run('10.1016/j.fuel.2024.131919')

doc.add_heading('研究背景与目的', level=3)
doc.add_paragraph('传统Cu/ZnO/Al2O3催化剂需要较高反应温度（250-280°C），而热力学平衡在低温下更有利。本文旨在开发能够在低温（≤220°C）下高效催化CO2加氢制甲醇的反相催化剂，通过引入Zn组分调控Cu-ZrO2界面性质。')

doc.add_heading('制备方法', level=3)
doc.add_paragraph('采用共沉淀法（co-precipitation method）。以Cu(NO3)2·3H2O、ZrO(NO3)2·xH2O和Zn(NO3)2·6H2O为金属前驱体，Na2CO3为沉淀剂，在70°C、pH=7.0条件下进行共沉淀。沉淀物经老化、洗涤、干燥后，在350°C焙烧4h，再在H2/Ar中250°C还原2h。通过调节Zr/Zn比例（4:1, 2:1, 1:1, 1:2）优化催化剂组成。')

doc.add_heading('关键表征结果', level=3)
doc.add_paragraph('（1）XRD：Cu/ZrZnOx催化剂中观察到Cu、t-ZrO2和ZnO相，Zn的引入抑制了ZrO2晶粒生长。')
doc.add_paragraph('（2）TEM：确认了Cu纳米颗粒负载在ZrZnOx混合氧化物载体上的反相结构。')
doc.add_paragraph('（3）XPS：Zn的引入改变了Cu的电子状态，Cu+含量增加。')
doc.add_paragraph('（4）CO2-TPD：Zn的引入显著增加了CO2吸附量，特别是中等强度碱性位。')
doc.add_paragraph('（5）原位DRIFTS：揭示了反应中间物种，包括甲酸盐、甲氧基等。')

doc.add_heading('催化性能', level=3)
doc.add_paragraph('在220°C、3 MPa、H2/CO2=3:1、GHSV=3600 mL·g-1·h-1条件下，Cu/ZrZnOx-2:1催化剂表现最优：CO2转化率约8.5%，甲醇选择性约85%，甲醇时空产率约198 g·kgcat-1·h-1。与Cu/ZrO2相比，Cu/ZrZnOx在220°C下的甲醇产率提高了约2.5倍。')

doc.add_heading('核心结论', level=3)
doc.add_paragraph('（1）Zn的引入有效调控了Cu-ZrO2界面性质，增加了活性位点数量。')
doc.add_paragraph('（2）Cu/ZrZnOx反相催化剂在低温下表现出优异的甲醇合成活性。')
doc.add_paragraph('（3）ZrZnOx混合载体的强CO2吸附能力和丰富的氧空位是低温高活性的关键。')
doc.add_paragraph('（4）提出了低温下CO2加氢制甲醇的双功能催化机制。')

doc.add_page_break()

# --- 文献三 ---
doc.add_heading('1.3 文献三：HKUST-1衍生ZnOx-Cu催化剂', level=2)

doc.add_heading('基本信息', level=3)
p = doc.add_paragraph()
p.add_run('标题：').bold = True
p.add_run('Optimizing CO2 hydrogenation to methanol by enriching ZnOx-Cu interfacial sites in Zn-dispersed HKUST-1 derived catalysts')
p = doc.add_paragraph()
p.add_run('期刊：').bold = True
p.add_run('Chemical Engineering Journal, 2024, 493, 152759')
p = doc.add_paragraph()
p.add_run('通讯作者：').bold = True
p.add_run('Xingang Li, Hong He')
p = doc.add_paragraph()
p.add_run('DOI：').bold = True
p.add_run('10.1016/j.cej.2024.152759')

doc.add_heading('研究背景与目的', level=3)
doc.add_paragraph('传统浸渍法和共沉淀法制备的催化剂存在活性组分分散不均、界面位点有限等问题。本文创新性地采用MOF（HKUST-1）作为模板和前驱体，通过Zn分散策略富集ZnOx-Cu界面位点，实现CO2加氢制甲醇性能的优化。')

doc.add_heading('制备方法', level=3)
doc.add_paragraph('采用MOF衍生法。首先合成HKUST-1（Cu3(BTC)2）前驱体，然后通过浸渍法将Zn2+引入HKUST-1孔道内。Zn/HKUST-1前驱体在空气中350°C焙烧5h，使有机配体分解并形成ZnOx-CuO复合氧化物。最后在H2/Ar气氛中250°C还原3h得到ZnOx-Cu/HKUST-1催化剂。通过调节Zn负载量（5wt%, 10wt%, 15wt%, 20wt%）优化催化剂。')

doc.add_heading('关键表征结果', level=3)
doc.add_paragraph('（1）XRD：MOF衍生催化剂中Cu颗粒尺寸显著小于传统浸渍法，ZnO分散均匀。')
doc.add_paragraph('（2）TEM/STEM-EDS：ZnOx纳米团簇均匀分散在Cu颗粒表面，形成丰富的ZnOx-Cu界面。')
doc.add_paragraph('（3）N2吸脱附：MOF衍生催化剂具有分级孔结构，介孔有利于传质。')
doc.add_paragraph('（4）XPS：ZnOx-Cu界面处存在电子转移，Cu+物种丰富。')
doc.add_paragraph('（5）CO2-TPD：ZnOx-Cu/10Zn催化剂具有最多的中等强度碱性位。')

doc.add_heading('催化性能', level=3)
doc.add_paragraph('在250°C、3 MPa、H2/CO2=3:1、GHSV=9000 mL·g-1·h-1条件下评价。ZnOx-Cu/10Zn催化剂表现最优：CO2转化率约14.2%，甲醇选择性约80%，甲醇时空产率约367 g·kgcat-1·h-1，远高于传统浸渍法制备的催化剂。')

doc.add_heading('核心结论', level=3)
doc.add_paragraph('（1）MOF衍生法可有效控制活性组分分散度和界面结构。')
doc.add_paragraph('（2）HKUST-1模板提供了均匀的Cu源，Zn浸渍实现了ZnOx的纳米级分散。')
doc.add_paragraph('（3）富集的ZnOx-Cu界面位点是催化性能提升的关键。')
doc.add_paragraph('（4）为设计高效CO2加氢催化剂提供了新策略。')

doc.add_page_break()

# --- 文献四 ---
doc.add_heading('1.4 文献四：氧空位在反相催化剂中的关键作用', level=2)

doc.add_heading('基本信息', level=3)
p = doc.add_paragraph()
p.add_run('标题：').bold = True
p.add_run('The Pivotal Role of Oxygen Vacancies in Oxide Nanoparticles for High-Performance CO2-to-Methanol over Inverse ZrZnOxCu Catalysts')
p = doc.add_paragraph()
p.add_run('期刊：').bold = True
p.add_run('ACS Catalysis, 2024, 14, 13028-13040')
p = doc.add_paragraph()
p.add_run('通讯作者：').bold = True
p.add_run('Zhongkui Zhao')
p = doc.add_paragraph()
p.add_run('DOI：').bold = True
p.add_run('10.1021/acscatal.4c04664')

doc.add_heading('研究背景与目的', level=3)
doc.add_paragraph('氧空位被认为是CO2加氢制甲醇的重要活性位点，但其在反相催化剂中的具体作用机制尚不清楚。本文通过精确调控ZrZnOx载体中的氧空位浓度，系统研究氧空位在CO2吸附、活化和转化中的关键作用。')

doc.add_heading('制备方法', level=3)
doc.add_paragraph('采用草酸盐凝胶共沉淀法（oxalate-gel co-precipitation method）。以ZrO(NO3)2·xH2O和Zn(NO3)2·6H2O为前驱体，草酸为沉淀剂，在乙醇-水混合溶剂中共沉淀制备ZrZnOx载体。通过改变Zr/Zn比例（1:0, 4:1, 2:1, 1:1, 1:2, 0:1）调控氧空位浓度。然后通过沉积沉淀法将Cu负载到ZrZnOx载体上。焙烧和还原条件同文献一。')

doc.add_heading('关键表征结果', level=3)
doc.add_paragraph('（1）XRD：t-ZrO2和ZnO的衍射峰强度随组成变化，Cu负载后未见明显CuO峰，表明分散良好。')
doc.add_paragraph('（2）Raman光谱：氧空位特征峰（约580 cm-1）强度随Zn含量增加先增后减，Zr2Zn1样品氧空位浓度最高。')
doc.add_paragraph('（3）EPR：Zr2Zn1样品显示出最强的氧空位信号。')
doc.add_paragraph('（4）O2-TPD：脱氧峰面积与氧空位浓度正相关。')
doc.add_paragraph('（5）CO2-TPD：氧空位浓度高的样品CO2吸附量大，特别是中等强度碱性位。')
doc.add_paragraph('（6）XPS：氧空位浓度与Cu+/(Cu++Cu0)比例正相关。')

doc.add_heading('催化性能', level=3)
doc.add_paragraph('在240°C、3 MPa、H2/CO2=3:1、GHSV=9000 mL·g-1·h-1条件下，Cu/Zr2Zn1催化剂表现最优：CO2转化率约15.8%，甲醇选择性约82%，甲醇时空产率约401 g·kgcat-1·h-1。氧空位浓度与甲醇产率呈火山型关系。')

doc.add_heading('核心结论', level=3)
doc.add_paragraph('（1）氧空位是CO2吸附和活化的关键位点。')
doc.add_paragraph('（2）适量的氧空位浓度有利于CO2加氢生成甲醇，过多或过少都不利。')
doc.add_paragraph('（3）氧空位通过稳定Cu+物种和促进CO2吸附来提高催化性能。')
doc.add_paragraph('（4）提出了氧空位参与的CO2加氢反应机理。')

doc.add_page_break()

# --- 文献五 ---
doc.add_heading('1.5 文献五：反相催化剂的非破坏性疏水工程', level=2)

doc.add_heading('基本信息', level=3)
p = doc.add_paragraph()
p.add_run('标题：').bold = True
p.add_run('Non-Destructive Hydrophobic Engineering of Inverse Catalysts for Methanol Synthesis from CO2')
p = doc.add_paragraph()
p.add_run('期刊：').bold = True
p.add_run('ACS Catalysis, 2024')
p = doc.add_paragraph()
p.add_run('通讯作者：').bold = True
p.add_run('Tao Zhang, Xin Zhang')
p = doc.add_paragraph()
p.add_run('DOI：').bold = True
p.add_run('10.1021/acscatal.4c05625')

doc.add_heading('研究背景与目的', level=3)
doc.add_paragraph('CO2加氢制甲醇反应中生成的水会抑制反应平衡并导致催化剂烧结。传统疏水改性方法（如高温硅烷化处理）往往会破坏催化剂的活性位点。本文提出了一种非破坏性疏水工程策略，在不损害催化活性的前提下提高催化剂的抗水性能。')

doc.add_heading('制备方法', level=3)
doc.add_paragraph('采用两步法制备：（1）首先通过共沉淀法制备Cu/ZrO2反相催化剂前驱体；（2）然后在温和条件下（60°C）使用聚二甲基硅氧烷（PDMS）进行表面疏水修饰。PDMS的Si-O骨架与ZrO2表面的OH形成氢键，实现非破坏性疏水改性。通过调节PDMS浓度（0.5wt%, 1wt%, 2wt%, 5wt%）优化疏水程度。')

doc.add_heading('关键表征结果', level=3)
doc.add_paragraph('（1）接触角测试：PDMS修饰后催化剂接触角从约20°增加到约120°，表明疏水性显著增强。')
doc.add_paragraph('（2）FTIR：出现PDMS的Si-CH3特征峰（1260 cm-1, 2960 cm-1），而ZrO2和Cu的特征峰未见明显变化。')
doc.add_paragraph('（3）XPS：PDMS修饰后Cu和Zr的化学状态未发生明显变化，证明非破坏性。')
doc.add_paragraph('（4）TEM：PDMS修饰后催化剂形貌和颗粒尺寸未见明显变化。')
doc.add_paragraph('（5）N2吸脱附：比表面积和孔结构基本保持不变。')
doc.add_paragraph('（6）水蒸气-TPD：PDMS修饰后水脱附温度降低，表明疏水性增强。')

doc.add_heading('催化性能', level=3)
doc.add_paragraph('在240°C、3 MPa、H2/CO2=3:1、GHSV=9000 mL·g-1·h-1条件下评价。2wt% PDMS修饰的Cu/ZrO2-PDMS-2催化剂表现最优：CO2转化率约13.5%，甲醇选择性约85%，甲醇时空产率约338 g·kgcat-1·h-1。长时间稳定性测试（100h）显示，PDMS修饰的催化剂失活速率显著低于未修饰催化剂。')

doc.add_heading('核心结论', level=3)
doc.add_paragraph('（1）PDMS可在温和条件下实现催化剂表面的非破坏性疏水改性。')
doc.add_paragraph('（2）疏水改性可有效抑制水对催化反应的负面影响。')
doc.add_paragraph('（3）PDMS修饰显著提高了催化剂的稳定性。')
doc.add_paragraph('（4）为设计高稳定性CO2加氢催化剂提供了新思路。')

doc.add_page_break()

# ===== 第二部分：五篇文献共性分析 =====
doc.add_heading('二、五篇文献共性分析', level=1)

doc.add_heading('2.1 研究主题共性', level=2)
doc.add_paragraph('五篇文献均聚焦于CO2加氢制甲醇这一重要反应，目标产物均为甲醇。CO2加氢制甲醇是实现碳中和的关键技术之一，具有重要的科学意义和应用价值。')

doc.add_heading('2.2 催化体系共性', level=2)
doc.add_paragraph('（1）均采用Cu基催化剂：Cu是CO2加氢制甲醇的主要活性组分。')
doc.add_paragraph('（2）均涉及ZrO2载体：ZrO2具有良好的CO2吸附能力和热稳定性。')
doc.add_paragraph('（3）均采用反相催化剂结构：即Cu为被负载相，氧化物为载体。')
doc.add_paragraph('（4）多篇涉及ZnOx组分：ZnOx可提供氧空位并调控Cu的电子状态。')

doc.add_heading('2.3 反应条件共性', level=2)
doc.add_paragraph('（1）反应温度：220-250°C（中低温范围）。')
doc.add_paragraph('（2）反应压力：3 MPa。')
doc.add_paragraph('（3）进料比：H2/CO2=3:1（化学计量比）。')
doc.add_paragraph('（4）评价指标：CO2转化率、甲醇选择性、甲醇时空产率（STY）。')

doc.add_heading('2.4 表征手段共性', level=2)
doc.add_paragraph('五篇文献均采用了较为系统的表征方法：')
doc.add_paragraph('（1）结构表征：XRD、TEM/HRTEM、N2吸脱附。')
doc.add_paragraph('（2）化学状态表征：XPS。')
doc.add_paragraph('（3）酸碱性质表征：CO2-TPD。')
doc.add_paragraph('（4）还原性质表征：H2-TPR。')
doc.add_paragraph('（5）部分文献采用了原位表征（in situ DRIFTS、Raman等）。')

doc.add_heading('2.5 核心科学问题共性', level=2)
doc.add_paragraph('五篇文献均关注以下核心科学问题：')
doc.add_paragraph('（1）催化剂的构效关系：结构与性能之间的关联。')
doc.add_paragraph('（2）活性位点的本质：Cu+/Cu0比例、氧空位、界面位点等。')
doc.add_paragraph('（3）反应机理：CO2的吸附、活化和转化路径。')

doc.add_page_break()

# ===== 第三部分：五篇文献独特之处 =====
doc.add_heading('三、五篇文献独特之处', level=1)

doc.add_heading('3.1 文献一的独特之处', level=2)
doc.add_paragraph('（1）专注于Cu-ZrO2反相界面的基础研究：系统揭示了界面结构与催化性能的构效关系。')
doc.add_paragraph('（2）草酸盐辅助凝胶共沉淀法：制备方法简单、可控。')
doc.add_paragraph('（3）提出了Cu2Zr1是最优组成的界面面积和Cu+/Cu0比例匹配观点。')

doc.add_heading('3.2 文献二的独特之处', level=2)
doc.add_paragraph('（1）聚焦低温催化性能：目标是降低反应温度以提高热力学平衡转化率。')
doc.add_paragraph('（2）引入Zn组分调控界面：ZrZnOx混合载体提供了丰富的氧空位。')
doc.add_paragraph('（3）详细的原位DRIFTS研究：揭示了低温下的反应中间物种。')

doc.add_heading('3.3 文献三的独特之处', level=2)
doc.add_paragraph('（1）创新的MOF衍生策略：利用HKUST-1作为模板，实现了活性组分的纳米级分散。')
doc.add_paragraph('（2）Zn浸渍富集界面位点：通过Zn分散策略最大化ZnOx-Cu界面。')
doc.add_paragraph('（3）与传统浸渍法的系统比较：突出了MOF衍生法的优势。')

doc.add_heading('3.4 文献四的独特之处', level=2)
doc.add_paragraph('（1）聚焦氧空位的作用机制：系统研究了氧空位在CO2加氢中的具体作用。')
doc.add_paragraph('（2）多手段联合表征氧空位：Raman、EPR、O2-TPD等联合确认氧空位。')
doc.add_paragraph('（3）火山型关系的发现：氧空位浓度与甲醇产率呈火山型关系。')

doc.add_heading('3.5 文献五的独特之处', level=2)
doc.add_paragraph('（1）非破坏性疏水工程：创新性地提出了温和条件下的PDMS修饰策略。')
doc.add_paragraph('（2）关注催化剂稳定性：解决了水导致的催化剂失活问题。')
doc.add_paragraph('（3）工业应用导向：长时间稳定性测试具有实际应用价值。')

doc.add_page_break()

# ===== 第四部分：五篇文献创新点汇总 =====
doc.add_heading('四、五篇文献创新点汇总', level=1)

table = doc.add_table(rows=6, cols=3, style='Light Grid Accent 1')
table.alignment = WD_TABLE_ALIGNMENT.CENTER

headers = ['文献编号', '核心创新点', '创新类型']
for i, header in enumerate(headers):
    cell = table.rows[0].cells[i]
    cell.text = header
    for paragraph in cell.paragraphs:
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in paragraph.runs:
            run.bold = True

data = [
    ['文献一', '揭示Cu-ZrO2反相界面结构与催化性能的构效关系', '基础研究创新'],
    ['文献二', '开发低温高效Cu/ZrZnOx反相催化剂', '应用创新'],
    ['文献三', 'MOF衍生法富集ZnOx-Cu界面位点', '制备方法创新'],
    ['文献四', '阐明氧空位在反相催化剂中的关键作用', '机理创新'],
    ['文献五', '非破坏性疏水工程策略提高催化剂稳定性', '改性方法创新'],
]

for row_idx, row_data in enumerate(data, 1):
    for col_idx, cell_data in enumerate(row_data):
        table.rows[row_idx].cells[col_idx].text = cell_data

doc.add_paragraph('')
doc.add_paragraph('总结：五篇文献从不同角度系统研究了CO2加氢制甲醇反相催化剂，涵盖了制备方法、界面工程、氧空位调控和稳定性提升等多个方面，形成了较为完整的研究体系。')

doc.add_page_break()

# ===== 第五部分：三种制备方法比较 =====
doc.add_heading('五、三种制备方法比较', level=1)

doc.add_heading('5.1 草酸盐法', level=2)
doc.add_paragraph('原理：以草酸为沉淀剂，与金属离子形成草酸盐沉淀，焙烧后得到氧化物。')
doc.add_paragraph('优点：（1）沉淀均匀，组分分散好；（2）草酸可完全分解，无残留；（3）适用于多组分体系。')
doc.add_paragraph('缺点：（1）草酸成本较高；（2）沉淀条件需精确控制。')
doc.add_paragraph('应用文献：文献一、文献四。')

doc.add_heading('5.2 共沉淀法', level=2)
doc.add_paragraph('原理：以碱性沉淀剂（如Na2CO3、NaOH）使金属离子同时沉淀。')
doc.add_paragraph('优点：（1）操作简单，成本低；（2）适用于大规模制备；（3）组分均匀混合。')
doc.add_paragraph('缺点：（1）沉淀条件（pH、温度）影响大；（2）需彻底洗涤去除钠离子。')
doc.add_paragraph('应用文献：文献二、文献五（前驱体制备）。')

doc.add_heading('5.3 浸渍法', level=2)
doc.add_paragraph('原理：将活性组分前驱体溶液浸渍到载体上，干燥、焙烧后得到催化剂。')
doc.add_paragraph('优点：（1）操作简便；（2）活性组分负载量可控；（3）适用于已成型载体。')
doc.add_paragraph('缺点：（1）分散度受载体性质影响；（2）高温焙烧可能导致团聚。')
doc.add_paragraph('应用文献：文献三（Zn浸渍到HKUST-1）。')

doc.add_heading('5.4 方法比较表', level=2)

table2 = doc.add_table(rows=5, cols=5, style='Light Grid Accent 1')
table2.alignment = WD_TABLE_ALIGNMENT.CENTER

headers2 = ['比较项目', '草酸盐法', '共沉淀法', '浸渍法', 'MOF衍生法']
for i, header in enumerate(headers2):
    cell = table2.rows[0].cells[i]
    cell.text = header
    for paragraph in cell.paragraphs:
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in paragraph.runs:
            run.bold = True

data2 = [
    ['分散度', '高', '中-高', '中', '高'],
    ['可控性', '好', '中', '好', '好'],
    ['成本', '中', '低', '低', '高'],
    ['适用规模', '实验室', '工业', '工业', '实验室'],
]

for row_idx, row_data in enumerate(data2, 1):
    for col_idx, cell_data in enumerate(row_data):
        table2.rows[row_idx].cells[col_idx].text = cell_data

doc.add_page_break()

# ===== 第六部分：实验方案建议 =====
doc.add_heading('六、实验方案建议', level=1)

doc.add_heading('6.1 研究方向一：草酸盐法制备Cu-ZrZnOx反相催化剂', level=2)
doc.add_paragraph('目标：结合文献一和文献四的方法，制备具有丰富氧空位的Cu/ZrZnOx反相催化剂。')
doc.add_paragraph('方案：')
doc.add_paragraph('（1）以草酸为沉淀剂，制备系列ZrZnOx载体（Zr/Zn=4:1, 2:1, 1:1, 1:2）。')
doc.add_paragraph('（2）通过沉积沉淀法将Cu负载到ZrZnOx载体上。')
doc.add_paragraph('（3）系统表征氧空位浓度（Raman, EPR）与催化性能的关系。')
doc.add_paragraph('（4）优化Cu负载量和Zr/Zn比例。')

doc.add_heading('6.2 研究方向二：共沉淀法制备Cu-ZrO2-MxOy三元反相催化剂', level=2)
doc.add_paragraph('目标：在文献二的基础上，引入第三组分（如Ga, Ce, La等）进一步优化催化性能。')
doc.add_paragraph('方案：')
doc.add_paragraph('（1）采用共沉淀法制备Cu/ZrO2-MxOy三元催化剂。')
doc.add_paragraph('（2）考察不同第三组分对催化性能的影响。')
doc.add_paragraph('（3）研究三元体系的协同效应。')

doc.add_heading('6.3 研究方向三：MOF衍生法制备疏水性反相催化剂', level=2)
doc.add_paragraph('目标：结合文献三和文献五的策略，开发高稳定性MOF衍生疏水催化剂。')
doc.add_paragraph('方案：')
doc.add_paragraph('（1）以HKUST-1为模板，引入Zn和疏水组分。')
doc.add_paragraph('（2）采用PDMS进行温和条件下的疏水改性。')
doc.add_paragraph('（3）评价催化剂的活性和长期稳定性。')

doc.add_heading('6.4 创新性实验方案：草酸盐法制备氧空位可控的疏水性Cu/ZrZnOx反相催化剂', level=2)
doc.add_paragraph('目标：综合五篇文献的优势，制备高性能、高稳定性的CO2加氢制甲醇催化剂。')
doc.add_paragraph('方案：')
doc.add_paragraph('（1）以草酸盐法制备具有不同氧空位浓度的ZrZnOx载体。')
doc.add_paragraph('（2）通过沉积沉淀法负载Cu，优化Cu/ZrZnOx界面。')
doc.add_paragraph('（3）采用PDMS进行非破坏性疏水改性。')
doc.add_paragraph('（4）系统研究氧空位浓度、界面结构、疏水性与催化性能的构效关系。')
doc.add_paragraph('（5）进行长时间稳定性测试，验证疏水改性的效果。')
doc.add_paragraph('')
doc.add_paragraph('预期创新点：')
doc.add_paragraph('（1）首次将氧空位调控与疏水改性相结合。')
doc.add_paragraph('（2）建立氧空位-疏水性-催化性能的三角构效关系。')
doc.add_paragraph('（3）为设计高性能、高稳定性CO2加氢催化剂提供新策略。')

# 保存文档
output_path = r'D:\.cloude code\文献阅读\CO2加氢制甲醇反相催化剂文献综述.docx'
doc.save(output_path)
print(f'Word文件已保存至: {output_path}')
