---
name: course-12-photocatalysis
description: "第12章 - 半导体光催化(杂化泛函, 磁性, DFT+U)"
metadata: 
  node_type: memory
  type: project
  originSessionId: a7ed8ac2-c99f-4e34-bfd6-133ae27eecdd
---

# 第12章: 半导体光催化—杂化泛函、磁性、DFT+U

## 视频列表
- 12-1. 半导体光催化带隙工程
- 12-2. 杂化泛函
- 12-3. 自旋极化, 磁性计算
- 12-4. DFT+U

## 杂化泛函
- PBE0, HSE06: 混入一定比例Hartree-Fock交换能
- 解决GGA严重低估带隙的问题
- HSE06: 短程HF交换(屏蔽库仑势), 计算量适中, 最常用
- 带隙计算: HSE06 ≈ 实验值(GGA误差可达50%以上)

## DFT+U
- 对强关联体系(d/f电子)添加Hubbard U校正
- U值确定: 线性响应法, 或参考文献
- 常见U值: Fe ~4 eV, Co ~3.3 eV, Ni ~6.4 eV, Cu ~6 eV

## 自旋极化
- 含未配对电子的体系(过渡金属氧化物, 单原子催化剂, 氧空位等)
- Spin-polarized vs Non-spin-polarized 能量差异
- 反铁磁/铁磁/顺磁设置