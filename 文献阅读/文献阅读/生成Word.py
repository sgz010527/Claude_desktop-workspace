# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

doc = Document()

style = doc.styles['Normal']
style.font.name = '宋体'
style.font.size = Pt(11)

title = doc.add_heading('', level=0)
run = title.add_run('CO2加氢制甲醇逆催化剂文献综述')
run.font.size = Pt(22)
run.font.color.rgb = RGBColor(0, 51, 102)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
doc.add_paragraph('')

# ===== 一、五篇文献逐篇总结 =====
doc.add_heading('一、五篇文献逐篇总结', level=1)

doc.add_heading('文献1：Cu-supported nano-ZrZnOx inverse catalyst（Bai et al., Appl. Catal. B, 2025）', level=2)
doc.add_paragraph(
    '研究内容：开发了Cu负载的纳米ZrZnOx逆催化剂，通过草酸盐共沉淀法制备，在低温CO2加氢制甲醇中表现出高活性。'
)
p = doc.add_paragraph()
p.add_run('核心发现：').bold = True
doc.add_paragraph('还原过程中Zn和Zr迁移到Cu表面，形成非晶ZnOx-ZrOx薄层', style='List Bullet')
doc.add_paragraph('该薄层稳定Cu+活性位点，抑制Cu烧结', style='List Bullet')
doc.add_paragraph('200 C下甲醇产率达3.0 gMeOH/gcat/h，选择性>98%', style='List Bullet')
doc.add_paragraph('220 C下100 h稳定性测试无明显失活', style='List Bullet')
doc.add_paragraph('Zn/Zr比例=0.4时效果最佳', style='List Bullet')
p2 = doc.add_paragraph()
p2.add_run('制备方法：').bold = True
p2.add_run('草酸盐共沉淀法。Cu(NO3)2、ZrO(NO3)2、Zn(NO3)2溶于乙醇，草酸乙醇溶液为沉淀剂，70 C沉淀，老化2h，350 C空气焙烧4h，200 C H2/Ar还原4h。')
p3 = doc.add_paragraph()
p3.add_run('创新点：').bold = True
p3.add_run('首次将三元ZrZnOx氧化物负载于Cu上构建逆催化剂，实现低温高效甲醇合成。')

doc.add_heading('文献2：Cu-ZrO2界面结构深入解析（Wang et al., Appl. Surf. Sci., 2025）', level=2)
doc.add_paragraph(
    '研究内容：通过原位XAS和准原位NAP-XPS技术，深入研究Cu-ZrO2逆催化剂的界面结构演化。'
)
p = doc.add_paragraph()
p.add_run('核心发现：').bold = True
doc.add_paragraph('Cu2+在焙烧阶段占据ZrO2晶格位置，形成Cu-O-Zr键', style='List Bullet')
doc.add_paragraph('还原后Cu物种迁移到表面形成纳米Cu颗粒', style='List Bullet')
doc.add_paragraph('ZrO2表面的Cu+物种是甲醇合成的关键活性位', style='List Bullet')
doc.add_paragraph('CO2在氧空位上吸附形成碳酸盐中间体', style='List Bullet')
doc.add_paragraph('H2在Cu0上解离后溢流到氧化物界面参与加氢', style='List Bullet')
p2 = doc.add_paragraph()
p2.add_run('制备方法：').bold = True
p2.add_run('共沉淀法。Cu(NO3)2和ZrO(NO3)2溶于去离子水，NaOH/KOH为沉淀剂，pH=9-10，80 C老化，洗涤干燥后焙烧还原。')
p3 = doc.add_paragraph()
p3.add_run('创新点：').bold = True
p3.add_run('利用原位光谱技术揭示了Cu-ZrO2界面的原子级结构演化机制。')

