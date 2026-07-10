---
name: course-03-her
description: 第3章 - 酸性条件HER自由能台阶图(建模+实操)
metadata: 
  node_type: memory
  type: project
  originSessionId: a7ed8ac2-c99f-4e34-bfd6-133ae27eecdd
---

# 第3章: 酸性条件HER电催化反应热力学—自由能台阶曲线

## 视频
- 3. HER台阶图.mp4 ([3-her_transcript.txt](C:\Users\PC\AppData\Local\Temp\ms_audio\3-her_transcript.txt))

## HER反应机理

### 两条路径
1. **Volmer-Heyrovsky路径**: 
   - Volmer: H⁺ + e⁻ + * → H* (吸附)
   - Heyrovsky: H⁺ + e⁻ + H* → H₂ (脱附)
2. **Volmer-Tafel路径**:
   - Volmer: H⁺ + e⁻ + * → H* (吸附)
   - Tafel: 2H* → H₂ (结合脱附)

### 酸性条件三步台阶图 (Nørskov CHE模型)
- 第0步: 清洁表面 + (H⁺ + e⁻)
- 第1步: H* 吸附 (ΔG₁)
- 第2步: H₂ 脱附, 回到清洁表面 (ΔG₂)
- **过电位由上升最大的台阶决定**

## 核心计算方法

### 吸附能公式
```
ΔE_H* = E(slab+H) - E(slab) - ½E(H₂)
ΔG_H* = ΔE_H* + ΔZPE - TΔS
```

### Nørskov CHE模型假设
1. 中间体吸附能与电场无关
2. 电解液处于平衡态
3. 反应表面处于电极/电解液平衡中
4. 电双层静电场被忽略(对弱偶极分子影响小)
5. 溶剂化效应被简化处理
6. 动力学势垒被忽略(电位可消除过渡态)
7. 覆盖率效应不考虑(初学者可忽略)

### H⁺ + e⁻ → ½H₂ 的能量替代
- 标准条件(pH=0, U=0, T=298K, p=1atm): G(H⁺+e⁻) = ½G(H₂)
- 非标准条件: 
  - 加电压: G(e⁻) → G(e⁻) - eU
  - pH变化: -0.0592 × pH

## 实操步骤 (Pt(111)为例)
1. **优化体块**: CASTEP/DMol3, 优化晶格常数(选Full)
2. **切表面**: 3-5层, 做层数收敛性测试
3. **建超包**: 2×2, 加真空层(≥15Å)
4. **固定底层**: 固定底部1-2层原子(Fix Cartesian Position)
5. **确定吸附位点**: FCC位(三配位, 能量最低), HCP位, Top位, Bridge位
6. **吸附H原子**: 用Sketch工具加H, 调整到FCC位中心(XY坐标对齐)
7. **计算三种体系**: (a) 清洁表面 (b) H吸附表面 (c) H₂分子
8. **能量提取**: 从.castep或.outmol文件找"Final energy"/"Total energy"
9. **自由能校正**: 加~0.24 eV (对FCC金属通用)

## Pt(111) HER结果分析
- H*吸附能 ≈ -0.36 eV (放热, 自发)
- 加0.24 eV校正后: ΔG ≈ -0.12 eV
- 接近热中性 → 良好的HER催化剂
- 对比Ni: 吸附过强, 脱附困难; Au/Ag: 吸附过弱