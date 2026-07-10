---
name: course-17-linux
description: 第17章 - MS在Linux安装与Standalone模式
metadata: 
  node_type: memory
  type: project
  originSessionId: a7ed8ac2-c99f-4e34-bfd6-133ae27eecdd
---

# 第17章: MS在Linux系统的安装与Standalone模式

## 视频列表
- 17-1. 简介
- 17-2. MS在Linux系统的安装与Standalone模式交作业
- 17-3. 气体分子自由能查表、能量单位转换 ([17-3_transcript.txt](C:\Users\PC\AppData\Local\Temp\ms_audio\17-3_transcript.txt))

## MS Linux安装步骤
1. 解压安装包: `tar -xvf MaterialsStudio2020.tar`
2. 运行 `Install` 脚本, 指定安装路径
3. License Pack安装: 选择完整安装(非补充包)
4. 安装后导入license文件: `./lp_install /path/to/license.dat`
5. 验证: `gwtest` → 显示 "Task succeeded!"

### 常见问题: 缺少glibc库
- 下载glibc 2.14源码, 编译安装
- 配置: `./configure --prefix=/path/to/installed/glibc2.14`
- 编译: `make -j4 && make install`
- 设环境变量: `LD_LIBRARY_PATH`

## Standalone模式提交作业
- 适用于超算(不开端口号, 安全性高)
- 需配置: 节点间无密码登录(ssh免密)
- 批量提交: 写脚本循环提交, 后台运行(&)
- 作业完成后: 删除大文件(.tasks文件), 只保留结果

## Linux基本命令
- `ls/ls -l`: 列出文件
- `cd`, `pwd`: 目录导航
- `mkdir`, `cp`, `mv`, `rm/rm -rf`: 文件管理
- `chmod 600/755 +x`: 权限设置
- `vi/vim`: 文本编辑

## 气体分子自由能查表方法 ([17-3_transcript.txt](C:\Users\PC\AppData\Local\Temp\ms_audio\17-3_transcript.txt))

### 必须查表的值
- 气体分子(H₂, H₂O, CO₂, CO, CH₄等)的**熵(S°)**
- 液态水的汽化/凝聚校正

### 自由能构成
```
G = E_total + ZPE + ∫Cp dT - T·S°
```
| 组分 | 来源 | 说明 |
|------|------|------|
| E_total (内能) | DFT计算结果 | Total energy from .castep/.outmol |
| ZPE (零点能) | 振动计算 | Σ(½hνᵢ) |
| ∫Cp dT | 热容积分 | 与TS项组合处理 |
| T·S° | **查化学手册** | 不可DFT计算! |

### 液态水能量校正
- 气态→液态: 加 -0.089 eV (饱和蒸气压下的相变校正)
- 查表得到**液态水**的TS项: ~ -0.67 eV (含校正)
- 标准: S°(H₂O, g) = 188.83 J/(mol·K) → T·S = -0.58 eV (298K)
- 加液态校正: -0.58 + (-0.089) = -0.67 eV

### 查表手册
- 化学热力学手册(CRC Handbook, NIST-JANAF等)
- 课程已提供: 两本化学手册(完整版+吉布斯自由能简化版)