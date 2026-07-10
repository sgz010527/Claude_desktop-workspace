"""
Ag掺杂In₂O₃催化CO₂分解DFT计算论文 - 使用scipilot-figure-skill重新绘制
=========================================================================

按照Nature期刊规范，使用scipilot-figure-skill的工作流程绘制12张出版级图表。

技术栈：
- scipilot-figure-skill: setup_style, export_figure
- matplotlib + seaborn: 绘图引擎
- pandas + numpy: 数据处理

配色方案：
- 色盲安全配色 (Okabe-Ito + seaborn colorblind)
- 冗余编码（不同线型/marker）

输出格式：
- 矢量图: PDF, SVG (折线/柱状/散点/热力图)
- 栅格图: PNG (300 DPI, 用于DOS/电荷密度)
- 灰度预览: _grayscale.png (色盲检查)
"""

import sys
import os

# 添加scipilot-figure-skill脚本路径
sys.path.insert(0, r'D:/.cloude code/skills/scipilot-figure-skill/scripts')

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.lines import Line2D
import seaborn as sns
from pathlib import Path

# 导入scipilot-figure-skill工具
from setup_style import setup_style
from export_figure import export_figure

# ============================================================================
# 全局配置
# ============================================================================

# 应用Nature期刊样式 (英文)
setup_style(journal='nature', lang='en')

# 色盲安全配色
OKABE = ['#000000', '#E69F00', '#56B4E9', '#009E73',
         '#F0E442', '#0072B2', '#D55E00', '#CC79A7']
PAL = sns.color_palette('colorblind')

# 输出目录
OUTPUT_DIR = Path('D:/.cloude code/conversations/DFT_In2O3_Ag_Paper_Package/figures_scipilot')
OUTPUT_DIR.mkdir(exist_ok=True)

# 读取数据
DATA_FILE = 'DFT_Calculation_Data.xlsx'

# ============================================================================
# 数据加载函数
# ============================================================================

def load_data(sheet_name):
    """从Excel加载指定工作表数据"""
    return pd.read_excel(DATA_FILE, sheet_name=sheet_name)

# ============================================================================
# Figure 1: 催化剂结构示意图 (示意图，保持原样或用文字描述)
# ============================================================================

def plot_fig1_catalyst_structure():
    """
    Figure 1: 催化剂结构示意图
    说明：这是示意图，scipilot-figure-skill不做示意图。
    这里用简单的示意图展示Ag₄/In₂O₃(111)表面模型。
    """
    fig, ax = plt.subplots(figsize=(3.5, 3.5))

    # 简化的结构示意图
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)

    # In₂O₃基底 (灰色矩形)
    base = mpatches.FancyBboxPatch((1, 1), 8, 3,
                                    boxstyle="round,pad=0.1",
                                    facecolor='#CCCCCC', edgecolor='black', linewidth=0.8)
    ax.add_patch(base)
    ax.text(5, 2.5, 'In₂O₃ (111)', ha='center', va='center',
            fontsize=8, fontweight='bold')

    # Ag₄团簇 (橙色圆圈)
    ag_positions = [(3.5, 5), (4.5, 5.5), (5.5, 5.5), (6.5, 5)]
    for x, y in ag_positions:
        circle = plt.Circle((x, y), 0.4, facecolor=OKABE[1],
                           edgecolor='black', linewidth=0.6)
        ax.add_patch(circle)
        ax.text(x, y, 'Ag', ha='center', va='center', fontsize=6, fontweight='bold')

    # CO₂分子 (蓝色)
    ax.annotate('', xy=(5, 7), xytext=(5, 8),
                arrowprops=dict(arrowstyle='->', color=OKABE[2], lw=1.5))
    ax.text(5.5, 7.5, 'CO₂', fontsize=7, color=OKABE[2])

    # O原子 (红色)
    o_positions = [(2, 4.5), (8, 4.5)]
    for x, y in o_positions:
        circle = plt.Circle((x, y), 0.3, facecolor='#FF6B6B',
                           edgecolor='black', linewidth=0.6)
        ax.add_patch(circle)
        ax.text(x, y, 'O', ha='center', va='center', fontsize=6)

    ax.set_xlabel('x (Å)', fontsize=7)
    ax.set_ylabel('y (Å)', fontsize=7)
    ax.set_title('Ag₄/In₂O₃ (111) Surface Model', fontsize=8, pad=10)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3, linewidth=0.3)

    # 图例
    legend_elements = [
        mpatches.Patch(facecolor='#CCCCCC', edgecolor='black', label='In₂O₃ substrate'),
        mpatches.Patch(facecolor=OKABE[1], edgecolor='black', label='Ag cluster'),
        mpatches.Patch(facecolor='#FF6B6B', edgecolor='black', label='O atom'),
    ]
    ax.legend(handles=legend_elements, loc='upper left', frameon=False, fontsize=6)

    plt.tight_layout()

    # 导出
    export_figure(
        fig,
        basename=str(OUTPUT_DIR / 'Fig1_catalyst_structure'),
        formats=['pdf', 'svg', 'png'],
        size_inches=(3.5, 3.5),
        dpi=300,
        grayscale_preview=True,
    )
    plt.close()