doc.add_heading('文献3：非破坏性疏水工程逆催化剂（Chen et al., Chem. Eng. J., 2025）', level=2)
doc.add_paragraph(
    '研究内容：通过碱金属离子(K+)表面修饰，构建疏水性Cu-ZrO2逆催化剂，解决水副产物导致催化剂失活的问题。'
)
p = doc.add_paragraph()
p.add_run('核心发现：').bold = True
doc.add_paragraph('K+修饰调控Cu粒径至约5.2 nm最优值', style='List Bullet')
doc.add_paragraph('适量K+增加氧空位浓度，过量则覆盖活性位', style='List Bullet')
doc.add_paragraph('疏水表面加速水脱附，保护Cu+不被氧化', style='List Bullet')
doc.add_paragraph('240 C、GHSV=72000 mL/gcat/h下STY达198.2 gMeOH/gcat/h', style='List Bullet')
doc.add_paragraph('为Cu-ZrO2体系在该条件下报道最佳性能之一', style='List Bullet')
p2 = doc.add_paragraph()
p2.add_run('制备方法：').bold = True
p2.add_run('草酸盐共沉淀法+浸渍法。先草酸盐共沉淀制备Cu-ZrO2载体，再用KNO3溶液等体积浸渍引入K+，干燥焙烧后还原。')
p3 = doc.add_paragraph()
p3.add_run('创新点：').bold = True
p3.add_run('首次提出"非破坏性疏水工程"概念，通过碱金属浸渍实现水管理，提升催化稳定性。')

doc.add_heading('文献4：HKUST-1衍生催化剂ZnOx-Cu界面优化（Li et al., Chem. Eng. J., 2025）', level=2)
doc.add_paragraph(
    '研究内容：以HKUST-1(Cu-MOF)为前驱体，将Zn2+分散在MOF骨架中，热解后获得高度分散的ZnOx-Cu界面催化剂。'
)
p = doc.add_paragraph()
p.add_run('核心发现：').bold = True
doc.add_paragraph('MOF前驱体策略实现Zn原子级分散，避免传统浸渍/共沉淀的ZnO团聚', style='List Bullet')
doc.add_paragraph('Cu-5Zn催化剂甲醇产率501.2 gMeOH/gCu/h，选择性94%', style='List Bullet')
doc.add_paragraph('DFT计算表明ZnOx-Cu界面稳定HCOO*和H3CO*中间体', style='List Bullet')
doc.add_paragraph('界面处ZnOx向Cu电子转移，增强CO2活化', style='List Bullet')
doc.add_paragraph('适度Zn负载量(5wt%)为最优，过量Zn覆盖Cu活性位', style='List Bullet')
p2 = doc.add_paragraph()
p2.add_run('制备方法：').bold = True
p2.add_run('MOF辅助法（类浸渍/离子交换）。HKUST-1浸泡于Zn(NO3)2溶液，Zn2+离子交换进入MOF骨架，N2中500 C碳化，空气350 C除碳，H2/Ar还原。')
p3 = doc.add_paragraph()
p3.add_run('创新点：').bold = True
p3.add_run('利用MOF前驱体策略实现ZnOx在Cu表面的原子级分散，创新性结合MOF化学与催化。')

doc.add_heading('文献5：氧空位在逆ZrZnOx/Cu催化剂中的关键作用（Zhang et al., ACS Catal., 2025）', level=2)
doc.add_paragraph(
    '研究内容：系统研究氧空位在逆ZrZnOx/Cu催化剂中对CO2活化和甲醇选择性的作用。'
)
p = doc.add_paragraph()
p.add_run('核心发现：').bold = True
doc.add_paragraph('氧空位是CO2吸附和活化的关键位点', style='List Bullet')
doc.add_paragraph('CO2在氧空位上形成碳酸盐，迁移到Cu-氧化物界面加氢', style='List Bullet')
doc.add_paragraph('氧空位优先稳定甲醇路径而非RWGS副反应', style='List Bullet')
doc.add_paragraph('Zn:Zr=5:5时甲醇产率最高(3.07 gMeOH/gcat/h)', style='List Bullet')
doc.add_paragraph('TPD和DFT联合验证了氧空位-甲醇选择性的构效关系', style='List Bullet')
p2 = doc.add_paragraph()
p2.add_run('制备方法：').bold = True
p2.add_run('草酸盐共沉淀法。Cu、Zn、Zr前驱体溶于乙醇，草酸乙醇溶液为沉淀剂，共沉淀后焙烧还原。')
p3 = doc.add_paragraph()
p3.add_run('创新点：').bold = True
p3.add_run('首次从实验和理论两方面系统阐明氧空位在逆催化剂甲醇合成中的关键机制。')

# ===== 二、五篇文献的共性分析 =====
doc.add_heading('二、五篇文献的共性分析', level=1)

doc.add_heading('1. 催化体系共性', level=2)
doc.add_paragraph('均聚焦于CO2加氢制甲醇的逆催化剂(inverse catalyst)体系', style='List Bullet')
doc.add_paragraph('核心体系为Cu-氧化物界面（Cu-ZrO2、Cu-ZnOx、Cu-ZrZnOx）', style='List Bullet')
doc.add_paragraph('均强调Cu-氧化物界面是甲醇合成的关键活性位', style='List Bullet')
doc.add_paragraph('Cu+/Cu0协同作用被普遍认可：Cu0解离H2，Cu+活化CO2', style='List Bullet')

