---
name: software-dev-workflow
description: CASTEP提取工具开发全流程经验记录，供后续软件开发任务参考
metadata: 
  node_type: memory
  type: feedback
  originSessionId: f6946056-81aa-4023-9ec3-7df2a486e875
---

# 软件工具开发工作流程

## 背景
开发了一个 PyQt5 GUI 工具，用于从 CASTEP .castep 文件中批量提取 Final Enthalpy、Final Energy、循环步数、收敛状态，打包为单文件 exe。

## 工作流程记录

### Step 1 — 需求确认（最关键的一步）
先与用户充分沟通需求，不要直接开始写代码。本案中通过多轮对话明确了：
- 目标：提取 .castep 文件中的关键数据
- 提取字段：Final Enthalpy、最后一步 Final Energy、循环步数、是否收敛
- 交互方式：图形窗口界面（拖拽+文件选择）
- 批量处理：需要支持一次处理多个文件
- 输出形式：界面展示 + 手动导出 CSV
- 额外要求：列宽行高可调整

**经验：** 需求必须逐条确认，不要假设。用 AskUserQuestion 或逐一列点确认。

### Step 2 — 先研究数据源格式
在写任何代码之前，先用 Grep/Read 分析实际数据文件的格式：
- 本案中分析了 TPSD 和 BFGS 两种优化器的输出格式差异
- 确认了 Final Enthalpy 在 `finished iteration X with enthalpy= Y` 行
- 确认了收敛状态在 `Geometry optimization completed successfully` / `failed to converge` 行
- 确认了两种格式的正则表达式模式

**经验：** 理解数据源的精确格式后再写解析逻辑，避免反复返工。

### Step 3 — 先写核心解析函数，命令行测试通过后再做 GUI
先写纯 Python 函数 `extract_castep_info()`，用命令行传入实际文件测试，确认解析逻辑完全正确后，再搭建 PyQt GUI 界面。

**经验：** 分离核心逻辑与界面层，便于调试和复用。

### Step 4 — 根据测试结果修正逻辑
用 12 个实际 .castep 文件测试后发现：
- 编码问题：CASTEP 文件可能含非 UTF-8 字符 → `errors="replace"` 处理
- 需要同时支持 TPSD 和 BFGS 格式 → 正则中用 `(?:TPSD|BFGS):` 匹配
- 未收敛文件的检测模式 → 检查 `failed to converge` 和 `completed successfully`

**经验：** 必须用真实数据测试，边缘情况（未收敛、错误终止）在真实数据中才会暴露。

### Step 5 — GUI 实现要点
- **拖拽支持：** 继承 QLabel，重写 dragEnterEvent/dropEvent，从 QMimeData.urls 提取文件路径
- **批量文件夹扫描：** `os.walk()` 递归搜索子文件夹
- **表格：** QTableWidget，`setSectionResizeMode(Interactive)` 使列宽可调
- **CSV 导出：** `encoding="utf-8-sig"` 使 Excel 直接打开不乱码
- **状态反馈：** status_label 实时显示处理进度

### Step 6 — 打包为单文件 exe
```
PyInstaller --onefile --windowed --name "CASTEP提取工具" castep_extractor.py
```
- `--onefile`：单文件 exe
- `--windowed`：隐藏控制台窗口
- 注意：网络代理问题会影响 pip install，需配置 `--proxy` 或 `--trusted-host`

### Step 7 — 需求变更迭代
用户在使用后提出了修改需求，流程是：
1. 用户提出变更（批量提取改为指定总文件夹）
2. 修改核心逻辑（新增 `select_folder` + `os.walk` 递归搜索）
3. 修 GUI（增加「子文件夹」列、调整按钮文字）
4. 重建 exe → 测试 → 交付

## 本次使用的技术栈
- Python 3.14 + PyQt5 (GUI) + PyInstaller (打包)
- regex 解析 .castep 文件
- os.walk 递归文件夹遍历

## 经验总结
1. **先确认需求，再写代码** — 避免做了用户不想要的东西
2. **先研究真实数据格式** — 不要猜测，用 Grep 看真实文件
3. **核心逻辑与 UI 分离** — 纯函数先测试通过再套 GUI
4. **用真实数据测试** — 边缘情况只有真实数据能暴露
5. **打包前在本地跑通 Python 脚本** — 减少 exe 构建的调试成本
6. **需求变更很正常** — 代码结构要易于修改（分离逻辑、清晰的函数边界）