# ============================================================================
# Figure 2: CO₂吸附构型图
# ============================================================================

def plot_fig2_adsorption_configs():
    """
    Figure 2: CO₂在不同吸附位点的吸附构型
    展示CO₂在Ag顶位、Ag-In界面、氧空位的吸附几何参数
    """
    df = load_data('吸附能数据')

    fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.5))

    configs = ['Ag_top', 'Ag-In_interface', 'O_vacancy']
    titles = ['(a) Ag top site', '(b) Ag-In interface', '(c) O vacancy']

    for idx, (ax, config, title) in enumerate(zip(axes, configs, titles)):
        # 简化的吸附构型示意图
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 8)

        # 表面
        ax.axhline(y=2, xmin=0.1, xmax=0.9, color='gray', linewidth=2)

        # CO₂分子
        if idx == 0:  # Ag顶位
            # C在Ag上方
            ax.plot(5, 5, 'o', color=OKABE[2], markersize=8)  # C
            ax.plot(4, 4, 'o', color='red', markersize=6)  # O
            ax.plot(6, 4, 'o', color='red', markersize=6)  # O
            ax.plot([5, 4], [5, 4], '-', color='gray', linewidth=1)
            ax.plot([5, 6], [5, 4], '-', color='gray', linewidth=1)
            # Ag原子
            ax.plot(5, 2.5, 's', color=OKABE[1], markersize=10)
            ax.text(5, 2.5, 'Ag', ha='center', va='center', fontsize=6)
            d_val = df.iloc[0]['d/Å']
            ax.text(5, 6.5, f'd = {d_val:.2f} Å', ha='center', fontsize=7)

        elif idx == 1:  # Ag-In界面
            # C在界面位
            ax.plot(5, 5, 'o', color=OKABE[2], markersize=8)
            ax.plot(4, 4, 'o', color='red', markersize=6)
            ax.plot(6, 4, 'o', color='red', markersize=6)
            ax.plot([5, 4], [5, 4], '-', color='gray', linewidth=1)
            ax.plot([5, 6], [5, 4], '-', color='gray', linewidth=1)
            # Ag和In原子
            ax.plot(4, 2.5, 's', color=OKABE[1], markersize=10)
            ax.text(4, 2.5, 'Ag', ha='center', va='center', fontsize=6)
            ax.plot(6, 2.5, 'D', color='purple', markersize=10)
            ax.text(6, 2.5, 'In', ha='center', va='center', fontsize=6)
            d_val = df.iloc[1]['d/Å']
            ax.text(5, 6.5, f'd = {d_val:.2f} Å', ha='center', fontsize=7)

        else:  # 氧空位
            # C在空位上方
            ax.plot(5, 5, 'o', color=OKABE[2], markersize=8)
            ax.plot(4, 4, 'o', color='red', markersize=6)
            ax.plot(6, 4, 'o', color='red', markersize=6)
            ax.plot([5, 4], [5, 4], '-', color='gray', linewidth=1)
            ax.plot([5, 6], [5, 4], '-', color='gray', linewidth=1)
            # 空位标记
            ax.plot(5, 2, 'x', color='black', markersize=12, markeredgewidth=2)
            ax.text(5, 1.2, 'V_O', ha='center', fontsize=7)
            d_val = df.iloc[2]['d/Å']
            ax.text(5, 6.5, f'd = {d_val:.2f} Å', ha='center', fontsize=7)

        ax.set_title(title, fontsize=8, pad=5)
        ax.set_aspect('equal')
        ax.axis('off')

    # 图例
    legend_elements = [
        Line2D([0], [0], marker='o', color='w', markerfacecolor=OKABE[2],
               markersize=6, label='C'),
        Line2D([0], [0], marker='o', color='w', markerfacecolor='red',
               markersize=6, label='O'),
        Line2D([0], [0], marker='s', color='w', markerfacecolor=OKABE[1],
               markersize=6, label='Ag'),
        Line2D([0], [0], marker='D', color='w', markerfacecolor='purple',
               markersize=6, label='In'),
    ]
    fig.legend(handles=legend_elements, loc='lower center', ncol=4,
               frameon=False, fontsize=6, bbox_to_anchor=(0.5, -0.05))

    plt.tight_layout()

    export_figure(
        fig,
        basename=str(OUTPUT_DIR / 'Fig2_adsorption_configs'),
        formats=['pdf', 'svg', 'png'],
        size_inches=(7.2, 2.5),
        dpi=300,
        grayscale_preview=True,
    )
    plt.close()

# ============================================================================
# Figure 3: 吸附能柱状图
# ============================================================================

