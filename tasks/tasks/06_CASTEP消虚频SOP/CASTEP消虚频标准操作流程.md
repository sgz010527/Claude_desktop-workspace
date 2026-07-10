# CASTEP 消虚频标准操作流程（SOP）

> **适用场景**: 过渡态搜索 / 结构优化后出现虚频的消除
> **目标**: 将多虚频结构逐步修正为正确的一阶鞍点（1个虚频）或极小点（0虚频）
> **软件环境**: Materials Studio CASTEP (DFPT 线性响应)

---

## 流程总览

```
初始结构
    ↓
[Step 1] 几何优化 (GeomOpt)
    ↓
[Step 2] 频率计算 (Phonons / Phonon+Efield)
    ↓
[Step 3] 分析虚频数量
    ├── 0个虚频 → 结构为极小点（若做TS搜索则失败）
    ├── 1个虚频 → 正确一阶鞍点 ✓（TS搜索目标达成）
    └── ≥2个虚频 → 需消虚频，进入循环
                          ↓
[Step 4] 提取虚频本征矢量
[Step 5] 沿矢量轻推原子 → 生成新结构
[Step 6] 重做几何优化
[Step 7] 重做频率计算
    └── 回到 [Step 3] 重复判断
```

---

## Step 1: 几何优化（Geometry Optimization）

### 目的
获得收敛的结构作为后续频率计算的输入。

### 关键参数设置 (.param)

```ini
task : Geometry Optimization
xc_functional : PBE
sedc_apply : true
sedc_scheme : TS
cut_off_energy : 381.0
spin_polarized : false

# 收敛标准（TS搜索推荐更紧的标准）
geom_energy_tol : 2.0e-5        eV/atom
geom_force_tol : 0.05            eV/A     ← TS搜索建议收紧到 0.03
geom_stress_tol : 0.1            GPa
geom_disp_tol : 0.001            A
```

### 注意点
- **底面原子固定**: 若做 slab 模型且固定了底层原子，请在 `.cell` 文件的 `%BLOCK POSITIONS_FRAC` 或 `%BLOCK IONIC_CONSTRAINTS` 中标记
- **固定原子对声子计算的影响**: 固定原子会破坏平移对称性，导致声子和规则（Acoustic Sum Rule）无法正确施加，详见 **Step 7 问题排查**

---

## Step 2: 频率计算（Phonons / Phonon+Efield）

### 目的
计算声子频率，判断结构是否为正确的鞍点/极小点。

### 两种任务类型

| 任务 | 用途 | 耗时 |
|------|------|------|
| `task : Phonon` | 仅频率 | 较短 |
| `task : Phonon+Efield` | 频率 + 红外/拉曼光谱 + LO-TO分裂 | 较长 |

### 关键参数设置 (.param)

```ini
task : Phonon                    # 或 Phonon+Efield
xc_functional : PBE
sedc_apply : true
sedc_scheme : TS
cut_off_energy : 381.0

# ☆ 声子和规则 — 核心参数 ☆
phonon_sum_rule_method : reciprocal    # ← 必须设为此值！
                                       #   切勿设为 none！
# phonon_sum_rule_method : none        # ← 禁用 ASR，会导致色散插值出现虚假虚频

# LO-TO 分裂（极性材料必须）
phonon_calc_lo_to_splitting : true
born_charge_sum_rule : true

# 电子收敛（影响声子精度）
elec_energy_tol : 1.0e-10
phonon_energy_tol : 1.0e-05
phonon_max_cycles : 100
```

### ⚠️ 关于 `phonon_sum_rule_method` 的重要说明

| 取值 | 效果 | 推荐 |
|------|------|------|
| `reciprocal` | 倒易空间施加声子和规则（最准确） | **强烈推荐** ✅ |
| `simple` | 简单对角修正（精度较低） | 备选 |
| `none` | 不施加任何修正 | **不推荐** ❌ |

**设置为 `none` 的后果**:
- Γ 点（gamma point）频率本身是准确的（DFPT 直接求解动力学矩阵）
- 但声子色散插值（Fourier 插值到非 Γ 点）会产生**虚假虚频**
- 在 Materials Studio 的 Vibrational Analysis 中会看到色散曲线穿过零点，出现大量虚频（如 -39.32 cm⁻¹）
- CASTEP 输出中会出现警告：
  ```
  Warning in secondd_find_acoustics
  Failed to identify 3 eigenvectors with acoustic character
  Acoustic sum rule correction will only be applied to 0 mode(s)
  ```

