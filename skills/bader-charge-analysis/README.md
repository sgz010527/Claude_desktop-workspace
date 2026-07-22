# CASTEP Bader 电荷分析 — 技能清单

## 要执行的操作

当用户提及 Bader 电荷分析、CASTEP 电荷计算或类似主题时，执行以下操作：

1. **确认计算阶段**：询问用户是否已完成 CASTEP 结构优化和单点能量计算
2. **检查文件**：确认 `.charg_frm` 和 `.castep` 文件存在且匹配
3. **指导使用工具**：指引用户使用 `BaderAnalysis.exe` 或 `bader_analysis.py`
4. **解读结果**：帮助用户分析 Bader_Summary.txt 中的电荷数据
5. **提供参考**：提供典型的电荷参考值，指出异常情况

## 常见问题解答

- Q: 需要哪些文件？ A: 同一次计算的 `.charg_frm` + `.castep`
- Q: 如何获取 `.charg_frm`？ A: CASTEP 单点计算，Properties（勾选 Density of states、Electron density、Population analysis），
    CASTEP → Analysis → Electron density → "Save" density file
- Q: 结果怎么看？ A: 净电荷 = Z_core - Bader_Charge，正值表示失电子
- Q: 精度如何？  A: on-grid 方法，精度约 ±0.1~0.3 e

## 相关文件

- SOP 文档：`SOP_Bader_Charge_Analysis.md`
- GUI 工具：`BaderAnalysis.exe`
- 命令行脚本：`bader_analysis.py`
- Skill 定义：`.claude/skills/bader-charge-analysis/SKILL.md`