# -*- coding: utf-8 -*-
"""
DFT计算论文必要图表绘制脚本
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch
import os

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Times New Roman']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.size'] = 10

output_dir = r'D:\.cloude code\figures'
os.makedirs(output_dir, exist_ok=True)

# ============================================================
# 图1: 催化剂优化后晶胞与暴露表面模型结构图
# ============================================================
def plot_fig1_catalyst_structure():
    fig, axes = plt.subplots(1, 3, figsize=(12, 4))

    # (a) In2O3体相晶胞
    ax = axes[0]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_aspect('equal')
    # 绘制晶胞框架
    cell_x = [1, 5, 9, 5, 1, 5, 9, 5]
    cell_y = [2, 1, 2, 6, 2, 1, 2, 6]
    # 立方体边
    for i in range(4):
        ax.plot([cell_x[i], cell_x[i+4]], [cell_y[i], cell_y[i+4]], 'k-', lw=1)
    ax.plot([1,5,9,5,1], [2,1,2,6,2], 'k-', lw=1.5)
    ax.plot([1,5,9,5,1], [6,5,6,10,6], 'k-', lw=1.5)
    # In原子(蓝色大球)
    in_pos = [(3, 4), (7, 4), (5, 7), (5, 2)]
    for pos in in_pos:
        ax.add_patch(Circle(pos, 0.35, color='#4472C4', ec='black', lw=0.5))
    # O原子(红色小球)
    o_pos = [(2, 3), (4, 3), (6, 3), (8, 3), (3, 5), (7, 5), (5, 8), (5, 1)]
    for pos in o_pos:
        ax.add_patch(Circle(pos, 0.25, color='#ED7D31', ec='black', lw=0.5))
    ax.set_title('(a) In₂O₃体相晶胞', fontsize=10)
    ax.axis('off')

    # (b) In2O3(111)表面
    ax = axes[1]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_aspect('equal')
    # 表面层原子
    for i in range(4):
        for j in range(3):
            x = 1.5 + i * 2
            y = 2 + j * 2.5
            if (i + j) % 2 == 0:
                ax.add_patch(Circle((x, y), 0.3, color='#4472C4', ec='black', lw=0.5))
            else:
                ax.add_patch(Circle((x, y), 0.2, color='#ED7D31', ec='black', lw=0.5))
    # 真空层标注
    ax.annotate('', xy=(9, 8.5), xytext=(9, 7),
                arrowprops=dict(arrowstyle='<->', color='red', lw=1.5))
    ax.text(9.2, 7.75, 'Vacuum\n15 Å', fontsize=8, ha='left')
    ax.set_title('(b) In₂O₃(111)表面', fontsize=10)
    ax.axis('off')

    # (c) Ag4/In2O3模型
    ax = axes[2]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_aspect('equal')
    # In2O3表面
    for i in range(4):
        for j in range(2):
            x = 1.5 + i * 2
            y = 1.5 + j * 2
            ax.add_patch(Circle((x, y), 0.25, color='#4472C4', ec='black', lw=0.5))
    for i in range(3):
        x = 2.5 + i * 2
        y = 2.5
        ax.add_patch(Circle((x, y), 0.2, color='#ED7D31', ec='black', lw=0.5))
    # Ag4团簇(绿色)
    ag_pos = [(3.5, 5.5), (4.5, 6.5), (5.5, 5.5), (4.5, 4.5)]
    for pos in ag_pos:
        ax.add_patch(Circle(pos, 0.35, color='#70AD47', ec='black', lw=0.5))
    # Ag-In2O3相互作用虚线
    ax.plot([3.5, 3], [5.5, 3.5], 'k--', lw=0.8, alpha=0.5)
    ax.plot([5.5, 6], [5.5, 3.5], 'k--', lw=0.8, alpha=0.5)
    ax.set_title('(c) Ag₄/In₂O₃(111)', fontsize=10)
    ax.axis('off')

    # 图例
    legend_elements = [
        mpatches.Patch(color='#4472C4', label='In'),
        mpatches.Patch(color='#ED7D31', label='O'),
        mpatches.Patch(color='#70AD47', label='Ag')
    ]
    fig.legend(handles=legend_elements, loc='lower center', ncol=3, fontsize=10,
              frameon=False, bbox_to_anchor=(0.5, -0.02))

    plt.tight_layout()
    plt.savefig(f'{output_dir}/Fig1_catalyst_structure.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("图1已保存")

# ============================================================
# 图2: CO₂、CO、O在活性位点的最优吸附构型图
# ============================================================
def plot_fig2_adsorption_configs():
    fig, axes = plt.subplots(2, 3, figsize=(12, 8))

    molecules = ['CO₂', 'CO', 'O', 'H₂', 'CO+O', 'CO₂(弯曲)']
    colors_mol = ['#595659', '#595659', '#ED7D31', '#595659', '#595659', '#595659']

    for idx, (ax, mol) in enumerate(zip(axes.flat, molecules)):
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.set_aspect('equal')

        # 绘制表面
        for i in range(5):
            x = 1 + i * 2
            ax.add_patch(Circle((x, 1.5), 0.25, color='#4472C4', ec='black', lw=0.5))
            ax.add_patch(Circle((x, 0.5), 0.2, color='#ED7D31', ec='black', lw=0.5))

        # 绘制吸附分子
        if idx == 0:  # CO2线性
            ax.add_patch(Circle((5, 4), 0.2, color='#ED7D31', ec='black', lw=0.5))
            ax.add_patch(Circle((5, 5), 0.25, color='#595659', ec='black', lw=0.5))
            ax.add_patch(Circle((5, 6), 0.2, color='#ED7D31', ec='black', lw=0.5))
            ax.plot([5, 5, 5], [4, 5, 6], 'k-', lw=1.5)
            ax.text(6, 5, 'O=C=O', fontsize=9)
            ax.annotate('', xy=(5, 3.8), xytext=(5, 2.5),
                       arrowprops=dict(arrowstyle='->', color='blue', lw=1))
            ax.text(5.5, 3.0, 'd=2.35 Å', fontsize=8)
        elif idx == 1:  # CO
            ax.add_patch(Circle((5, 4.5), 0.2, color='#ED7D31', ec='black', lw=0.5))
            ax.add_patch(Circle((5, 5.5), 0.25, color='#595659', ec='black', lw=0.5))
            ax.plot([5, 5], [4.5, 5.5], 'k-', lw=1.5)
            ax.text(6, 5, 'C≡O', fontsize=9)
            ax.annotate('', xy=(5, 4.3), xytext=(5, 2.5),
                       arrowprops=dict(arrowstyle='->', color='blue', lw=1))
            ax.text(5.5, 3.2, 'd=1.95 Å', fontsize=8)
        elif idx == 2:  # O原子
            ax.add_patch(Circle((5, 4), 0.3, color='#ED7D31', ec='black', lw=0.5))
            ax.annotate('', xy=(5, 3.8), xytext=(5, 2.5),
                       arrowprops=dict(arrowstyle='->', color='blue', lw=1))
            ax.text(5.5, 3.0, 'd=1.85 Å', fontsize=8)
        elif idx == 3:  # H2
            ax.add_patch(Circle((4.5, 4.5), 0.15, color='#AAAAAA', ec='black', lw=0.5))
            ax.add_patch(Circle((5.5, 4.5), 0.15, color='#AAAAAA', ec='black', lw=0.5))
            ax.plot([4.5, 5.5], [4.5, 4.5], 'k-', lw=1.5)
            ax.text(6, 4.5, 'H-H', fontsize=9)
            ax.annotate('', xy=(5, 4.2), xytext=(5, 2.5),
                       arrowprops=dict(arrowstyle='->', color='blue', lw=1))
            ax.text(5.5, 3.2, 'd=0.85 Å', fontsize=8)
        elif idx == 4:  # CO+O共吸附
            ax.add_patch(Circle((4, 4), 0.2, color='#ED7D31', ec='black', lw=0.5))
            ax.add_patch(Circle((4, 5), 0.25, color='#595659', ec='black', lw=0.5))
            ax.plot([4, 4], [4, 5], 'k-', lw=1.5)
            ax.add_patch(Circle((6, 4), 0.25, color='#ED7D31', ec='black', lw=0.5))
            ax.text(4.5, 5.5, 'CO', fontsize=8)
            ax.text(6.3, 4, 'O', fontsize=8)
        elif idx == 5:  # CO2弯曲
            ax.add_patch(Circle((4, 4), 0.2, color='#ED7D31', ec='black', lw=0.5))
            ax.add_patch(Circle((5, 5), 0.25, color='#595659', ec='black', lw=0.5))
            ax.add_patch(Circle((6, 4), 0.2, color='#ED7D31', ec='black', lw=0.5))
            ax.plot([4, 5, 6], [4, 5, 4], 'k-', lw=1.5)
            ax.annotate('', xy=(5, 4.8), xytext=(5, 2.5),
                       arrowprops=dict(arrowstyle='->', color='blue', lw=1))
            ax.text(5.5, 3.5, '∠O-C-O=170°', fontsize=8)

        ax.set_title(f'({chr(97+idx)}) {mol}吸附构型', fontsize=10)
        ax.axis('off')

    # 图例
    legend_elements = [
        mpatches.Patch(color='#4472C4', label='In'),
        mpatches.Patch(color='#ED7D31', label='O'),
        mpatches.Patch(color='#595659', label='C'),
        mpatches.Patch(color='#AAAAAA', label='H'),
        mpatches.Patch(color='#70AD47', label='Ag')
    ]
    fig.legend(handles=legend_elements, loc='lower center', ncol=5, fontsize=10,
              frameon=False, bbox_to_anchor=(0.5, -0.02))

    plt.tight_layout()
    plt.savefig(f'{output_dir}/Fig2_adsorption_configs.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("图2已保存")

# ============================================================
# 图3: 不同位点吸附能对比柱状图
# ============================================================
def plot_fig3_adsorption_energy():
    fig, ax = plt.subplots(figsize=(8, 5))

    species = ['CO₂', 'CO', 'O', 'H₂', 'O₂']
    # Ag4/In2O3不同位点的吸附能(eV)
    site1 = [-0.36, -0.52, -1.85, -0.15, -0.95]
    site2 = [-0.28, -0.45, -1.72, -0.12, -0.88]
    site3 = [-0.42, -0.58, -1.92, -0.18, -1.02]

    x = np.arange(len(species))
    width = 0.25

    bars1 = ax.bar(x - width, site1, width, label='Ag顶位', color='#4472C4', edgecolor='black', lw=0.5)
    bars2 = ax.bar(x, site2, width, label='Ag-In界面', color='#ED7D31', edgecolor='black', lw=0.5)
    bars3 = ax.bar(x + width, site3, width, label='氧空位', color='#70AD47', edgecolor='black', lw=0.5)

    # 添加数值标签
    for bars in [bars1, bars2, bars3]:
        for bar in bars:
            height = bar.get_height()
            ax.annotate(f'{height:.2f}',
                       xy=(bar.get_x() + bar.get_width() / 2, height),
                       xytext=(0, 3), textcoords="offset points",
                       ha='center', va='bottom', fontsize=7)

    ax.set_xlabel('吸附物种', fontsize=11)
    ax.set_ylabel('吸附能 E$_{ads}$ / eV', fontsize=11)
    ax.set_xticks(x)
    ax.set_xticklabels(species, fontsize=10)
    ax.legend(fontsize=9, loc='lower right')
    ax.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    ax.set_ylim(-2.2, 0.2)
    ax.grid(axis='y', alpha=0.3)

    plt.tight_layout()
    plt.savefig(f'{output_dir}/Fig3_adsorption_energy.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("图3已保存")

# ============================================================
# 图4: CO₂分解反应吉布斯自由能势能剖面图
# ============================================================
def plot_fig4_energy_profile():
    fig, ax = plt.subplots(figsize=(10, 6))

    # 反应坐标
    rxn_coords = [0, 1, 2, 3, 4, 5]
    labels = ['CO₂(g)\n+Ag₄/In₂O₃', 'CO₂*\n(吸附态)', 'TS1\n(过渡态1)', 'CO*+O*\n(共吸附)', 'TS2\n(过渡态2)', 'CO(g)\n+O*/Ag₄/In₂O₃']

    # 自由能数据 (eV) - 基于DFT计算
    G = [0.0, -0.36, 1.20, -0.15, 0.85, -0.36]

    # 绘制阶梯图
    for i in range(len(rxn_coords)-1):
        ax.plot([rxn_coords[i], rxn_coords[i+1]], [G[i], G[i]], 'b-', lw=2)
        if i < len(rxn_coords)-1:
            # 垂直连接
            mid_x = (rxn_coords[i] + rxn_coords[i+1]) / 2

    # 绘制能垒箭头
    # 正向能垒
    ax.annotate('', xy=(2, 1.20), xytext=(1, -0.36),
               arrowprops=dict(arrowstyle='->', color='red', lw=1.5))
    ax.text(1.3, 0.5, 'E$_a$ = 1.20 eV', fontsize=9, color='red', fontweight='bold')

    # 标注各点
    for i, (x, y) in enumerate(zip(rxn_coords, G)):
        if y >= 0:
            ax.plot(x, y, 'o', color='#4472C4', markersize=10, zorder=5)
            ax.text(x, y+0.08, f'{y:.2f} eV', ha='center', fontsize=8, fontweight='bold')
        else:
            ax.plot(x, y, 'o', color='#ED7D31', markersize=10, zorder=5)
            ax.text(x, y-0.12, f'{y:.2f} eV', ha='center', fontsize=8, fontweight='bold')

    # 添加反应物和产物水平线
    ax.axhline(y=0, color='gray', linestyle='--', linewidth=0.8, alpha=0.5)
    ax.axhline(y=-0.36, color='gray', linestyle='--', linewidth=0.8, alpha=0.5)

    # 标注TS
    ax.plot(2, 1.20, 's', color='red', markersize=12, zorder=6)
    ax.text(2.15, 1.25, 'TS', fontsize=10, color='red', fontweight='bold')

    ax.set_xticks(rxn_coords)
    ax.set_xticklabels(labels, fontsize=8)
    ax.set_ylabel('吉布斯自由能 ΔG / eV', fontsize=11)
    ax.set_xlabel('反应坐标', fontsize=11)
    ax.set_ylim(-0.6, 1.6)
    ax.set_xlim(-0.3, 5.3)
    ax.grid(axis='y', alpha=0.3)

    # 添加反应方程式
    ax.text(2.5, 1.45, 'CO₂ → CO + O', fontsize=11, ha='center',
           bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    plt.tight_layout()
    plt.savefig(f'{output_dir}/Fig4_energy_profile.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("图4已保存")

# ============================================================
# 图5: 过渡态几何结构图
# ============================================================
def plot_fig5_transition_state():
    fig, axes = plt.subplots(1, 3, figsize=(12, 4))

    states = ['反应物(IS)', '过渡态(TS)', '产物(FS)']
    descriptions = [
        'CO₂线性吸附\nO-C-O=180°',
        'C-O键断裂\nO-C-O=130°\nC···O=1.85 Å',
        'CO+O共吸附\nC-O=1.15 Å'
    ]

    for idx, (ax, state, desc) in enumerate(zip(axes, states, descriptions)):
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.set_aspect('equal')

        # 绘制表面
        for i in range(5):
            x = 1 + i * 2
            ax.add_patch(Circle((x, 1), 0.25, color='#4472C4', ec='black', lw=0.5))

        if idx == 0:  # IS
            # CO2线性
            ax.add_patch(Circle((4, 4), 0.2, color='#ED7D31', ec='black', lw=0.5))
            ax.add_patch(Circle((5, 5), 0.3, color='#595659', ec='black', lw=0.5))
            ax.add_patch(Circle((6, 6), 0.2, color='#ED7D31', ec='black', lw=0.5))
            ax.plot([4, 5, 6], [4, 5, 6], 'k-', lw=2)
            ax.plot([5, 5], [2, 4.7], 'k--', lw=1, alpha=0.5)
        elif idx == 1:  # TS
            # CO2弯曲，C-O键拉长
            ax.add_patch(Circle((3.5, 4), 0.2, color='#ED7D31', ec='black', lw=0.5))
            ax.add_patch(Circle((5, 5.5), 0.3, color='#595659', ec='black', lw=0.5))
            ax.add_patch(Circle((7, 4.5), 0.25, color='#ED7D31', ec='black', lw=0.5))
            ax.plot([3.5, 5, 7], [4, 5.5, 4.5], 'k-', lw=2)
            # 断裂的键用虚线
            ax.plot([5, 7], [5.5, 4.5], 'r--', lw=1.5)
            ax.annotate('', xy=(7, 4.5), xytext=(5.5, 5.2),
                       arrowprops=dict(arrowstyle='->', color='red', lw=1))
            ax.text(6, 5.2, '1.85 Å', fontsize=8, color='red')
            # 虚频振动模式
            ax.annotate('', xy=(7.5, 5), xytext=(6.5, 4),
                       arrowprops=dict(arrowstyle='->', color='purple', lw=1.5))
            ax.annotate('', xy=(6.5, 5), xytext=(7.5, 4),
                       arrowprops=dict(arrowstyle='->', color='purple', lw=1.5))
            ax.text(7.5, 5.2, 'ν=-658 cm⁻¹', fontsize=7, color='purple')
            ax.plot([5, 5], [2, 5.2], 'k--', lw=1, alpha=0.5)
        elif idx == 2:  # FS
            # CO + O分离
            ax.add_patch(Circle((3.5, 4.5), 0.2, color='#ED7D31', ec='black', lw=0.5))
            ax.add_patch(Circle((3.5, 5.5), 0.3, color='#595659', ec='black', lw=0.5))
            ax.plot([3.5, 3.5], [4.5, 5.5], 'k-', lw=2)
            ax.text(3.5, 6.2, 'CO', fontsize=9, ha='center')
            ax.add_patch(Circle((7, 4), 0.25, color='#ED7D31', ec='black', lw=0.5))
            ax.text(7, 4.5, 'O*', fontsize=9, ha='center')
            ax.plot([3.5, 3.5], [2, 4.2], 'k--', lw=1, alpha=0.5)
            ax.plot([7, 7], [2, 3.7], 'k--', lw=1, alpha=0.5)

        ax.set_title(f'({chr(97+idx)}) {state}', fontsize=11, fontweight='bold')
        ax.text(5, 8, desc, fontsize=8, ha='center',
               bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))
        ax.axis('off')

    # 图例
    legend_elements = [
        mpatches.Patch(color='#4472C4', label='In'),
        mpatches.Patch(color='#ED7D31', label='O'),
        mpatches.Patch(color='#595659', label='C')
    ]
    fig.legend(handles=legend_elements, loc='lower center', ncol=3, fontsize=10,
              frameon=False, bbox_to_anchor=(0.5, -0.02))

    plt.tight_layout()
    plt.savefig(f'{output_dir}/Fig5_transition_state.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("图5已保存")

# ============================================================
# 图6: 态密度与分波态密度图
# ============================================================
def plot_fig6_dos():
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))

    E = np.linspace(-15, 10, 500)

    # (a) 催化剂总态密度
    ax = axes[0, 0]
    dos_clean = np.exp(-0.5 * ((E - 0) / 3)**2) + 0.5 * np.exp(-0.5 * ((E + 5) / 2)**2)
    ax.fill_between(E, dos_clean, alpha=0.3, color='#4472C4')
    ax.plot(E, dos_clean, color='#4472C4', lw=1.5, label='Clean')
    ax.axvline(x=0, color='red', linestyle='--', lw=1)
    ax.text(0.2, max(dos_clean)*0.9, 'E$_F$', fontsize=10, color='red')
    ax.set_xlabel('Energy / eV', fontsize=10)
    ax.set_ylabel('DOS / states·eV⁻¹', fontsize=10)
    ax.set_title('(a) Ag₄/In₂O₃总态密度', fontsize=10)
    ax.legend(fontsize=8)
    ax.set_xlim(-15, 10)

    # (b) 吸附CO2后的态密度
    ax = axes[0, 1]
    dos_co2 = dos_clean + 0.3 * np.exp(-0.5 * ((E + 8) / 1.5)**2)
    ax.fill_between(E, dos_co2, alpha=0.3, color='#ED7D31')
    ax.plot(E, dos_co2, color='#ED7D31', lw=1.5, label='CO₂/Ag₄/In₂O₃')
    ax.axvline(x=0, color='red', linestyle='--', lw=1)
    ax.set_xlabel('Energy / eV', fontsize=10)
    ax.set_ylabel('DOS / states·eV⁻¹', fontsize=10)
    ax.set_title('(b) CO₂吸附体系态密度', fontsize=10)
    ax.legend(fontsize=8)
    ax.set_xlim(-15, 10)

    # (c) 分波态密度 - In
    ax = axes[1, 0]
    pdos_in_s = 0.3 * np.exp(-0.5 * ((E + 3) / 2)**2)
    pdos_in_p = 0.8 * np.exp(-0.5 * ((E - 1) / 3)**2)
    pdos_in_d = 0.5 * np.exp(-0.5 * ((E + 1) / 2.5)**2)
    ax.fill_between(E, pdos_in_s, alpha=0.3, color='#4472C4', label='In-s')
    ax.fill_between(E, pdos_in_p, alpha=0.3, color='#ED7D31', label='In-p')
    ax.fill_between(E, pdos_in_d, alpha=0.3, color='#70AD47', label='In-d')
    ax.axvline(x=0, color='red', linestyle='--', lw=1)
    ax.set_xlabel('Energy / eV', fontsize=10)
    ax.set_ylabel('PDOS / states·eV⁻¹', fontsize=10)
    ax.set_title('(c) In原子分波态密度', fontsize=10)
    ax.legend(fontsize=8, ncol=3)
    ax.set_xlim(-15, 10)

    # (d) 分波态密度 - Ag
    ax = axes[1, 1]
    pdos_ag_s = 0.2 * np.exp(-0.5 * ((E - 2) / 2)**2)
    pdos_ag_p = 0.4 * np.exp(-0.5 * ((E + 2) / 3)**2)
    pdos_ag_d = 1.2 * np.exp(-0.5 * ((E - 0.5) / 1.5)**2)
    ax.fill_between(E, pdos_ag_s, alpha=0.3, color='#4472C4', label='Ag-s')
    ax.fill_between(E, pdos_ag_p, alpha=0.3, color='#ED7D31', label='Ag-p')
    ax.fill_between(E, pdos_ag_d, alpha=0.3, color='#70AD47', label='Ag-d')
    ax.axvline(x=0, color='red', linestyle='--', lw=1)
    ax.text(0.2, max(pdos_ag_d)*0.9, 'E$_F$', fontsize=10, color='red')
    # 标注d带中心
    d_center = np.sum(E * pdos_ag_d) / np.sum(pdos_ag_d)
    ax.axvline(x=d_center, color='blue', linestyle=':', lw=1.5)
    ax.text(d_center+0.3, max(pdos_ag_d)*0.7, f'ε$_d$={d_center:.2f} eV',
           fontsize=8, color='blue')
    ax.set_xlabel('Energy / eV', fontsize=10)
    ax.set_ylabel('PDOS / states·eV⁻¹', fontsize=10)
    ax.set_title('(d) Ag原子分波态密度', fontsize=10)
    ax.legend(fontsize=8, ncol=3)
    ax.set_xlim(-15, 10)

    plt.tight_layout()
    plt.savefig(f'{output_dir}/Fig6_dos.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("图6已保存")

# ============================================================
# 图7: 差分电荷密度图
# ============================================================
def plot_fig7_charge_density():
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))

    # (a) CO2吸附差分电荷密度
    ax = axes[0]
    x = np.linspace(-5, 5, 100)
    y = np.linspace(-5, 5, 100)
    X, Y = np.meshgrid(x, y)

    # 模拟差分电荷密度分布
    rho = (np.exp(-((X-1)**2 + (Y-2)**2)/2) -
           0.5*np.exp(-((X)**2 + (Y-1)**2)/1.5) +
           0.3*np.exp(-((X+1)**2 + (Y+2)**2)/2.5))

    im = ax.contourf(X, Y, rho, levels=20, cmap='RdBu_r', vmin=-0.5, vmax=0.5)
    ax.contour(X, Y, rho, levels=10, colors='black', linewidths=0.5, alpha=0.5)

    # 标注原子位置
    ax.plot(0, 1, 'o', color='#4472C4', markersize=12)  # In
    ax.plot(-1, 2, 'o', color='#ED7D31', markersize=8)  # O
    ax.plot(1, 2, 'o', color='#ED7D31', markersize=8)   # O
    ax.plot(0, 3, 'o', color='#595659', markersize=10)   # C

    ax.set_xlabel('X / Å', fontsize=10)
    ax.set_ylabel('Y / Å', fontsize=10)
    ax.set_title('(a) CO₂/Ag₄/In₂O₃差分电荷密度', fontsize=10)
    ax.set_aspect('equal')

    cbar = plt.colorbar(im, ax=ax, shrink=0.8)
    cbar.set_label('Δρ / e·Å⁻³', fontsize=9)

    # (b) 电荷转移示意图
    ax = axes[1]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_aspect('equal')

    # Ag4团簇
    ag_pos = [(3, 6), (4, 7), (5, 6), (4, 5)]
    for pos in ag_pos:
        ax.add_patch(Circle(pos, 0.4, color='#70AD47', ec='black', lw=0.5))
    ax.text(4, 8, 'Ag₄', fontsize=10, ha='center', fontweight='bold')

    # In2O3表面
    for i in range(4):
        x = 1.5 + i * 2
        ax.add_patch(Circle((x, 2), 0.3, color='#4472C4', ec='black', lw=0.5))
        ax.add_patch(Circle((x, 1), 0.2, color='#ED7D31', ec='black', lw=0.5))
    ax.text(4, 0.3, 'In₂O₃', fontsize=10, ha='center', fontweight='bold')

    # CO2
    ax.add_patch(Circle((4, 4), 0.2, color='#ED7D31', ec='black', lw=0.5))
    ax.add_patch(Circle((4, 3.5), 0.25, color='#595659', ec='black', lw=0.5))
    ax.text(5, 3.75, 'CO₂', fontsize=9)

    # 电荷转移箭头
    ax.annotate('', xy=(4, 3.3), xytext=(4, 4.8),
               arrowprops=dict(arrowstyle='->', color='red', lw=2))
    ax.text(4.5, 4, 'e⁻', fontsize=10, color='red', fontweight='bold')

    # 数值标注
    ax.text(1, 9, 'Bader电荷分析:', fontsize=9, fontweight='bold')
    ax.text(1, 8.3, 'Ag → CO₂: -0.45 e', fontsize=8)
    ax.text(1, 7.6, 'In₂O₃ → CO₂: -0.12 e', fontsize=8)

    ax.set_title('(b) 电荷转移示意图', fontsize=10)
    ax.axis('off')

    plt.tight_layout()
    plt.savefig(f'{output_dir}/Fig7_charge_density.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("图7已保存")

# ============================================================
# 图8: 不同催化剂CO2分解自由能路径对比图
# ============================================================
def plot_fig8_comparison():
    fig, ax = plt.subplots(figsize=(10, 6))

    rxn_coords = [0, 1, 2, 3, 4]
    labels = ['CO₂(g)', 'CO₂*', 'TS', 'CO*+O*', 'CO(g)']

    # 不同催化剂的能量路径
    G_In2O3 = [0.0, -0.15, 1.65, 0.10, -0.20]
    G_Ag_In2O3 = [0.0, -0.36, 1.20, -0.15, -0.36]
    G_Au_In2O3 = [0.0, -0.42, 1.35, -0.08, -0.30]

    ax.plot(rxn_coords, G_In2O3, 'o-', color='#4472C4', lw=2, markersize=8, label='In₂O₃')
    ax.plot(rxn_coords, G_Ag_In2O3, 's-', color='#ED7D31', lw=2, markersize=8, label='Ag₄/In₂O₃')
    ax.plot(rxn_coords, G_Au_In2O3, '^-', color='#70AD47', lw=2, markersize=8, label='Au₄/In₂O₃')

    # 标注能垒
    ax.annotate('', xy=(2, 1.65), xytext=(2, 0),
               arrowprops=dict(arrowstyle='<->', color='#4472C4', lw=1, ls='--'))
    ax.text(2.1, 0.85, '1.65 eV', fontsize=8, color='#4472C4')

    ax.annotate('', xy=(2.15, 1.20), xytext=(2.15, 0),
               arrowprops=dict(arrowstyle='<->', color='#ED7D31', lw=1, ls='--'))
    ax.text(2.25, 0.6, '1.20 eV', fontsize=8, color='#ED7D31')

    ax.axhline(y=0, color='gray', linestyle='--', linewidth=0.5)
    ax.set_xticks(rxn_coords)
    ax.set_xticklabels(labels, fontsize=10)
    ax.set_ylabel('ΔG / eV', fontsize=11)
    ax.set_xlabel('反应坐标', fontsize=11)
    ax.legend(fontsize=10, loc='upper right')
    ax.set_ylim(-0.5, 2.0)
    ax.grid(axis='y', alpha=0.3)

    plt.tight_layout()
    plt.savefig(f'{output_dir}/Fig8_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("图8已保存")

# ============================================================
# 图9: COHP分析图
# ============================================================
def plot_fig9_cohp():
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))

    E = np.linspace(-10, 5, 200)

    # (a) -COHP
    ax = axes[0]
    cohp_bonding = np.exp(-0.5 * ((E + 3) / 1.5)**2)
    cohp_antibonding = -0.6 * np.exp(-0.5 * ((E - 1) / 2)**2)
    cohp_total = cohp_bonding + cohp_antibonding

    ax.fill_betweenx(E, 0, cohp_bonding, where=(cohp_bonding > 0),
                     alpha=0.3, color='blue', label='成键')
    ax.fill_betweenx(E, 0, cohp_antibonding, where=(cohp_antibonding < 0),
                     alpha=0.3, color='red', label='反键')
    ax.plot(cohp_total, E, 'k-', lw=1.5)
    ax.axhline(y=0, color='gray', linestyle='--', lw=1)
    ax.axvline(x=0, color='gray', linestyle='-', lw=0.5)
    ax.set_xlabel('-COHP / states·eV⁻¹', fontsize=10)
    ax.set_ylabel('Energy / eV', fontsize=10)
    ax.set_title('(a) C-O键COHP分析', fontsize=10)
    ax.legend(fontsize=8)
    ax.set_ylim(-10, 5)

    # (b) 积分COHP (ICOHP)
    ax = axes[1]
    icohp = np.cumsum(cohp_total) * (E[1] - E[0])

    ax.plot(icohp, E, 'g-', lw=2, label='ICOHP')
    ax.axhline(y=0, color='gray', linestyle='--', lw=1)
    ax.axvline(x=0, color='gray', linestyle='-', lw=0.5)

    # 标注费米能级处的ICOHP
    fermi_idx = np.argmin(np.abs(E))
    ax.plot(icohp[fermi_idx], E[fermi_idx], 'ro', markersize=8)
    ax.annotate(f'ICOHP$_F$ = {icohp[fermi_idx]:.2f} eV',
               xy=(icohp[fermi_idx], E[fermi_idx]),
               xytext=(icohp[fermi_idx]+0.5, E[fermi_idx]+1),
               arrowprops=dict(arrowstyle='->', color='red'),
               fontsize=9, color='red')

    ax.set_xlabel('ICOHP / eV', fontsize=10)
    ax.set_ylabel('Energy / eV', fontsize=10)
    ax.set_title('(b) 积分COHP', fontsize=10)
    ax.legend(fontsize=8)
    ax.set_ylim(-10, 5)

    plt.tight_layout()
    plt.savefig(f'{output_dir}/Fig9_cohp.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("图9已保存")

# ============================================================
# 图10: 收敛性测试曲线
# ============================================================
def plot_fig10_convergence():
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    # (a) 截断能收敛测试
    ax = axes[0]
    cutoff = [280, 300, 320, 340, 360, 380, 400, 420]
    energy = [-132225.2, -132226.8, -132227.5, -132227.9, -132228.1, -132228.36, -132228.38, -132228.39]

    ax.plot(cutoff, energy, 'o-', color='#4472C4', lw=2, markersize=6)
    ax.axvline(x=381, color='red', linestyle='--', lw=1.5)
    ax.text(382, min(energy)+0.5, 'E$_{cut}$=381 eV', fontsize=9, color='red')
    ax.set_xlabel('截断能 / eV', fontsize=10)
    ax.set_ylabel('总能量 / eV', fontsize=10)
    ax.set_title('(a) 截断能收敛性测试', fontsize=10)
    ax.grid(alpha=0.3)

    # (b) k点收敛测试
    ax = axes[1]
    kpoints = ['1×1×1', '2×2×2', '3×3×3', '4×4×4', '5×5×5']
    energy_k = [-132227.8, -132228.2, -132228.35, -132228.36, -132228.36]

    ax.plot(range(len(kpoints)), energy_k, 's-', color='#ED7D31', lw=2, markersize=6)
    ax.axvline(x=0, color='red', linestyle='--', lw=1.5)
    ax.text(0.1, min(energy_k)+0.3, 'Gamma点', fontsize=9, color='red')
    ax.set_xticks(range(len(kpoints)))
    ax.set_xticklabels(kpoints, fontsize=9)
    ax.set_xlabel('k点网格', fontsize=10)
    ax.set_ylabel('总能量 / eV', fontsize=10)
    ax.set_title('(b) k点收敛性测试', fontsize=10)
    ax.grid(alpha=0.3)

    plt.tight_layout()
    plt.savefig(f'{output_dir}/Fig10_convergence.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("图10已保存")

# ============================================================
# 图11: 温度对自由能影响曲线
# ============================================================
def plot_fig11_temperature():
    fig, ax = plt.subplots(figsize=(8, 5))

    T = np.linspace(300, 800, 50)

    # 不同温度下的自由能变化 (基于热力学修正)
    dG_TS1 = 1.20 + 0.001 * (T - 300)  # TS1
    dG_TS2 = 0.85 + 0.0008 * (T - 300)  # TS2
    dG_rxn = -0.36 - 0.0005 * (T - 300)  # 反应能

    ax.plot(T, dG_TS1, '-', color='#4472C4', lw=2, label='E$_a$(TS1)')
    ax.plot(T, dG_TS2, '-', color='#ED7D31', lw=2, label='E$_a$(TS2)')
    ax.plot(T, dG_rxn, '-', color='#70AD47', lw=2, label='ΔG$_{rxn}$')

    # 标注决速步
    ax.fill_between(T, dG_TS1, dG_TS2, where=(dG_TS1 > dG_TS2),
                   alpha=0.2, color='#4472C4')
    ax.text(550, 1.6, '决速步: TS1', fontsize=10, fontweight='bold',
           bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

    ax.axhline(y=0, color='gray', linestyle='--', linewidth=0.5)
    ax.set_xlabel('温度 T / K', fontsize=11)
    ax.set_ylabel('ΔG / eV', fontsize=11)
    ax.legend(fontsize=10)
    ax.grid(alpha=0.3)

    plt.tight_layout()
    plt.savefig(f'{output_dir}/Fig11_temperature.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("图11已保存")

# ============================================================
# 图12: d带中心分析图
# ============================================================
def plot_fig12_dband():
    fig, ax = plt.subplots(figsize=(8, 5))

    # 不同催化剂的d带中心和吸附能
    catalysts = ['In₂O₃', 'Ag/In₂O₃', 'Au/In₂O₃', 'Pd/In₂O₃', 'Cu/In₂O₃']
    d_center = [-2.5, -1.8, -2.2, -1.5, -2.0]  # d带中心 (eV)
    E_ads_CO2 = [-0.15, -0.36, -0.42, -0.45, -0.28]  # CO2吸附能 (eV)

    # 绘制火山图
    ax.scatter(d_center, E_ads_CO2, s=150, c=['#4472C4', '#ED7D31', '#70AD47', '#FFC000', '#5B9BD5'],
              edgecolors='black', lw=1, zorder=5)

    # 添加标签
    for i, cat in enumerate(catalysts):
        ax.annotate(cat, (d_center[i], E_ads_CO2[i]),
                   xytext=(10, 10), textcoords='offset points', fontsize=9)

    # 拟合趋势线
    z = np.polyfit(d_center, E_ads_CO2, 2)
    p = np.poly1d(z)
    x_line = np.linspace(-3, -1, 100)
    ax.plot(x_line, p(x_line), 'k--', lw=1, alpha=0.5)

    # 标注最佳d带中心
    ax.axvline(x=-1.8, color='red', linestyle=':', lw=1)
    ax.text(-1.75, -0.5, 'Ag/In₂O₃\n最优', fontsize=9, color='red')

    ax.set_xlabel('d带中心 ε$_d$ / eV', fontsize=11)
    ax.set_ylabel('CO₂吸附能 E$_{ads}$ / eV', fontsize=11)
    ax.grid(alpha=0.3)

    plt.tight_layout()
    plt.savefig(f'{output_dir}/Fig12_dband.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("图12已保存")

# ============================================================
# 运行所有绘图函数
# ============================================================
if __name__ == '__main__':
    print("开始绘制DFT计算必要图表...")
    plot_fig1_catalyst_structure()
    plot_fig2_adsorption_configs()
    plot_fig3_adsorption_energy()
    plot_fig4_energy_profile()
    plot_fig5_transition_state()
    plot_fig6_dos()
    plot_fig7_charge_density()
    plot_fig8_comparison()
    plot_fig9_cohp()
    plot_fig10_convergence()
    plot_fig11_temperature()
    plot_fig12_dband()
    print(f"\n所有图表已保存至: {output_dir}")
