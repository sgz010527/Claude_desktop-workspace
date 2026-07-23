# CASTEP Bader 电荷分析 V2 — 技能清单

## 说明
基于 near-grid 算法的 Bader 电荷分析工具 V2，精度与 Henkelman 官方工具一致。

## 与 V1 的区别

| 特性 | V1 (on-grid) | V2 (near-grid) |
|------|:------------:|:---------------:|
| 算法 | 26邻域最陡上升 | 梯度追踪 + 亚格点精度 |
| 局部极大值 | 14115个（需合并） | 精确追踪 |
| 边界处理 | 邻近合并 | 迭代边缘精炼 |
| 精度 | ±0.1~0.3 e | 与官方工具一致 |

## 要执行的操作

当用户提及 Bader 电荷分析、CASTEP 电荷计算或类似主题时，执行以下操作：

1. **确认计算阶段**：询问用户是否已完成 CASTEP 结构优化和单点能量计算
2. **检查文件**：确认 `.charg_frm` 和 `.castep` 文件存在且匹配
3. **指导使用工具**：指引用户使用 `BaderAnalysisV2.exe`
4. **解读结果**：帮助用户分析 Bader_Summary.txt 中的电荷数据
5. **提供参考**：提供典型的电荷参考值，指出异常情况

## 常见问题解答

- Q: 需要哪些文件？ A: 同一次计算的 `.charg_frm` + `.castep`
- Q: 如何获取 `.charg_frm`？ A: CASTEP 计算后，Properties 勾选 Electron density；然后 CASTEP → Analysis → Electron density → "Save" density file
- Q: 结果怎么看？ A: 净电荷 = Z_core - Bader_Charge，正值表示失电子
- Q: V2 比 V1 好在哪？  A: 精度更高，使用梯度追踪 + 亚格点精度，与 Henkelman 官方工具一致
- Q: 结果保存在哪？  A: 在 `.charg_frm` 和 `.castep` 所在目录下自动创建「Bader Charge Analysis」文件夹