doc.add_heading('2. 制备方法共性', level=2)
doc.add_paragraph('草酸盐共沉淀法是最主要的制备手段（文献1、3、5直接使用，文献2使用共沉淀法）', style='List Bullet')
doc.add_paragraph('均涉及焙烧-还原的后处理步骤', style='List Bullet')
doc.add_paragraph('催化剂均在200-280 C、3-5 MPa条件下评价', style='List Bullet')
doc.add_paragraph('均使用固定床反应器进行活性评价', style='List Bullet')

doc.add_heading('3. 表征手段共性', level=2)
doc.add_paragraph('XRD、TEM/HRTEM、XPS、H2-TPR为标配表征', style='List Bullet')
doc.add_paragraph('原位/准原位光谱技术（in situ XAS、NAP-XPS、DRIFTS、in situ XPS）被广泛采用', style='List Bullet')
doc.add_paragraph('DFT计算用于揭示反应机理和界面电子结构', style='List Bullet')
doc.add_paragraph('CO2-TPD用于研究CO2吸附和活化能力', style='List Bullet')

doc.add_heading('4. 关键共识', level=2)
doc.add_paragraph('小粒径Cu颗粒(<10 nm)有利于高活性', style='List Bullet')
doc.add_paragraph('氧空位对CO2活化至关重要', style='List Bullet')
doc.add_paragraph('Cu-氧化物界面是甲醇合成的核心活性区域', style='List Bullet')
doc.add_paragraph('适当的氧化物负载量/比例是性能优化的关键', style='List Bullet')

# ===== 三、各文献独特之处与创新点 =====
doc.add_heading('三、各文献的独特之处与创新点', level=1)

table = doc.add_table(rows=6, cols=4)
table.style = 'Light Grid Accent 1'
table.alignment = WD_TABLE_ALIGNMENT.CENTER

headers = ['文献', '独特之处', '创新点', '制备方法']
for i, h in enumerate(headers):
    cell = table.rows[0].cells[i]
    cell.text = h
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.bold = True

data = [
    ['文献1(Bai)', '三元ZrZnOx氧化物负载于Cu', '首次构建Cu负载ZrZnOx逆催化剂,实现200 C低温高效', '草酸盐共沉淀'],
    ['文献2(Wang)', '原位光谱揭示界面原子结构', 'Cu占据Zr晶格位后还原迁移,阐明Cu+来源机制', '共沉淀法'],
    ['文献3(Chen)', '疏水工程解决水失活问题', 'K+非破坏性修饰,加速水脱附保护Cu+', '草酸盐共沉淀+浸渍'],
    ['文献4(Li)', 'MOF前驱体实现原子级分散', 'HKUST-1为模板,Zn2+离子交换避免ZnO团聚', 'MOF辅助(类浸渍)'],
    ['文献5(Zhang)', '氧空位机制的系统研究', '实验+DFT联合阐明氧空位-甲醇选择性构效关系', '草酸盐共沉淀'],
]
for i, row_data in enumerate(data):
    for j, cell_text in enumerate(row_data):
        table.rows[i+1].cells[j].text = cell_text

# ===== 四、制备方法对比分析 =====
doc.add_heading('四、制备方法对比分析', level=1)

doc.add_heading('1. 草酸盐共沉淀法', level=2)
p = doc.add_paragraph()
p.add_run('应用文献：').bold = True
p.add_run('文献1、3(载体部分)、5')
p2 = doc.add_paragraph()
p2.add_run('原理：').bold = True
p2.add_run('金属盐溶液与草酸/草酸铵在醇/水中共沉淀，形成草酸盐前驱体，焙烧后转化为氧化物。')
p3 = doc.add_paragraph()
p3.add_run('优势：').bold = True
doc.add_paragraph('醇溶剂中沉淀速率可控，颗粒均匀', style='List Bullet')
doc.add_paragraph('草酸根分解产生CO2，形成多孔结构', style='List Bullet')
doc.add_paragraph('一步实现多组分均匀混合', style='List Bullet')
p4 = doc.add_paragraph()
p4.add_run('局限：').bold = True
p4.add_run('沉淀pH、温度、加料速度对产物形貌影响大，需精细调控。')