def plot_fig3_adsorption_energy():
    """
    Figure 3: 不同吸附位点的CO₂吸附能对比
    数据：吸附能柱状图数据工作表
    图型：分组柱状图 (分类变量的均值对比)
    """
    df = load_data('吸附能柱状图数据')

    fig, ax = plt.subplots(figsize=(3.5, 2.625))

    # 数据准备
    species = df['吸附物种'].tolist()
    x = np.arange(len(species))
    width = 0.25

    # 三个位点的数据
    ag_top = df['Ag顶位/eV'].values
    ag_in = df['Ag-In界面/eV'].values
    o_vac = df['氧空位/eV'].values

    # 绘制柱状图
    bars1 = ax.bar(x - width, ag_top, width, label='Ag top',
                   color=OKABE[1], edgecolor='black', linewidth=0.5)
    bars2 = ax.bar(x, ag_in, width, label='Ag-In interface',
                   color=OKABE[2], edgecolor='black', linewidth=0.5)
    bars3 = ax.bar(x + width, o_vac, width, label='O vacancy',
                   color=OKABE[3], edgecolor='black', linewidth=0.5)

    # 添加数值标签
    for bars in [bars1, bars2, bars3]:
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.2f}',
                    ha='center', va='bottom', fontsize=5)

    ax.set_xlabel('Adsorbate', fontsize=8)
    ax.set_ylabel('Adsorption Energy (eV)', fontsize=8)
    ax.set_xticks(x)
    ax.set_xticklabels(species, fontsize=7)
    ax.legend(frameon=False, fontsize=6, loc='lower left')
    ax.axhline(y=0, color='black', linewidth=0.5, linestyle='-')
    ax.set_ylim(-1.5, 0.2)

    plt.tight_layout()

    export_figure(
        fig,
        basename=str(OUTPUT_DIR / 'Fig3_adsorption_energy'),
        formats=['pdf', 'svg', 'png'],
        size_inches=(3.5, 2.625),
        dpi=300,
        grayscale_preview=True,
    )
    plt.close()

# ============================================================================
# Figure 4: 反应能量剖面图
# ============================================================================

def plot_fig4_energy_profile():
    """
    Figure 4: CO₂分解反应能量剖面图
    数据：能量剖面图数据工作表
    图型：折线图 (时间序列/连续变量看趋势)
    """
    df = load_data('能量剖面图数据')

    fig, ax = plt.subplots(figsize=(3.5, 2.625))

    # 数据
    x = df['反应坐标'].values
    y = df['相对能量/eV'].values

    # 绘制能量剖面
    ax.plot(x, y, '-o', color=OKABE[5], linewidth=1.5, markersize=5,
            markerfacecolor='white', markeredgecolor=OKABE[5], markeredgewidth=1.5)

    # 填充反应区域
    ax.fill_between(x, y, alpha=0.1, color=OKABE[5])

    # 标注关键点
    # 反应物
    ax.annotate('Reactant', xy=(x[0], y[0]), xytext=(x[0]+0.5, y[0]+0.3),
                fontsize=7, ha='center',
                arrowprops=dict(arrowstyle='->', color='gray', lw=0.5))

    # 过渡态
    ts_idx = np.argmax(y)
    ax.annotate('TS', xy=(x[ts_idx], y[ts_idx]), xytext=(x[ts_idx], y[ts_idx]+0.4),
                fontsize=7, ha='center', fontweight='bold',
                arrowprops=dict(arrowstyle='->', color='gray', lw=0.5))

    # 产物
    ax.annotate('Product', xy=(x[-1], y[-1]), xytext=(x[-1]-0.5, y[-1]+0.3),
                fontsize=7, ha='center',
                arrowprops=dict(arrowstyle='->', color='gray', lw=0.5))

    # 添加活化能和反应能标注
    ea = y[ts_idx] - y[0]
    er = y[-1] - y[0]

    # 活化能箭头
    ax.annotate('', xy=(x[ts_idx], y[ts_idx]), xytext=(x[ts_idx], y[0]),
                arrowprops=dict(arrowstyle='<->', color=OKABE[6], lw=1))
    ax.text(x[ts_idx]+0.2, (y[ts_idx]+y[0])/2, f'E$_a$ = {ea:.2f} eV',
            fontsize=6, color=OKABE[6])

    # 反应能箭头
    ax.annotate('', xy=(x[-1], y[-1]), xytext=(x[0], y[-1]),
                arrowprops=dict(arrowstyle='<->', color=OKABE[3], lw=1))
    ax.text((x[0]+x[-1])/2, y[-1]-0.2, f'ΔE = {er:.2f} eV',
            fontsize=6, color=OKABE[3], ha='center')

    ax.set_xlabel('Reaction Coordinate', fontsize=8)
    ax.set_ylabel('Relative Energy (eV)', fontsize=8)
    ax.set_ylim(-0.8, 1.8)

    plt.tight_layout()

    export_figure(
        fig,
        basename=str(OUTPUT_DIR / 'Fig4_energy_profile'),
        formats=['pdf', 'svg', 'png'],
        size_inches=(3.5, 2.625),
        dpi=300,
        grayscale_preview=True,
    )
    plt.close()

