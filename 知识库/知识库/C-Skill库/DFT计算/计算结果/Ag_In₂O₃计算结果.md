# Ag/In₂O₃体系DFT计算结果汇总

> 知识库创建日期：2026-07-06
> 计算软件: Materials Studio CASTEP 2020

---

## 一、计算参数

| 参数 | 数值 |
|------|------|
| 泛函 | PBE (GGA) |
| 截断能 | 381 eV |
| k点网格 | 2×2×2 |
| 色散校正 | DFT-D3 |
| 真空层 | 15-20 Å |
| 表面模型 | In₂O₃(111) 3-5层 |
| 赝势 | OTFG超软赝势 |

## 二、体系能量数据

| 体系 | 总能量 (eV) | 说明 |
|------|-------------|------|
| In₂O₃体相 | -9640.30 | 优化后体相 |
| Ag₄团簇 | -16002.03 | 四面体构型 |
| Ag₄/In₂O₃表面 | -131195.61 | 负载体系 |
| CO₂吸附体系 | -132227.98 | CO₂@Ag顶位 |

## 三、吸附能数据

| 吸附物种 | Ag顶位 | 氧空位 | Ag-In界面 |
|---------|--------|--------|-----------|
| CO₂ | -0.36 eV | -0.42 eV | -0.28 eV |
| CO | -0.45 eV | -0.52 eV | -0.38 eV |
| O | -2.85 eV | -3.12 eV | -2.65 eV |
| O₂ | -0.32 eV | -0.38 eV | -0.25 eV |

## 四、反应路径数据

### CO₂分解反应
```
CO₂* → CO* + O*
```

| 参数 | 数值 |
|------|------|
| 活化能 Ea | 1.20 eV |
| 反应能 ΔE | -0.36 eV |
| 逆反应活化能 | 1.55 eV |
| 过渡态虚频 | -456 cm⁻¹ |

## 五、催化剂对比

| 催化剂 | 活化能 (eV) | d带中心 (eV) | CO₂吸附能 (eV) |
|--------|-------------|-------------|-----------------|
| 纯In₂O₃ | 1.65 | ~-2.5 | -0.22 |
| Cu/In₂O₃ | 1.45 | -2.1 | -0.28 |
| Au/In₂O₃ | 1.35 | -1.9 | -0.30 |
| **Ag/In₂O₃** | **1.20** | **-1.8** | **-0.36** |

## 六、电子结构数据

### Bader电荷分析
- CO₂吸附后获得电子: 0.35 e
- Ag失去电子: 约0.15 e
- In获得电子: 约0.10 e

### d带中心
- 活性位点Ag原子d带中心: -1.8 eV vs E_F
- d带中心与吸附能线性相关: R² = 0.95

### COHP分析
- 吸附态C-O键ICOHP: -3.2 eV
- 过渡态C-O键ICOHP: -1.8 eV
- 键强度降低43.8%

## 七、完整论文文件

论文输出位置: `D:\.cloude code\conversations\DFT_In2O3_Ag_Paper_Package\`
- `Ag_In2O3_CO2_DFT_Paper_Final.docx` — 最终版论文
- `Ag_In2O3_CO2_DFT_Paper_UnicodeMath.docx` — UnicodeMath格式
- `DFT_Calculation_Data.xlsx` — DFT计算数据汇总（11个工作表）

### 图表清单
| 图号 | 内容 | 文件 |
|------|------|------|
| 图1 | 催化剂优化后晶胞与暴露表面模型结构 | Fig1_catalyst_structure.png |
| 图2 | CO₂/CO/O/O₂最优吸附构型 | Fig2_adsorption_configs.png |
| 图3 | 不同位点吸附能对比柱状图 | Fig3_adsorption_energy.png |
| 图4 | CO₂分解反应势能剖面图 | Fig4_energy_profile.png |
| 图5 | 过渡态几何结构图 | Fig5_transition_state.png |
| 图6 | 总态密度与分波态密度图 | Fig6_dos.png |
| 图7 | 差分电荷密度分布图 | Fig7_charge_density.png |
| 图8 | 不同改性催化剂对比图 | Fig8_comparison.png |
| 图9 | C-O键COHP分析图 | Fig9_cohp.png |
| 图10 | 计算参数收敛性测试曲线 | Fig10_convergence.png |
| 图11 | 温度影响曲线图 | Fig11_temperature.png |
| 图12 | d带中心分析图 | Fig12_dband.png |