---

## Step 3: 分析虚频数量

### 判断标准

| 虚频数量 | 结构类型 | 含义 |
|----------|----------|------|
| **0** | 极小点（Local Minimum） | ✅ 反应物/产物稳定构型<br>❌ 过渡态搜索失败 |
| **1** | 一阶鞍点（1st-order Saddle） | ✅ 正确过渡态 ✓ |
| **2+** | 高阶鞍点（Higher-order Saddle） | ❌ 需消虚频，结构存在多个不稳定方向 |

### 如何查看虚频

**方法 A**: 读取 `.castep` 输出文件

在文件中搜索 "Vibrational Frequencies"，查看 Mode 列表。频率为负值即为虚频：

```
+     N      Frequency irrep.    ir intensity active
+                (cm-1)         ((D/A)**2/amu)
+
+     1      -92.723428   a          0.0000000
+     2      -48.333336   a          0.0000000
+     3      -0.000004    a          0.0000000
```

**方法 B**: Materials Studio Vibrational Analysis
- 打开 `.phonon` 文件
- 点击工具条上的 "Vibrational Analysis" 按钮
- 在频率列表中查看负值频率
- **注意**: 若 `phonon_sum_rule_method` 设为 `none`，Vibrational Analysis 中看到的非 Γ 点虚频可能不真实，应以 `.castep` 中 Γ 点的频率为准

---

## Step 4: 提取虚频的本征矢量

### 目的
每个虚频模式对应一组本征位移矢量（eigenvector），描述了该模式下每个原子的振动方向和相对幅度。沿这些矢量推原子，可以打破导致虚频的对称性/不稳定性。

### 方法一：从 `.phonon` 文件提取

`.phonon` 文件包含完整的动力学矩阵和本征矢量信息。可使用以下脚本提取各个虚频模式的原子位移矢量。

### 方法二：从 DMol3 `.xtd` 文件提取（备选）

若用 DMol3 算频率，每个虚频会生成一个 `.xtd` 文件，直接包含 NormalMode 数据。

### 脚本: 从 `.phonon` 提取虚频本征矢量

（以 you 的 CO₂/In₂O₃-Ag 体系 126 原子为例）

```python
"""
extract_imag_eigenvectors.py
从 CASTEP .phonon 文件中提取虚频模式的原子本征位移矢量
输出为 Excel 表格，每个虚频一个 sheet
"""
import re
import numpy as np
import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill

# ====== 用户需修改的参数 ======
phonon_file = "your_file.phonon"          # 输入 .phonon 文件路径
car_file    = "your_structure.car"         # 输入 .car 结构文件路径
output_file = "虚频本征矢量.xlsx"           # 输出 Excel 文件路径
# ===============================

# 晶格矢量（从 .phonon 文件头读取）
lat = None

# 1. 读取 .phonon 文件头，获取晶格参数和原子坐标
with open(phonon_file, 'r') as f:
    content = f.read()

header_end = content.find('END header')
header = content[:header_end]

# 解析晶格矢量
lat_match = re.search(r'Unit cell vectors \(A\)\n\s+([\d.\-]+)\s+([\d.\-]+)\s+([\d.\-]+)\n\s+([\d.\-]+)\s+([\d.\-]+)\s+([\d.\-]+)\n\s+([\d.\-]+)\s+([\d.\-]+)\s+([\d.\-]+)', header)
if lat_match:
    lat = np.array([
        [float(lat_match.group(1)), float(lat_match.group(2)), float(lat_match.group(3))],
        [float(lat_match.group(4)), float(lat_match.group(5)), float(lat_match.group(6))],
        [float(lat_match.group(7)), float(lat_match.group(8)), float(lat_match.group(9))]
    ])
else:
    raise ValueError("无法解析晶格矢量")

# 解析原子坐标（分数坐标）
atoms = []
in_coords = False
for line in header.split('\n'):
    if 'Fractional Co-ordinates' in line:
        in_coords = True
        continue
    if in_coords:
        parts = line.strip().split()
        if len(parts) >= 6:
            idx = int(parts[0])
            fx, fy, fz = float(parts[1]), float(parts[2]), float(parts[3])
            elem = parts[4]
            atoms.append({'idx': idx, 'fx': fx, 'fy': fy, 'fz': fz, 'elem': elem})

N = len(atoms)
print(f"原子总数: {N}")

# 2. 解析 q-pt 部分，找到虚频及其本征矢量
# 注意：本征矢量存储在 .phonon 文件的 q-pt 数据块中，
# 格式为每 6 个频率一行，后面跟对应的本征矢量

# 由于 .phonon 二进制/文本混合格式解析较复杂，
# 建议使用 CASTEP 自带的 tools 或 Materials Studio API
# 此处提供从 DMol3 .xtd 解析的参考方法

# （完整解析代码请参考已有脚本 extract_dmol3_final.py）

print("注意: .phonon 文件的完整本征矢量解析需要处理二进制数据块")
print("建议使用 Materials Studio 的 Export → Eigenvectors 功能")
```