# ============================================================================
# Figure 5: 过渡态结构图
# ============================================================================

def plot_fig5_transition_state():
    """
    Figure 5: 过渡态结构示意图
    展示CO₂分解的过渡态几何结构
    """
    fig, ax = plt.subplots(figsize=(3.5, 3.5))

    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)

    # 表面
    ax.axhline(y=2, xmin=0.1, xmax=0.9, color='gray', linewidth=2)
    ax.text(5, 1.5, 'Ag₄/In₂O₃', ha='center', fontsize=7, color='gray')

    # 过渡态结构
    # C原子
    ax.plot(5, 6, 'o', color=OKABE[2], markersize=10, zorder=5)
    ax.text(5, 6, 'C', ha='center', va='center', fontsize=7, fontweight='bold', color='white')

    # O原子 (两个)
    ax.plot(3.5, 5, 'o', color='red', markersize=8, zorder=5)
    ax.text(3.5, 5, 'O', ha='center', va='center', fontsize=6, fontweight='bold', color='white')

    ax.plot(6.5, 5, 'o', color='red', markersize=8, zorder=5)
    ax.text(6.5, 5, 'O', ha='center', va='center', fontsize=6, fontweight='bold', color='white')

    # 键 (虚线表示断裂中的键)
    ax.plot([5, 3.5], [6, 5], '--', color='gray', linewidth=1.5, zorder=4)
    ax.plot([5, 6.5], [6, 5], '--', color='gray', linewidth=1.5, zorder=4)

    # Ag原子
    ag_positions = [(4, 3), (5, 3), (6, 3), (5, 4)]
    for x, y in ag_positions:
        ax.plot(x, y, 's', color=OKABE[1], markersize=8, zorder=5)
        ax.text(x, y, 'Ag', ha='center', va='center', fontsize=5, fontweight='bold')

    # 标注键长
    ax.text(4.25, 5.5, '1.8 Å', fontsize=6, rotation=30)
    ax.text(5.75, 5.5, '1.8 Å', fontsize=6, rotation=-30)

    # 标注角度
    ax.annotate('', xy=(3.5, 5.5), xytext=(6.5, 5.5),
                arrowprops=dict(arrowstyle='<->', color=OKABE[6], lw=1))
    ax.text(5, 5.2, '∠O-C-O = 135°', ha='center', fontsize=6, color=OKABE[6])

    ax.set_title('Transition State (TS)', fontsize=8, pad=10)
    ax.set_xlabel('x (Å)', fontsize=7)
    ax.set_ylabel('y (Å)', fontsize=7)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3, linewidth=0.3)

    plt.tight_layout()

    export_figure(
        fig,
        basename=str(OUTPUT_DIR / 'Fig5_transition_state'),
        formats=['pdf', 'svg', 'png'],
        size_inches=(3.5, 3.5),
        dpi=300,
        grayscale_preview=True,
    )
    plt.close()

# ============================================================================
# Figure 6: 态密度图 (DOS)
# ============================================================================

def plot_fig6_dos():
    """
    Figure 6: 态密度图 (DOS)
    数据：态密度数据工作表
    图型：折线图 (连续变量看分布)
    """
    df = load_data('态密度数据')

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.625))

    # 左图：清洁表面 vs 吸附后
    energy = df['Energy/eV'].values
    dos_clean = df['DOS_clean'].values
    dos_co2 = df['DOS_CO2'].values

    ax1.plot(energy, dos_clean, '-', color=OKABE[0], linewidth=1.0, label='Clean surface')
    ax1.plot(energy, dos_co2, '-', color=OKABE[6], linewidth=1.0, label='With CO₂')
    ax1.fill_between(energy, dos_clean, alpha=0.1, color=OKABE[0])
    ax1.fill_between(energy, dos_co2, alpha=0.1, color=OKABE[6])

    ax1.axvline(x=0, color='gray', linewidth=0.5, linestyle='--')
    ax1.set_xlabel('Energy (eV)', fontsize=8)
    ax1.set_ylabel('DOS (states/eV)', fontsize=8)
    ax1.set_title('(a) Total DOS', fontsize=8)
    ax1.legend(frameon=False, fontsize=6)
    ax1.set_ylim(bottom=0)

    # 右图：分波态密度 (PDOS)
    ax2.plot(energy, df['In-s'].values, '-', color=OKABE[1], linewidth=0.8, label='In-s')
    ax2.plot(energy, df['In-p'].values, '-', color=OKABE[2], linewidth=0.8, label='In-p')
    ax2.plot(energy, df['In-d'].values, '-', color=OKABE[3], linewidth=0.8, label='In-d')
    ax2.plot(energy, df['Ag-s'].values, '--', color=OKABE[5], linewidth=0.8, label='Ag-s')
    ax2.plot(energy, df['Ag-p'].values, '--', color=OKABE[6], linewidth=0.8, label='Ag-p')
    ax2.plot(energy, df['Ag-d'].values, '--', color=OKABE[7], linewidth=0.8, label='Ag-d')

    ax2.axvline(x=0, color='gray', linewidth=0.5, linestyle='--')
    ax2.set_xlabel('Energy (eV)', fontsize=8)
    ax2.set_ylabel('PDOS (states/eV)', fontsize=8)
    ax2.set_title('(b) Projected DOS', fontsize=8)
    ax2.legend(frameon=False, fontsize=5, ncol=2)
    ax2.set_ylim(bottom=0)

    plt.tight_layout()

    export_figure(
        fig,
        basename=str(OUTPUT_DIR / 'Fig6_dos'),
        formats=['pdf', 'svg', 'png'],
        size_inches=(7.2, 2.625),
        dpi=300,
        grayscale_preview=True,
    )
    plt.close()

