---
name: course-05-oer-orr
description: 第5章 - OER/ORR/燃料电池自由能台阶图
metadata: 
  node_type: memory
  type: project
  originSessionId: a7ed8ac2-c99f-4e34-bfd6-133ae27eecdd
---

# 第5章: OER/ORR/燃料电池反应热力学

## 视频列表
- 5-1. DMol3计算金属氧化物OER台阶图
- 5-2. CASTEP计算二维材料OER

## OER (析氧反应) vs ORR (氧还原)
- OER: 吸收能量, H₂O → O₂ (电解池, 需施加电压)
- ORR: 释放能量, O₂ → H₂O (燃料电池, 产生电压)
- 台阶图互为逆反应
- OER: 取**上升最大台阶** (需施加最小电压)
- ORR: 取**下降最小台阶** (能输出的最大电压)

## DMol3 vs CASTEP 选择
- **DMol3**: 数值原子轨道基组, 适合分子/团簇, 计算快
- **CASTEP**: 平面波基组+赝势, 适合周期性体系(如2D材料)
- 金属氧化物OER: 通常用DMol3
- 二维材料OER: 通常用CASTEP

## 关键计算要点
- 涉及OH*, O*, OOH*中间体
- 需保证每一步物质守恒(H:O = 2:1)
- O₂能量通过反应关系推算: E(O₂) = 2E(H₂O) - 2E(H₂) + 4×1.23 eV
  - 不可直接DFT计算O₂(三线态→单线态误差, DFT高估O=O键能)