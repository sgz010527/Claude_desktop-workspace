# 中文催化类DFT论文标准格式要求（CO2加氢方向）

## 一、论文标准结构

### 1.1 基本结构框架
```
标题（中英文）
作者姓名（中文/拼音）
单位全称（含邮编）
摘要（200-300字）/ Abstract
关键词（3-8个）/ Keywords
正文：
  1 引言（Introduction）
  2 计算方法（Computational Methods）
  3 结果与讨论（Results and Discussion）
  4 结论（Conclusion）
参考文献（References）
支持信息（Supporting Information）
```

### 1.2 各部分详细要求

#### 摘要（Abstract）
- 中文摘要：200-300字
- 英文摘要：与中文内容对应
- 包含：研究目的、方法、主要结果、结论
- 避免使用"本文""我们"等主语
- 关键词：3-8个，中英文对应

#### 引言（Introduction）
- CO2加氢催化研究背景和意义
- 催化剂选择的科学依据
- 前人工作综述（突出创新点）
- 本文研究目的和方法概述
- 引用文献要全面、准确

#### 计算方法（Computational Methods）
- 软件版本和泛函选择
- 基组、赝势、截断能等参数
- 模型构建细节
- 收敛标准
- 吸附能和反应路径计算方法

#### 结果与讨论（Results and Discussion）
- 吸附构型与吸附能
- 反应路径能线图
- 速率决定步骤分析
- 电子结构分析（DOS、电荷等）
- 与实验数据对比验证

#### 结论（Conclusion）
- 总结主要发现
- 突出创新点
- 指出研究意义和应用前景
- 避免重复摘要内容

---

## 二、DFT计算论文特殊要求

### 2.1 计算参数报告（必须详细说明）

| 参数类别 | 具体参数 | 典型值/说明 |
|---------|---------|------------|
| **软件** | VASP版本 | VASP 5.4.4 / 6.3.0 |
| **泛函** | 交换关联泛函 | PBE / PBE+U / HSE06 |
| **赝势** | PAW方法 | PAW_PBE |
| **截断能** | ENCUT | 400-500 eV |
| **k点** | 网格密度 | Γ-centered Monkhorst-Pack |
| **真空层** | z方向间距 | 12-20 Å |
| **收敛标准** | 电子步 | EDIFF = 1E-5 ~ 1E-6 eV |
| | 离子步 | EDIFFG = -0.02 ~ -0.03 eV/Å |
| **色散校正** | DFT-D3 | DFT-D3(BJ) / vdW-DF |
| **展宽方法** | smearing | Gaussian, σ=0.05 eV |
| **自旋极化** | ISPIN | ISPIN=2（含磁性金属时） |

### 2.2 计算方法部分写作模板

```
示例段落（中文）：
所有自旋极化DFT计算均采用Vienna Ab initio Simulation Package (VASP 5.4.4)
软件完成。使用投影缀加波(PAW)方法描述电子-离子相互作用，交换关联泛函
采用广义梯度近似(GGA)下的Perdew-Burke-Ernzerhof (PBE)泛函。平面波
截断能设为450 eV。布里渊区采样采用3×3×1 Γ-centered k点网格。z方向
设置15 Å真空层以避免周期性镜像间的相互作用。

示例段落（英文）：
All spin-polarized DFT calculations were performed using the Vienna Ab initio
Simulation Package (VASP 5.4.4). The projector augmented wave (PAW) method
was used to describe the electron-ion interactions. The exchange-correlation
functional was treated with the Perdew-Burke-Ernzerhof (PBE) functional within
the generalized gradient approximation (GGA). A plane-wave kinetic energy
cutoff of 450 eV was employed. The Brillouin zone was sampled with a 3×3×1
Γ-centered k-point mesh for surface calculations. A vacuum layer of 15 Å was
used to avoid interactions between periodic images in the z-direction.
```

### 2.3 吸附能计算

**公式：**
```
E_ads = E(adsorbate/slab) − E(slab) − E(adsorbate)
```

**写作要求：**
- 明确定义各能量项
- 说明气相分子计算盒子大小（通常15×15×15 Å³）
- 注明是否进行零点能校正（ZPE）
- 说明覆盖度效应

