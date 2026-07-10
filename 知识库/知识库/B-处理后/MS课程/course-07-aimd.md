---
name: course-07-aimd
description: 第7章 - 固液界面分子动力学(AIMD)
metadata: 
  node_type: memory
  type: project
  originSessionId: a7ed8ac2-c99f-4e34-bfd6-133ae27eecdd
---

# 第7章: 固液界面的分子动力学

## 视频列表
- 7-1. 固液界面建模
- 7-2. 固液界面分子动力学
- 7-3. AIMD设置与轨迹分析

## 固液界面建模
- 构建固体表面 + 液体层(水分子层)
- 水分子密度: ~1 g/cm³, 需在盒子里填充合适数量的水分子
- 使用Amorphous Cell模块或手动添加

## AIMD (Ab Initio Molecular Dynamics)
- NVT系综: 固定原子数, 体积, 温度
- Nose-Hoover热浴控温
- 时间步长: 0.5-1 fs
- 总模拟时间: 几ps到几十ps

## 轨迹分析
- RDF (径向分布函数): 分析溶剂层结构
- MSD (均方位移): 计算扩散系数
- 键长/键角随时间变化: 观察反应过程
- 自由能沿反应坐标变化: 伞形采样/元动力学