doc.add_heading('2. 共沉淀法(NaOH/KOH沉淀剂)', level=2)
p = doc.add_paragraph()
p.add_run('应用文献：').bold = True
p.add_run('文献2')
p2 = doc.add_paragraph()
p2.add_run('原理：').bold = True
p2.add_run('金属盐溶液与碱性沉淀剂(NaOH/KOH)反应生成氢氧化物/碳酸盐前驱体。')
p3 = doc.add_paragraph()
p3.add_run('优势：').bold = True
doc.add_paragraph('沉淀剂廉价易得', style='List Bullet')
doc.add_paragraph('pH可精确控制', style='List Bullet')
p4 = doc.add_paragraph()
p4.add_run('局限：').bold = True
p4.add_run('Na+/K+残留可能影响催化性能，需充分洗涤。')

doc.add_heading('3. 浸渍法', level=2)
p = doc.add_paragraph()
p.add_run('应用文献：').bold = True
p.add_run('文献3(K+修饰部分)、文献4(Zn2+离子交换)')
p2 = doc.add_paragraph()
p2.add_run('原理：').bold = True
p2.add_run('将活性组分前驱体溶液浸渍到载体上，干燥焙烧后负载。')
p3 = doc.add_paragraph()
p3.add_run('优势：').bold = True
doc.add_paragraph('操作简单，适合少量助剂引入', style='List Bullet')
doc.add_paragraph('不破坏载体结构（"非破坏性"）', style='List Bullet')
p4 = doc.add_paragraph()
p4.add_run('局限：').bold = True
p4.add_run('负载量受限于载体孔容，高负载时分散度下降。')

# ===== 五、实验方案建议 =====
doc.add_heading('五、实验方案建议', level=1)

doc.add_heading('方案1：草酸盐共沉淀法制备Cu-ZrZnOx逆催化剂', level=2)
p = doc.add_paragraph()
p.add_run('目标：').bold = True
p.add_run('复现并优化文献1/5的三元逆催化剂体系')
doc.add_paragraph('1. 将Cu(NO3)2、ZrO(NO3)2、Zn(NO3)2按Cu:Zr:Zn=1:x:y溶于无水乙醇', style='List Number')
doc.add_paragraph('2. 草酸溶于乙醇作为沉淀剂，70 C滴加沉淀', style='List Number')
doc.add_paragraph('3. 老化2h，过滤洗涤，80 C干燥12h', style='List Number')
doc.add_paragraph('4. 350 C空气焙烧4h', style='List Number')
doc.add_paragraph('5. 200 C H2/Ar还原4h', style='List Number')
doc.add_paragraph('6. 固定床评价：200-240 C，3 MPa，H2/CO2=3:1', style='List Number')

doc.add_heading('方案2：共沉淀+浸渍法制备K+修饰Cu-ZrO2疏水催化剂', level=2)
p = doc.add_paragraph()
p.add_run('目标：').bold = True
p.add_run('结合文献2和文献3的策略，制备疏水性逆催化剂')
doc.add_paragraph('1. 共沉淀法制备Cu-ZrO2载体(NaOH沉淀，pH=10)', style='List Number')
doc.add_paragraph('2. 充分洗涤去除Na+', style='List Number')
doc.add_paragraph('3. KNO3溶液等体积浸渍(K/Cu=0.01-0.05)', style='List Number')
doc.add_paragraph('4. 干燥焙烧还原', style='List Number')
doc.add_paragraph('5. 探究K+含量对疏水性和催化性能的影响', style='List Number')

doc.add_heading('方案3：MOF前驱体策略制备ZnOx-Cu界面催化剂', level=2)
p = doc.add_paragraph()
p.add_run('目标：').bold = True
p.add_run('借鉴文献4思路，探索MOF模板法的优势')
doc.add_paragraph('1. 合成HKUST-1前驱体', style='List Number')
doc.add_paragraph('2. 浸泡于Zn(NO3)2溶液(不同浓度)，实现Zn2+离子交换', style='List Number')
doc.add_paragraph('3. N2气氛500 C碳化，空气350 C除碳', style='List Number')
doc.add_paragraph('4. H2/Ar还原', style='List Number')
doc.add_paragraph('5. 对比传统浸渍法，评估界面分散度差异', style='List Number')

output_path = r'D:/.cloude code/文献阅读/CO2加氢逆催化剂文献综述总结.docx'
doc.save(output_path)
print('Word文件已保存：' + output_path)