### 2.4 反应路径计算（CI-NEB / Dimer）

**关键参数：**
- NEB路径中插入的image数目（通常5-7个）
- 过渡态确认方法（频率分析：唯一虚频）
- 力收敛标准（通常0.05 eV/Å）
- 活化能计算：Ea = E(TS) − E(IS)
- 反应能计算：ΔE = E(FS) − E(IS)

**写作模板：**
```
使用climbing image nudged elastic band (CI-NEB)方法确定表面反应的最小
能量路径。在初始态和终态之间插入7个中间构像。过渡态(TS)通过频率分析
确认，沿反应坐标方向有且仅有一个虚频。NEB计算的力收敛标准设为0.05 eV/Å。
```

### 2.5 表面模型描述

**必须包含的信息：**
- 层数（通常3-5层）
- 超胞大小（p(2×2), (√3×√3)等）
- 固定/松弛层的选择（通常固定底部2层）
- 真空层厚度（15-20 Å）
- 表面取向（如(111), (100)等）

### 2.6 电子结构分析

**常用分析方法：**
- 态密度（DOS/PDOS）分析
- Bader电荷分析
- 差分电荷密度分析
- d带中心（d-band center）分析
- 布局分析

### 2.7 CO2加氢特殊计算要求

**常见反应路径：**
- RWGS路径：CO2 → COOH* → CO* + OH* → CO + H2O
- 甲酸路径：CO2 → HCOO* → HCOOH / H2COO*
- 碳酸盐路径：CO2 → CO3*

**微观动力学建模（可选但推荐）：**
- 基于DFT能量数据构建动力学模型
- 计算反应速率、选择性等
- 与实验数据对比验证

---

## 三、主要中文期刊投稿要求

### 3.1 催化学报（Chinese Journal of Catalysis）

**基本信息：**
- 主管单位：中国科学院
- 主办单位：中国科学院大连化学物理研究所
- 出版单位：科学出版社
- 官网：http://www.catalysis.cc/
- ScienceDirect页面：https://www.sciencedirect.com/journal/chinese-journal-of-catalysis

**投稿要求：**
- 语言：中文或英文
- 摘要：中英文摘要各200-300字
- 关键词：3-8个
- 参考文献：顺序编码制
- 图表：中英文标注
- 支持信息：DFT计算细节通常放在SI中

**DFT论文特殊要求：**
- 需详细说明使用的软件、泛函、基组等参数
- 需清晰描述计算模型的构建过程
- 通常要求与实验数据对比验证
- 大量计算细节放在Supporting Information中

### 3.2 物理化学学报（Acta Physico-Chimica Sinica）

**基本信息：**
- 主办单位：北京大学
- ISSN：1000-6818
- 出版语言：中文/英文

**投稿要求：**
- 论文结构：题目、作者、单位、摘要（中英文）、关键词、正文、参考文献
- 摘要：中英文摘要各200-300字
- 关键词：3-8个
- 参考文献：顺序编码制
- 图表：清晰、规范，中英文标注

**DFT论文特殊要求：**
- 需注明使用的泛函（如B3LYP, PBE, HSE06等）
- 需注明基组（如6-31G(d), plane-wave basis等）
- 需注明使用的计算软件（如Gaussian, VASP, CP2K等）
- 需给出收敛标准、k-point网格等计算细节

### 3.3 其他推荐期刊

| 期刊名称 | 影响因子 | 特点 |
|---------|---------|------|
| **高等学校化学学报** | ~1.5 | 综合化学，中文投稿 |
| **化学学报** | ~2.5 | 综合化学，SCI核心 |
| **分子催化** | ~2 | 催化专业期刊 |
| **中国科学：化学** | ~6 | 综合高水平期刊 |
| **Chinese Journal of Chemistry** | ~5 | 英文期刊，Wiley出版 |

---

## 四、参考文献格式

### 4.1 采用标准
中国化学类期刊普遍采用 **GB/T 7714-2015《信息与文献 参考文献著录规则》**

### 4.2 常见类型格式