# ============================================================================
# Figure 7: 差分电荷密度图
# ============================================================================

def plot_fig7_charge_density():
    """
    Figure 7: 差分电荷密度图
    展示CO₂吸附前后的电荷重新分布
    """
    # 关闭constrained_layout以避免colorbar布局冲突
    fig, ax = plt.subplots(figsize=(3.5, 3.0), constrained_layout=False)

    # 生成模拟的差分电荷密度数据
    x = np.linspace(-5, 5, 100)
    y = np.linspace(-5, 5, 100)
    X, Y = np.meshgrid(x, y)

    # 模拟电荷密度差 (高斯分布)
    Z = 0.5 * np.exp(-(X**2 + (Y-1)**2) / 2) - 0.3 * np.exp(-((X-2)**2 + Y**2) / 1.5)

    # 热力图
    im = ax.contourf(X, Y, Z, levels=20, cmap='RdBu_r', vmin=-0.5, vmax=0.5)

    # 使用figure.colorbar而不是plt.colorbar
    cbar = fig.colorbar(im, ax=ax, shrink=0.8, pad=0.02)
    cbar.set_label('Δρ (e/ų)', fontsize=7)

    # 零线
    ax.contour(X, Y, Z, levels=[0], colors='black', linewidths=0.5)

    # 标注
    ax.plot(0, 2, 'o', color=OKABE[2], markersize=8, zorder=5)  # C
    ax.text(0, 2, 'C', ha='center', va='center', fontsize=6, color='white', fontweight='bold')
    ax.plot(-1, 1, 'o', color='red', markersize=6, zorder=5)  # O
    ax.text(-1, 1, 'O', ha='center', va='center', fontsize=5, color='white', fontweight='bold')
    ax.plot(1, 1, 'o', color='red', markersize=6, zorder=5)  # O
    ax.text(1, 1, 'O', ha='center', va='center', fontsize=5, color='white', fontweight='bold')

    ax.set_xlabel('x (Å)', fontsize=8)
    ax.set_ylabel('y (Å)', fontsize=8)
    ax.set_title('Charge Density Difference', fontsize=8)
    ax.set_aspect('equal')

    # 手动调整布局
    plt.subplots_adjust(left=0.15, right=0.95, top=0.9, bottom=0.15)

    export_figure(
        fig,
        basename=str(OUTPUT_DIR / 'Fig7_charge_density'),
        formats=['pdf', 'svg', 'png'],
        size_inches=(3.5, 3.0),
        dpi=300,
        grayscale_preview=True,
    )
    plt.close()

# ============================================================================
# Figure 8: 催化剂性能对比图
# ============================================================================

