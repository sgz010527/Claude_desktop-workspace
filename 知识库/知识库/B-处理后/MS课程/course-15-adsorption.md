---
name: course-15-adsorption
description: 第15章 - 吸附与活化机理研究(完整)
metadata: 
  node_type: memory
  type: project
  originSessionId: a7ed8ac2-c99f-4e34-bfd6-133ae27eecdd
---

# 第15章: 吸附与活化机理研究

## 视频列表
- 15-1. 小分子吸附模型构建 ([15-1_transcript.txt](C:\Users\PC\AppData\Local\Temp\ms_audio\15-1_transcript.txt))
- 15-2. HOMO-LUMO
- 15-3. 福井函数分析
- 15-4. 复杂分子吸附构象自动搜索
- 15-5. 吸附与活化分析 COHP-PDOS ([需转写])
- 15-6. 差分电荷密度, 电荷布居, 键的布居
- 15-7. DMol3差分电荷密度计算方法
- 15-8. 吸附与活化深层原因分析 ([15-8_transcript.txt](C:\Users\PC\AppData\Local\Temp\ms_audio\15-8_transcript.txt))

## 吸附模型构建

### 吸附位点确定(对称性降维法)
- 利用周期性+对称性大幅减少计算量
- 例: 2×2超胞, 12个原子(96原子) → 利用对称性缩减到13个不可约位点
- 步骤: 整体→1/4→1/3→1/2 逐步缩减

### 吸附构型设计原则
- **阴阳离子配对**: 富电子原子(如O)与金属阳离子配对
- **氢键**: 吸附分子H与表面桥氧/端氧形成氢键
- **分子取向**: 不同取向能量差异显著, 需测试多种构型
- CO₂吸附: 碳与金属配位(C-down)通常比O-down更强

### 复杂分子吸附构象搜索
- 使用MS的Adsorption Locator模块(基于分子力学力场)
- 限制: 力场需包含所有原子类型
- 输出低能量构象用于后续DFT计算

## 吸附活化分析手段

### 1. PDOS (Projected Density of States)
- 分析吸附分子关键原子与表面原子轨道的重叠
- 重叠区域大 → 相互作用强
- 观察峰位/峰形变化

### 2. COHP/COOP分析 ([15-8_transcript.txt](C:\Users\PC\AppData\Local\Temp\ms_audio\15-8_transcript.txt))
- COHP(Crystal Orbital Hamilton Population): 键强度的定量分析
- COOP(Crystal Orbital Overlap Population): 类似
- 积分I(-COHP)值 → 键强度对比
  - Top位(单配位): C-O 键强 (I-COHP大)
  - HCP/FCC位(三配位): C-O 键被削弱 (I-COHP小) → 活化

### 3. 差分电荷密度
- 可视化电子转移方向和数量
- 面积越大 → 转移电子越多
- CO在Pt(111): Top位转移少(近物理吸附), FCC位转移多(化学吸附)

### 4. Bader电荷/布局分析
- Bader电荷: 定量原子电荷
- 键布局(Mulliken): 判断共价键强度
  - CO在FCC位: C-O键集 ~1.2 (弱, 活化)
  - CO在Top位: C-O键集 ~1.37 (强, 未活化)

### 5. 福井函数(Fukui Function)
- 预测亲电/亲核反应位点
- f⁺(r): 亲核攻击位点, f⁻(r): 亲电攻击位点