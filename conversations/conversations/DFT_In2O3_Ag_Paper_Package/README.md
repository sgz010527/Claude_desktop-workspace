# Ag掺杂In₂O₃催化CO₂分解DFT计算论文 - 工作包

## 打包日期
2026-06-16 11:35:21

## 文件说明

### 论文文件
- `Ag_In2O3_CO2_DFT_Paper_UnicodeMath.docx` - UnicodeMath格式的完整论文
- `Ag_In2O3_CO2_DFT_Paper_Final.docx` - 最终版论文（含公式域）

### 数据文件
- `DFT_Calculation_Data.xlsx` - DFT计算数据汇总（11个工作表）

### 图表文件（figures文件夹）
- `Fig1_catalyst_structure.png` - 催化剂结构示意图
- `Fig2_adsorption_configs.png` - 吸附构型图
- `Fig3_adsorption_energy.png` - 吸附能柱状图
- `Fig4_energy_profile.png` - 能量剖面图
- `Fig5_transition_state.png` - 过渡态结构图
- `Fig6_dos.png` - 态密度图
- `Fig7_charge_density.png` - 差分电荷密度图
- `Fig8_comparison.png` - 催化剂对比图
- `Fig9_cohp.png` - COHP分析图
- `Fig10_convergence.png` - 收敛性测试图
- `Fig11_temperature.png` - 温度影响图
- `Fig12_dband.png` - d带中心图

### Origin绘图脚本
- `run_origin_plot.py` - Origin自动绘图脚本
- `export_origin_graphs.py` - Origin图表导出脚本
- `Origin_Plot_Guide.docx` - Origin绘图详细说明

### Python脚本
- `plot_dft_figures.py` - matplotlib绘图脚本
- `export_data_excel.py` - Excel数据导出脚本
- `generate_paper_unicode_math.py` - UnicodeMath论文生成脚本

## 使用方法

### 1. 在另一台电脑解压
将`DFT_In2O3_Ag_Paper_Package.zip`解压到目标文件夹

### 2. 使用论文
直接打开`Ag_In2O3_CO2_DFT_Paper_UnicodeMath.docx`

### 3. 使用Origin绘图
1. 安装Origin 2021
2. 安装Python（需要originpro和pandas库）
3. 运行`run_origin_plot.py`

### 4. 使用matplotlib绘图
```bash
pip install matplotlib numpy pandas
python plot_dft_figures.py
```

### 5. 在Claude Code中继续工作
将解压后的文件夹设置为VS Code工作区，然后在Claude Code中继续对话

## DFT计算数据摘要

### 计算参数
- 软件：Materials Studio CASTEP 2020
- 泛函：PBE (GGA)
- 截断能：381 eV
- 色散校正：DFT-D3

### 关键结果
| 参数 | 数值 |
|------|------|
| CO₂吸附能 | -0.36 eV |
| 反应活化能 | 1.20 eV |
| 反应能 | -0.36 eV |

### 催化剂体系
- In₂O₃体相：E = -9640.30 eV
- Ag₄团簇：E = -16002.03 eV
- Ag₄/In₂O₃表面：E = -131195.61 eV
- CO₂吸附体系：E = -132227.98 eV

## 联系方式
如有问题，请在Claude Code中继续对话
