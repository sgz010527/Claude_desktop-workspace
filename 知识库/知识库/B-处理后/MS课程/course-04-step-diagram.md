---
name: course-04-step-diagram
description: "第4章 - 电催化台阶图理论(酸碱条件, 吉布斯自由能)"
metadata: 
  node_type: memory
  type: project
  originSessionId: a7ed8ac2-c99f-4e34-bfd6-133ae27eecdd
---

# 第4章: 电催化反应热力学—自由能台阶曲线(理论)

## 视频
- 4. 酸碱条件下台阶图计算方法，吉布斯自由能.mp4 ([4_transcript.txt](C:\Users\PC\AppData\Local\Temp\ms_audio\4_transcript.txt))

## OER四电子过程

### 酸性条件(OER, 水分解产氧)
```
Step 1: H₂O + * → OH* + H⁺ + e⁻
Step 2: OH* → O* + H⁺ + e⁻  
Step 3: O* + H₂O → OOH* + H⁺ + e⁻
Step 4: OOH* → * + O₂ + H⁺ + e⁻
```
总反应: 2H₂O → O₂ + 4H⁺ + 4e⁻ (需4.92 eV, 每步1.23 eV)

### 碱性条件对比
- 质子源来自水分子, 而非H⁺
- 氧源来自OH⁻而非H₂O
- 完美电压降至0.41 V (pH=14时)

### pH依赖关系
- ΔG(pH) = ΔG(pH=0) - 0.0592 × pH
- pH=7 中性: 每步减 0.0592×7 ≈ 0.414 eV

## 自由能台阶图分析

### 理想vs实际催化剂
- **理想(完美)**: 四步台阶完全平坦, 每步恰好1.23 eV
- **实际**: 台阶有起伏, 过电位由**上升最大的台阶**决定

### 施加电压的作用
- 每提供一个电子, 体系能量降低 eU
- 电压将台阶"拉平": 使最高台阶与相邻台阶等高
- **过电位(η)**: η = U_applied - U_perfect = 实际需施加电压 - 1.23 V

### 吉布斯自由能计算

#### 气体分子(Gas)自由能
**必须查表** (化学手册热力学数据), 不可直接DFT计算:
- 分子在标准状态下的熵(S°)查表获得
- 计算: G_gas = E_total + ZPE + ∫Cp dT - T·S°
- 例: H₂O(g)的TS项 = -0.58 eV; 液态H₂O需加 -0.089 eV 凝聚校正

#### 液态水能量 (气→液转化)
- 从标准大气压(1 atm = 101.3 kPa)到饱和蒸气压(3.17 kPa)
- 通过 ∫VdP 积分 = kT·ln(P₂/P₁) = -0.089 eV
- 液态水总自由能 ≈ -0.67 eV (含TS项)

#### 吸附物种自由能
- 只算吸附质原子振动(表面原子振动相互抵消)
- 使用Gamma点振动频率(非Phonon-DOS):
  - ZPE = Σ(½hνᵢ)
  - TS = kT·Σ[ln(1-e^(-hνᵢ/kT))] + Σ[hνᵢ/(e^(hνᵢ/kT)-1)]

#### 碱性条件特殊处理
- OH⁻ 能量 = E(H₂O) - ½E(H₂) (利用水分解平衡)
- 水的自解离能量: 0.82 eV (pH无关, 查手册)