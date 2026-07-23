# CASTEP Bader 电荷分析 V2

基于 near-grid 算法的 Bader 电荷分析工具，精度与 Henkelman 官方工具一致。

## 使用方法

1. 双击 `BaderAnalysisV2.exe`
2. 点击**浏览**选择 `.charg_frm` 文件
3. 点击**浏览**选择 `.castep` 文件
4. 点击**开始分析**
5. 结果自动保存在同目录下「Bader Charge Analysis」文件夹中

## 算法说明

移植自 Henkelman 课题组 Bader v1.05 的 near-grid 算法：
- Tang et al., *J. Phys.: Condens. Matter* 21, 084204 (2009)
- Sanville et al., *J. Comput. Chem.* 28, 899-908 (2007)
- Henkelman et al., *Comput. Mater. Sci.* 36, 354-360 (2006)

## 文件

| 文件 | 说明 |
|------|------|
| `BaderAnalysisV2.exe` | GUI 可执行文件 |
| `SKILL.md` | Claude Code skill 定义 |
| `README.md` | 本文件 |