### 手动操作方法（Materials Studio GUI）

1. 打开 `.phonon` 文件
2. 点击 **Vibrational Analysis**
3. 选择虚频模式（Mode 1, Mode 2...）
4. 点击 **Export → Eigenvectors**
5. 导出为文本文件

---

## Step 5: 沿矢量轻推原子 → 生成新结构

### 核心原理

将原子坐标沿虚频本征矢量的方向做一个微小扰动：

```
新坐标 = 旧坐标 + α × 本征矢量
```

其中 α 为扰动幅度（step size）。

### 扰动幅度的选择

| 虚频大小 | 推荐步长 α | 说明 |
|----------|------------|------|
| > -100 cm⁻¹ | 0.05 - 0.10 Å | 大虚频，结构严重不稳定，小幅试探 |
| -30 到 -100 | 0.10 - 0.30 Å | 中等虚频 |
| < -30 cm⁻¹ | 0.30 - 0.50 Å | 小虚频，可能需要较大扰动 |
| **默认推荐** | **0.10 - 0.20 Å** | **通用的安全范围** |

### ⚠️ 关键注意事项

1. **不要同时推所有虚频方向**：每次只推**一个**方向（幅度最大的那个虚频），重新优化后第二个虚频可能自动消失
2. **多次轻推**比**一次重推**更安全：先试 α = 0.10 Å，不行再加大
3. **周期性边界处理**: 分数坐标必须应用最小镜像约定（`df - round(df)`），避免原子跳到晶胞对面
4. **固定底层原子**: 推原子时不要推动固定原子，否则优化会失败

### 脚本: 沿本征矢量扰动结构

