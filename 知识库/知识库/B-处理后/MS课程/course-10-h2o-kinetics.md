---
name: course-10-h2o-kinetics
description: 第10章 - H2O分子分解反应动力学
metadata: 
  node_type: memory
  type: project
  originSessionId: a7ed8ac2-c99f-4e34-bfd6-133ae27eecdd
---

# 第10章: H₂O分子分解反应动力学

## 视频
- 10. 过渡态搜索.mp4

## 过渡态搜索方法
1. **LST/QST**: Linear/Quadratic Synchronous Transit
   - 给定反应物和产物构型, 自动搜索过渡态
2. **TS Search**: 从猜测构型开始
   - 需计算Hessian(力常数矩阵)

## 水分解关键步骤
- H₂O → OH* + H* (Volmer步骤, 碱性条件第一步)
- 势垒大小取决于催化剂表面
- Pt(111): 势垒~0.89 eV
- MoS₂/Ni(OH)₂异质结: 势垒降至~0.32 eV

## 频率分析
- 过渡态确认: 有且仅有一个虚频(对应反应坐标方向)
- IRC验证: 从过渡态沿虚频方向向两侧移动, 应连接反应物和产物