**期刊论文：**
```
[序号] 作者.题名[J].刊名,年,卷(期):起止页码.
例：[1] 张三,李四.新型催化材料的合成与性能[J].化学学报,2023,81(5):432-440.
```

**专著：**
```
[序号] 作者.书名[M].出版地:出版社,年:页码.
例：[2] 王五.催化化学基础[M].北京:科学出版社,2020:156-178.
```

**学位论文：**
```
[序号] 作者.题名[D].保存地:保存单位,年.
例：[3] 赵六.铜基催化剂上CO2加氢反应机理研究[D].大连:中国科学院大连化学物理研究所,2022.
```

**专利：**
```
[序号] 专利申请者.专利题名:专利号[P].公开日期.
例：[4] 中国科学院大连化学物理研究所.一种CO2加氢催化剂及其制备方法:CN202210123456.7[P].2022-05-15.
```

**网络文献：**
```
[序号] 作者.题名[EB/OL].(发布日期)[引用日期].网址.
```

### 4.3 作者姓名格式
- 中文作者：姓在前，名在后，名可缩写
- 3人以上作者：列前3人，后加"等"或"et al"
- 英文作者：姓在前，名在后，名可缩写

---

## 五、图表要求

### 5.1 图片要求

**基本要求：**
- 分辨率：≥ 300 dpi（彩色图建议600 dpi）
- 格式：TIFF、EPS、PDF优先，JPEG可接受但质量需高
- 图题：置于图下方，中英文对照
- 坐标图：需标注坐标轴名称、单位，刻度朝内

**化学结构式/反应式：**
- 使用ChemDraw软件绘制
- 推荐使用ACS Document Settings
- 原子编号清晰，键角规范
- 反应条件写在箭头上方或下方

**DFT相关图表：**
- 吸附构型图：清晰显示原子位置和键长
- 能线图：标注各中间态和过渡态能量
- 态密度图：标注费米能级和主要峰
- 差分电荷密度图：标注电荷积累/消耗区域

### 5.2 表格要求

**基本格式：**
- 使用三线表（顶线、栏目线、底线）
- 表题置于表上方，中英文对照
- 数据对齐，保留有效数字一致
- 表注用a, b, c...标注，置于表格下方

**DFT计算数据表：**
- 吸附能数据表
- 反应能垒数据表
- 几何参数表（键长、键角等）
- 电子结构参数表（电荷、d带中心等）

### 5.3 图表编号
- 按出现顺序编号：图1、图2...；表1、表2...
- 支持信息中的图表：图S1、图S2...；表S1、表S2...

---

## 六、其他注意事项

### 6.1 查重要求
- 多数期刊要求重复率 < 15-20%
- 使用知网查重系统

### 6.2 投稿信（Cover Letter）
- 说明研究创新点
- 声明无一稿多投
- 推荐审稿人（可选）

### 6.3 利益冲突声明
- 声明无利益冲突
- 注明基金项目编号

### 6.4 格式要求
- 字体：正文宋体小四号，英文Times New Roman
- 行距：1.5倍行距
- 页边距：上下左右2.5 cm

### 6.5 数据提交
- DFT计算原始数据建议存入开放数据平台（如Figshare、Zenodo）
- 结构文件可存入CSD（Cambridge Structural Database）或Materials Cloud
- 确保数据可重复性

---

## 七、推荐参考资源

### 7.1 期刊官网
- 催化学报：https://www.sciencedirect.com/journal/chinese-journal-of-catalysis
- 物理化学学报：http://www.whxb.pku.edu.cn/

### 7.2 学术数据库
- 中国知网（CNKI）：https://www.cnki.net/
- 万方数据：https://www.wanfangdata.com.cn/

### 7.3 写作工具
- ChemDraw：绘制化学结构式
- Origin：绘制数据图表
- VESTA：晶体结构可视化
- VASPKIT/PyMatgen：VASP数据处理

---

**注意：** 以上信息基于通用要求整理，具体投稿前务必访问目标期刊官网下载最新的"投稿须知"或"作者指南"，按要求严格准备稿件。各期刊的具体要求可能有所差异。