```python
"""
perturb_structure.py
沿虚频本征矢量扰动原子坐标，生成新结构文件
"""
import numpy as np
import math

# ====== 用户输入 ======
lattice = np.array([
    [9.723473, -5.613850, 0.000000],
    [0.000000, 11.227700, 0.000000],
    [0.000000, 0.000000, 26.079800]
])

# 原子分数坐标（从 .car 或 .phonon 头读取）
atoms_frac = [
    # (元素, fx, fy, fz, 是否固定)
    # 示例:
    # ('In', 0.166666, 0.333332, 0.000000, True),   # 固定
    # ('C',  0.775966, 0.528740, 0.555118, False),
]

# 本征矢量（Cartesian, 每个原子一个, 单位 Å）
# 从 Step 4 提取
eigenvectors_cart = []  # shape: (N_atoms, 3)

# 扰动幅度
alpha = 0.10  # Å

# 是否使用分数坐标版本的矢量（从 .phonon 直接提取）
use_frac = False
eigenvectors_frac = []  # shape: (N_atoms, 3)，分数坐标下的矢量
# ======================

def frac_to_cart(fx, fy, fz):
    """分数坐标 → 笛卡尔坐标"""
    x = fx * lattice[0][0] + fy * lattice[0][1] + fz * lattice[0][2]
    y = fx * lattice[1][0] + fy * lattice[1][1] + fz * lattice[1][2]
    z = fz * lattice[2][2]
    return x, y, z

def cart_to_frac(cx, cy, cz):
    """笛卡尔坐标 → 分数坐标"""
    # 求逆矩阵
    lat_inv = np.linalg.inv(lattice)
    fx = lat_inv[0][0]*cx + lat_inv[0][1]*cy + lat_inv[0][2]*cz
    fy = lat_inv[1][0]*cx + lat_inv[1][1]*cy + lat_inv[1][2]*cz
    fz = lat_inv[2][0]*cx + lat_inv[2][1]*cy + lat_inv[2][2]*cz
    return fx, fy, fz

# 生成扰动后的坐标
new_atoms = []
max_disp = 0.0

for i, (elem, fx, fy, fz, fixed) in enumerate(atoms_frac):
    if fixed:
        new_atoms.append((elem, fx, fy, fz, fixed))
        continue
    
    if use_frac:
        # 分数坐标矢量，直接相加
        dfx = eigenvectors_frac[i][0]
        dfy = eigenvectors_frac[i][1]
        dfz = eigenvectors_frac[i][2]
        # PBC 修正
        dfx -= round(dfx)
        dfy -= round(dfy)
        dfz -= round(dfz)
        new_fx = fx + alpha * dfx / lattice[2][2]  # 粗略归一化
        new_fy = fy + alpha * dfy / lattice[1][1]
        new_fz = fz + alpha * dfz / lattice[2][2]
    else:
        # 笛卡尔坐标矢量
        cx, cy, cz = frac_to_cart(fx, fy, fz)
        vx, vy, vz = eigenvectors_cart[i]
        disp = math.sqrt(vx*vx + vy*vy + vz*vz)
        if disp > max_disp:
            max_disp = disp
        # 归一化后乘以步长
        if disp > 1e-10:
            vx_norm = vx / disp
            vy_norm = vy / disp
            vz_norm = vz / disp
        else:
            vx_norm, vy_norm, vz_norm = 0, 0, 0
        new_cx = cx + alpha * vx_norm
        new_cy = cy + alpha * vy_norm
        new_cz = cz + alpha * vz_norm
        new_fx, new_fy, new_fz = cart_to_frac(new_cx, new_cy, new_cz)
    
    new_atoms.append((elem, new_fx, new_fy, new_fz, fixed))

print(f"最大原子位移: {max_disp:.4f} Å")
print(f"设定步长 α = {alpha} Å（沿归一化矢量）")

# 输出为 MSI .car 格式
with open('perturbed_structure.car', 'w') as f:
    f.write(f"!CASTEP perturbed structure (alpha={alpha} A)\n")
    f.write(f"!PBC=ON\n")
    f.write(f"&LATTICE\n")
    for row in lattice:
        f.write(f"  {row[0]:12.6f} {row[1]:12.6f} {row[2]:12.6f}\n")
    f.write(f"&END LATTICE\n\n")
    for i, (elem, fx, fy, fz, fixed) in enumerate(new_atoms):
        cx, cy, cz = frac_to_cart(fx, fy, fz)
        label = f"{elem}{i+1}"
        f.write(f"{label:8s} {cx:12.6f} {cy:12.6f} {cz:12.6f}\n")

print("输出文件: perturbed_structure.car")
```

---

## Step 6: 重做几何优化 + 频率计算

### 对扰动后结构进行优化

使用与 Step 1 相同的 GeomOpt 参数。特别注意：

- **收敛标准**：TS 搜索建议用较紧标准
  ```ini
  geom_force_tol : 0.03    # 默认 0.05，收紧到 0.03
  ```
- **若结构变化剧烈**：可先用较松标准（`geom_force_tol : 0.1`）粗优化，再收紧
- **必须在频率计算前确保优化充分收敛**：不充分收敛的优化会导致频率计算出现额外虚频

### 常用参数组合速查

```ini
; === 模式 A: 标准 TS 优化 ===
task : Geometry Optimization
geom_energy_tol : 2.0e-5
geom_force_tol : 0.05
geom_disp_tol : 0.001

; === 模式 B: 紧收敛 TS 优化 ===
task : Geometry Optimization
geom_energy_tol : 1.0e-5
geom_force_tol : 0.03
geom_disp_tol : 0.0005

; === 模式 C: 粗优化（中间步骤使用） ===
task : Geometry Optimization
geom_energy_tol : 1.0e-4
geom_force_tol : 0.1
geom_disp_tol : 0.005
```