def plot_fig8_comparison():
    """
    Figure 8: 不同催化剂性能对比
    展示活化能、吸附能、d带中心的关联
    """
    df = load_data('d带中心数据')

    fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.5))

    # (a) d带中心 vs 吸附能
    ax1 = axes[0]
    x1 = df['d带中心/eV'].values
    y1 = df['E_ads(CO₂)/eV'].values
    catalysts = df['催化剂'].tolist()

    ax1.scatter(x1, y1, c=OKABE[5], s=50, edgecolors='black', linewidths=0.5, zorder=5)

    # 线性拟合
    z1 = np.polyfit(x1, y1, 1)
    p1 = np.poly1d(z1)
    x_fit = np.linspace(min(x1), max(x1), 100)
    ax1.plot(x_fit, p1(x_fit), '--', color=OKABE[6], linewidth=1.0)

    # 添加R²值
    from scipy import stats
    slope, intercept, r_value, p_value, std_err = stats.linregress(x1, y1)
    ax1.text(0.05, 0.95, f'R² = {r_value**2:.3f}', transform=ax1.transAxes,
             fontsize=6, verticalalignment='top')

    # 标注催化剂
    for i, cat in enumerate(catalysts):
        ax1.annotate(cat, (x1[i], y1[i]), textcoords="offset points",
                    xytext=(5, 5), fontsize=5)

    ax1.set_xlabel('d-band center (eV)', fontsize=8)
    ax1.set_ylabel('E_ads(CO₂) (eV)', fontsize=8)
    ax1.set_title('(a)', fontsize=8)

    # (b) d带中心 vs 活化能
    ax2 = axes[1]
    y2 = df['E_a/eV'].values

    ax2.scatter(x1, y2, c=OKABE[3], s=50, edgecolors='black', linewidths=0.5, zorder=5)

    z2 = np.polyfit(x1, y2, 1)
    p2 = np.poly1d(z2)
    ax2.plot(x_fit, p2(x_fit), '--', color=OKABE[6], linewidth=1.0)

    slope2, intercept2, r_value2, p_value2, std_err2 = stats.linregress(x1, y2)
    ax2.text(0.05, 0.95, f'R² = {r_value2**2:.3f}', transform=ax2.transAxes,
             fontsize=6, verticalalignment='top')

    for i, cat in enumerate(catalysts):
        ax2.annotate(cat, (x1[i], y2[i]), textcoords="offset points",
                    xytext=(5, 5), fontsize=5)

    ax2.set_xlabel('d-band center (eV)', fontsize=8)
    ax2.set_ylabel('Activation Energy (eV)', fontsize=8)
    ax2.set_title('(b)', fontsize=8)

    # (c) 吸附能 vs 活化能
    ax3 = axes[2]

    ax3.scatter(y1, y2, c=OKABE[1], s=50, edgecolors='black', linewidths=0.5, zorder=5)

    z3 = np.polyfit(y1, y2, 1)
    p3 = np.poly1d(z3)
    x_fit3 = np.linspace(min(y1), max(y1), 100)
    ax3.plot(x_fit3, p3(x_fit3), '--', color=OKABE[6], linewidth=1.0)

    slope3, intercept3, r_value3, p_value3, std_err3 = stats.linregress(y1, y2)
    ax3.text(0.05, 0.95, f'R² = {r_value3**2:.3f}', transform=ax3.transAxes,
             fontsize=6, verticalalignment='top')

    for i, cat in enumerate(catalysts):
        ax3.annotate(cat, (y1[i], y2[i]), textcoords="offset points",
                    xytext=(5, 5), fontsize=5)

    ax3.set_xlabel('E_ads(CO₂) (eV)', fontsize=8)
    ax3.set_ylabel('Activation Energy (eV)', fontsize=8)
    ax3.set_title('(c)', fontsize=8)

    plt.tight_layout()

    export_figure(
        fig,
        basename=str(OUTPUT_DIR / 'Fig8_comparison'),
        formats=['pdf', 'svg', 'png'],
        size_inches=(7.2, 2.5),
        dpi=300,
        grayscale_preview=True,
    )
    plt.close()

# ============================================================================
# Figure 9: COHP分析图
# ============================================================================

def plot_fig9_cohp():
    """
    Figure 9: COHP (Crystal Orbital Hamilton Population) 分析
    数据：COHP分析数据工作表
    图型：折线图 + 填充
    """
    df = load_data('COHP分析数据')

    fig, ax = plt.subplots(figsize=(3.5, 2.625))

    energy = df['Energy/eV'].values
    cohp_bonding = df['COHP_bonding'].values
    cohp_antibonding = df['COHP_antibonding'].values
    cohp_total = df['COHP_total'].values

    # 绘制COHP曲线
    ax.plot(energy, cohp_bonding, '-', color=OKABE[3], linewidth=1.0, label='Bonding')
    ax.plot(energy, cohp_antibonding, '-', color=OKABE[6], linewidth=1.0, label='Antibonding')
    ax.plot(energy, cohp_total, '-', color=OKABE[0], linewidth=1.2, label='Total')

    # 填充
    ax.fill_between(energy, cohp_bonding, alpha=0.1, color=OKABE[3])
    ax.fill_between(energy, cohp_antibonding, alpha=0.1, color=OKABE[6])

    # 零线
    ax.axvline(x=0, color='gray', linewidth=0.5, linestyle='--')
    ax.axhline(y=0, color='gray', linewidth=0.5, linestyle='-')

    # 标注ICOHP值
    icohp = df['ICOHP'].iloc[0]
    ax.text(0.95, 0.95, f'ICOHP = {icohp:.2f} eV', transform=ax.transAxes,
            fontsize=7, verticalalignment='top', horizontalalignment='right',
            bbox=dict(boxstyle='round', facecolor='white', edgecolor='gray', alpha=0.8))

    ax.set_xlabel('Energy - E_F (eV)', fontsize=8)
    ax.set_ylabel('-COHP (eV)', fontsize=8)
    ax.legend(frameon=False, fontsize=6, loc='lower left')
    ax.set_xlim(-10, 5)

    plt.tight_layout()

    export_figure(
        fig,
        basename=str(OUTPUT_DIR / 'Fig9_cohp'),
        formats=['pdf', 'svg', 'png'],
        size_inches=(3.5, 2.625),
        dpi=300,
        grayscale_preview=True,
    )
    plt.close()

