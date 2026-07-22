---
name: bader-charge-analysis
description: CASTEP Bader 电荷分析完整流程 — 从 Materials Studio 计算设置到结果解读
---

# CASTEP Bader 电荷分析 Skill

## 调用方式
用户提到 "Bader 电荷分析"、"CASTEP 电荷分析"、"charg_frm" 等关键词时调用此 skill。

## 完整流程

### 第一阶段：CASTEP 计算设置

#### 1. Geometry Optimization
- **Setup → Task**: Geometry Optimization
- **Properties** 选项卡（关键！）：
  - 勾选 **Density of states**
  - 勾选 **Electron density**
  - 勾选 **Population analysis**

#### 2. Single Point Energy
优化完成后，用优化后的结构做单点能：
- **Setup → Task**: Single Point Energy
- **Properties** 同上（勾选 Density of states、Electron density、Population analysis）

#### 3. 导出 .charg_frm 文件
**必须手动导出！** 计算不会自动生成：
1. MS 中打开计算完成的 `.xsd`
2. **CASTEP → Analysis → Electron density → "Save" density file**
3. 文件保存在 `.xsd` 同目录

### 第二阶段：Bader 分析

#### 准备文件
- `xxx.charg_frm` — 手动导出
- `xxx.castep` — 主文件（不带 _Subset/_DOS 后缀）

#### 使用 BaderAnalysis.exe
1. 浏览选择两个文件
2. 点击"开始分析"
3. 自动在文件同目录创建 `Bader Charge Analysis` 文件夹保存结果

### 第三阶段：结果解读

#### 公式
$$Q_{\mathrm{atom}} = Z_{\mathrm{core}} - Q_{\mathrm{Bader}}$$

#### 典型 Z_core
- C: 4 | O: 6 | Mg: 8 | Ce: 12

#### 参考值（CeO₂-MgCO₃ 体系）
- O: Q_Bader ≈ 7.0, 净 ≈ -1.0
- Ce: Q_Bader ≈ 9.8, 净 ≈ +2.2
- Mg: Q_Bader ≈ 6.3, 净 ≈ +1.7
- C: Q_Bader ≈ 7.9, 净 ≈ -3.9

#### 注意
- 分析耗时约 2-3 分钟
- on-grid 方法精度有限，表面原子可能异常
- 如需更高精度，建议使用 Henkelman 组官方 Bader 工具

## 参考资料
- Henkelman et al., *Comput. Mater. Sci.* 36, 354-360 (2006)
- SOP 详细文档：`BaderAnalysis/SOP_CASTEP_Bader.pdf.md`