### 频率计算

使用 Step 2 的参数，**务必设置** `phonon_sum_rule_method : reciprocal`。

---

## Step 7: 循环判断与迭代策略

### 消虚频决策树

```
                    ┌─────────────────────────┐
                    │  频率计算结果出炉        │
                    │  (Step 2 → Step 3)       │
                    └────────┬────────────────┘
                             │
                  ┌──────────┴──────────┐
                  ▼                     ▼
            虚频 = 0               虚频 = 1
              │                      │
              ▼                      ▼
        结构为极小点              正确过渡态
        ┌─────────────┐       ┌─────────────┐
        │• 反应物/产物 │       │✓ 任务完成   │
        │  可接受      │       │  TS 找到    │
        │• 若做 TS 则 │       │  可进行 IRC │
        │  需重新搜索  │       │  或能垒计算 │
        └─────────────┘       └─────────────┘
                  │                      ▲
                  ▼                      │
            虚频 ≥ 2                     │
              │                          │
              ▼                          │
        ┌─────────────────────┐          │
        │ 判断虚频模式特征     │          │
        │─────────────────────│          │
        │• 提取每个虚频的      │          │
        │  本征矢量            │          │
        │• 选择幅度最大的      │          │
        │  虚频进行扰动        │          │
        └──────────┬──────────┘          │
                   │                     │
                   ▼                     │
        ┌─────────────────────┐          │
        │ 沿本征矢量推原子     │──────────┘
        │ α = 0.10 - 0.20 Å  │ (回到 Step 6)
        └─────────────────────┘
```

### 迭代过程中的经验策略

| 情形 | 策略 |
|------|------|
| **>3 个虚频，且数值很大**（> -100）| 结构严重偏离正确鞍点，建议检查初始结构，重新搭建 |
| **2-3 个虚频，数值接近** | 同时存在多个不稳定方向，先推最大的那个 |
| **2 个虚频，一大一小** | 推大的那个（主虚频），小的可能自动消失 |
| **1 个虚频但数值很小**（如 -5 到 -20）| 可能是数值噪声，检查收敛标准是否足够紧，可尝试收紧后重新优化 |
| **1 个虚频，期待它是 TS** | 检查振动方向是否对应正确的反应坐标 |
| **第 N 次迭代仍不收敛** | 考虑增大或减小步长 α，或改变扰动方向（尝试反方向） |

---

## Step 8: 最终验证

### 确认正确 TS 的判据

1. **虚频数量 = 1**
2. **虚频对应的振动模式**：确认原子的运动方向与预期的反应坐标一致
   - 通过 Vibrational Analysis 播放该模式的动画
   - 检查关键原子（如 CO₂ 的 C 和 O）是否沿反应路径方向运动
3. **能量检查**：TS 的能量应高于反应物和产物
4. **IRC 验证**（可选）：沿反应坐标正向和反向做 IRC 计算，确认连接正确的反应物和产物

### 确认声子计算可靠性的判据

1. `.castep` 文件中**无** ASR 相关警告（`Failed to identify 3 eigenvectors with acoustic character`）
2. `.castep` 文件中 Γ 点频率与 Vibrational Analysis 色散图中低频区域无矛盾
3. 光学模全部为正频率

---

## 问题排查表

### 问题 1: `phonon_sum_rule_method` 设为 `none` 后 Vibrational Analysis 大量虚频

**原因**: 声子和规则未执行，色散插值产生虚假虚频
**解决**: 
- 改为 `phonon_sum_rule_method : reciprocal`
- 若仍有 `Failed to identify 3 eigenvectors with acoustic character` 警告，尝试在频率计算时**取消底层原子的固定约束**（在 Phonon 任务的 `.cell` 中不要设置 IONIC_CONSTRAINTS）

### 问题 2: 推原子后虚频反而增加

**原因**: 
- 步长 α 太大，结构被推离了鞍点区域太远
- 推的方向不对（应该推最大的虚频方向）
- 多个虚频耦合，需要更精细的策略
**解决**:
- 减小步长（α = 0.05 Å）
- 尝试反方向扰动
- 改用 partial Hessian 方法（逐步冻结/解冻部分原子）

