---
name: course-02-basic-concepts
description: 第2章 - 电化学基础与电/热/光催化区别
metadata: 
  node_type: memory
  type: project
  originSessionId: a7ed8ac2-c99f-4e34-bfd6-133ae27eecdd
---

# 第2章: 催化反应中的基本概念

## 视频列表
- 2-1. 电化学基础知识
- 2-2. 电催化与光、热催化的区别

## 电化学基础 ([2-1_transcript.txt](C:\Users\PC\AppData\Local\Temp\ms_audio\2-1_transcript.txt))

### 电化学三大应用领域
1. **电催化** (能源转化: HER, OER, CO2RR) — 发文章最热门
2. **电化学传感**
3. **电化学腐蚀** (占GDP ~5%, 工业重要)

### 电双层(Electric Double Layer)模型
- **紧密层(Compact layer / Helmholtz层)**: 分iHP(内Helmholtz层)和oHP(外Helmholtz层)
  - iHP: 极化溶剂分子 + 特性吸附离子, 电场最强, 反应主要发生在此层
  - oHP: 溶剂化离子能靠近电极的最近距离
- **扩散层(Diffuse layer)**: 受静电和热扩散共同作用, 浓度渐变, 厚度可达~20nm
- 电位在紧密层下降极快, 在扩散层指数衰减

### 电催化 vs 热催化 vs 光催化 关键区别
- **电催化**: 电子和质子可分别转移(不同步), 降低反应势垒
  - 电子从固体电极传递, 质子通过Grotthuss机制在水中跳跃传递
  - H⁺ + e⁻ 可分开发生, 无需同时
- **热催化**: 电荷转移必须同时发生, 势垒更高
- 溶剂分子的关键作用(6大作用见基础内容)

### 溶剂效应在电催化中的重要性
1. 溶剂分解提供质子
2. 偶极矩对离子的吸引降低反应势垒
3. Grotthuss质子传递机制(需水分子参与)
4. 溶剂影响表面能带弯曲
5. 溶剂笼效应促进/阻碍分子碰撞
6. 溶剂介电常数影响反应位点

### DFT计算中加电场的方法
- 使用锯齿波(Sawtooth)周期性电场: 在哈密顿量中引入 -e·E·r 项
- 电场周期与晶包周期一致, 降落在真空层
- 电场不能太大(否则失去基态, DFT无法计算)