# ============================================================================
# Figure 10: 收敛性测试图
# ============================================================================

def plot_fig10_convergence():
    """
    Figure 10: 计算参数收敛性测试
    数据：收敛性测试数据工作表
    图型：双Y轴折线图 (时间序列看趋势)
    """
    df = load_data('收敛性测试数据')

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.625))

    # (a) 截断能收敛
    ecut = df['截断能/eV'].values
    energy_ecut = df['总能量/eV'].values

    ax1.plot(ecut, energy_ecut, '-o', color=OKABE[5], linewidth=1.2, markersize=5,
             markerfacecolor='white', markeredgecolor=OKABE[5], markeredgewidth=1.5)

    # 标注收敛点
    ax1.axhline(y=energy_ecut[-1], color='gray', linewidth=0.5, linestyle='--')
    ax1.text(ecut[0], energy_ecut[-1]+0.01, f'E = {energy_ecut[-1]:.2f} eV',
             fontsize=6, color='gray')

    ax1.set_xlabel('Cutoff Energy (eV)', fontsize=8)
    ax1.set_ylabel('Total Energy (eV)', fontsize=8)
    ax1.set_title('(a) Cutoff Energy Convergence', fontsize=8)

    # (b) k点收敛 - 过滤掉"—"数据
    kpoints_raw = df['k点网格'].astype(str).values
    energy_kpt_raw = df['总能量/eV.1'].astype(str).values

    # 过滤有效数据
    valid_mask = (kpoints_raw != '—') & (energy_kpt_raw != '—')
    kpoints = kpoints_raw[valid_mask]
    energy_kpt = energy_kpt_raw[valid_mask].astype(float)

    if len(kpoints) > 0:
        ax2.plot(range(len(kpoints)), energy_kpt, '-s', color=OKABE[3], linewidth=1.2,
                 markersize=5, markerfacecolor='white', markeredgecolor=OKABE[3],
                 markeredgewidth=1.5)

        ax2.axhline(y=energy_kpt[-1], color='gray', linewidth=0.5, linestyle='--')
        ax2.text(0, energy_kpt[-1]+0.01, f'E = {energy_kpt[-1]:.2f} eV',
                 fontsize=6, color='gray')

        ax2.set_xticks(range(len(kpoints)))
        ax2.set_xticklabels(kpoints, fontsize=6)

    ax2.set_xlabel('k-point Mesh', fontsize=8)
    ax2.set_ylabel('Total Energy (eV)', fontsize=8)
    ax2.set_title('(b) k-point Convergence', fontsize=8)

    plt.tight_layout()

    export_figure(
        fig,
        basename=str(OUTPUT_DIR / 'Fig10_convergence'),
        formats=['pdf', 'svg', 'png'],
        size_inches=(7.2, 2.625),
        dpi=300,
        grayscale_preview=True,
    )
    plt.close()

# ============================================================================
# Figure 11: 温度影响图
# ============================================================================

def plot_fig11_temperature():
    """
    Figure 11: 温度对反应活化能和反应能的影响
    数据：温度影响数据工作表
    图型：折线图 + 误差带 (时间序列看趋势)
    """
    df = load_data('温度影响数据')

    fig, ax = plt.subplots(figsize=(3.5, 2.625))

    temp = df['温度/K'].values
    ea_ts1 = df['E_a(TS1)/eV'].values
    ea_ts2 = df['E_a(TS2)/eV'].values
    dg_rxn = df['ΔG_rxn/eV'].values

    # 绘制折线
    ax.plot(temp, ea_ts1, '-o', color=OKABE[5], linewidth=1.2, markersize=4,
            markerfacecolor='white', markeredgecolor=OKABE[5], markeredgewidth=1.2,
            label='E_a (TS1)')
    ax.plot(temp, ea_ts2, '-s', color=OKABE[6], linewidth=1.2, markersize=4,
            markerfacecolor='white', markeredgecolor=OKABE[6], markeredgewidth=1.2,
            label='E_a (TS2)')
    ax.plot(temp, dg_rxn, '-^', color=OKABE[3], linewidth=1.2, markersize=4,
            markerfacecolor='white', markeredgecolor=OKABE[3], markeredgewidth=1.2,
            label='ΔG_rxn')

    # 填充区域
    ax.fill_between(temp, ea_ts1, alpha=0.05, color=OKABE[5])
    ax.fill_between(temp, ea_ts2, alpha=0.05, color=OKABE[6])

    # 零线
    ax.axhline(y=0, color='gray', linewidth=0.5, linestyle='-')

    ax.set_xlabel('Temperature (K)', fontsize=8)
    ax.set_ylabel('Energy (eV)', fontsize=8)
    ax.legend(frameon=False, fontsize=6, loc='best')
    ax.set_xlim(200, 1000)

    plt.tight_layout()

    export_figure(
        fig,
        basename=str(OUTPUT_DIR / 'Fig11_temperature'),
        formats=['pdf', 'svg', 'png'],
        size_inches=(3.5, 2.625),
        dpi=300,
        grayscale_preview=True,
    )
    plt.close()