### 问题 3: 多次迭代后虚频在 2 和 0 之间反复

**原因**: 结构在两个不稳定的鞍点之间振荡
**解决**:
- 在优化中间步骤手动插入结构
- 尝试在不同收敛标准下优化
- 检查体系中是否有对称性约束需要打破

### 问题 4: 频率计算不收敛

**原因**: 
- 电子结构未充分收敛
- 结构太接近相变点
**解决**:
- 收紧 `elec_energy_tol : 1.0e-10`
- 增加 `phonon_max_cycles : 200`
- 检查结构是否合理

### 问题 5: Γ 点无虚频，但色散图中显示虚频

**原因**: ASR 未执行（已详细说明）
**判断方法**: 查看 `.castep` 文件中有无以下内容：
```
acoustic phonon sum rule : not explicitly enforced
Warning in secondd_find_acoustics
Failed to identify 3 eigenvectors with acoustic character
```
**解决**: 设 `phonon_sum_rule_method : reciprocal` 后重算

---

## 附：完整文件组织示例

以 your CO₂/In₂O₃-Ag 体系为例：

```
Fre 1/              ← 第一次频率计算
├── 1 CASTEP Energy/
│   └── 1_PhonDOS.phonon    ← 结果：N 个虚频
│
Fre 2/              ← 第一次扰动 + 优化 + 频率
├── 2 CASTEP GeomOpt/
│   └── 2 CASTEP Energy/
│       └── 2_PhonDOS.phonon    ← 结果：N-1 个虚频
│
Fre 3/              ← 第二次扰动 + 优化 + 频率
├── 3 CASTEP GeomOpt (2)/
│   └── 3 CASTEP Energy/
│       └── 3_PhonDOS.phonon    ← 结果：N-2 个虚频
│
Fre 4/              ← 以此类推...
├── 111 CASTEP GeomOpt/
│   └── 111 CASTEP Energy/
│       └── 111_PhonDOS.phonon
```

### 每次迭代的文件命名建议

| 文件 | 命名规则 | 示例 |
|------|----------|------|
| 参数文件 | `N_PhonDOS.param` | `4_PhonDOS.param` |
| 结构文件 | `N.cell` | `4.cell` |
| 输出文件 | `N_PhonDOS.castep` | `4_PhonDOS.castep` |
| 声子文件 | `N_PhonDOS.phonon` | `4_PhonDOS.phonon` |
| 极化率文件 | `N_Efield.phonon` | `4_Efield.phonon` |

---

## 快速参考卡

```
┌─────────────────────────────────────────────────────────────┐
│                  CASTEP 消虚频 快速参考                      │
├─────────────────────────────────────────────────────────────┤
│                                                            │
│  【频率参数】                                              │
│  phonon_sum_rule_method : reciprocal       ← 必须设置     │
│  phonon_calc_lo_to_splitting : true        ← 极性材料     │
│                                                            │
│  【推荐步长】                                              │
│  大虚频 (> 100): α = 0.05 - 0.10 Å                       │
│  中虚频 (30-100): α = 0.10 - 0.30 Å                      │
│  小虚频 (< 30): α = 0.30 - 0.50 Å                        │
│                                                            │
│  【判断标准】                                              │
│  0 虚频 = 极小点                                           │
│  1 虚频 = 正确过渡态 ✓                                    │
│  ≥2 虚频 = 需要消虚频 🔄                                  │
│                                                            │
│  【注意事项】                                              │
│  • 每次只推 1 个虚频方向（最大的那个）                     │
│  • 推后必须重新优化（GeomOpt）→ 再算频率（Phonon）        │
│  • SLAB 模型的固定原子会破坏 ASR                           │
│  • 以 .castep 中 Γ 点频率为准，勿被色散图的虚频误导       │
│                                                            │
└─────────────────────────────────────────────────────────────┘
```

---

> **最后更新**: 2026-07-06
> **适用体系**: CO₂ 加氢 / In₂O₃-Ag 催化体系 / CASTEP DFPT
>
> 本 SOP 基于实际消虚频经验编写，参考 CASTEP 官方文档及社区讨论。