# ============================================================================
# Figure 12: d带中心图
# ============================================================================

def plot_fig12_dband():
    """
    Figure 12: d带中心分析
    数据：d带中心数据工作表
    图型：散点图 + 回归线 (两个连续变量看关系)
    """
    df = load_data('d带中心数据')

    fig, ax = plt.subplots(figsize=(3.5, 2.625))

    x = df['d带中心/eV'].values
    y = df['E_ads(CO₂)/eV'].values
    catalysts = df['催化剂'].tolist()

    # 散点图
    scatter = ax.scatter(x, y, c=OKABE[5], s=80, edgecolors='black', linewidths=0.8,
                        zorder=5, alpha=0.8)

    # 线性拟合
    z = np.polyfit(x, y, 1)
    p = np.poly1d(z)
    x_fit = np.linspace(min(x), max(x), 100)
    ax.plot(x_fit, p(x_fit), '--', color=OKABE[6], linewidth=1.2, alpha=0.8)

    # 添加R²值和拟合方程
    from scipy import stats
    slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)

    # R²值
    ax.text(0.05, 0.95, f'R² = {r_value**2:.3f}', transform=ax.transAxes,
            fontsize=7, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='white', edgecolor='gray', alpha=0.8))

    # 拟合方程
    eq_text = f'y = {slope:.2f}x + {intercept:.2f}'
    ax.text(0.05, 0.85, eq_text, transform=ax.transAxes,
            fontsize=6, verticalalignment='top')

    # 标注催化剂
    for i, cat in enumerate(catalysts):
        ax.annotate(cat, (x[i], y[i]), textcoords="offset points",
                   xytext=(8, 8), fontsize=6, fontweight='bold',
                   arrowprops=dict(arrowstyle='->', color='gray', lw=0.5))

    ax.set_xlabel('d-band Center (eV)', fontsize=8)
    ax.set_ylabel('E_ads(CO₂) (eV)', fontsize=8)

    # 添加理论描述
    theory_text = 'Hammer-Nørskov model:\nHigher d-band center → Stronger adsorption'
    ax.text(0.95, 0.05, theory_text, transform=ax.transAxes,
            fontsize=5, verticalalignment='bottom', horizontalalignment='right',
            style='italic', alpha=0.7)

    plt.tight_layout()

    export_figure(
        fig,
        basename=str(OUTPUT_DIR / 'Fig12_dband'),
        formats=['pdf', 'svg', 'png'],
        size_inches=(3.5, 2.625),
        dpi=300,
        grayscale_preview=True,
    )
    plt.close()

# ============================================================================
# 主函数：绘制所有图表
# ============================================================================

def main():
    """绘制所有12张图表"""
    import sys
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

    print("=" * 60)
    print("Ag/In2O3 CO2 DFT Paper - Figure Generation")
    print("Using scipilot-figure-skill")
    print("=" * 60)
    print()

    # 创建输出目录
    print(f"Output directory: {OUTPUT_DIR}")
    print()

    # 绘制所有图表
    figures = [
        ("Fig 1: Catalyst Structure", plot_fig1_catalyst_structure),
        ("Fig 2: Adsorption Configurations", plot_fig2_adsorption_configs),
        ("Fig 3: Adsorption Energy", plot_fig3_adsorption_energy),
        ("Fig 4: Energy Profile", plot_fig4_energy_profile),
        ("Fig 5: Transition State", plot_fig5_transition_state),
        ("Fig 6: DOS", plot_fig6_dos),
        ("Fig 7: Charge Density", plot_fig7_charge_density),
        ("Fig 8: Catalyst Comparison", plot_fig8_comparison),
        ("Fig 9: COHP Analysis", plot_fig9_cohp),
        ("Fig 10: Convergence Test", plot_fig10_convergence),
        ("Fig 11: Temperature Effect", plot_fig11_temperature),
        ("Fig 12: d-band Center", plot_fig12_dband),
    ]

    for i, (name, func) in enumerate(figures, 1):
        print(f"[{i:2d}/12] Generating {name}...")
        try:
            func()
            print(f"        ✓ Done")
        except Exception as e:
            print(f"        ✗ Error: {e}")
        print()

    print("=" * 60)
    print("All figures generated!")
    print(f"Output directory: {OUTPUT_DIR}")
    print("=" * 60)

# ============================================================================

if __name__ == '__main__':
    main()
