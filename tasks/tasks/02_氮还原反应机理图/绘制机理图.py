# -*- coding: utf-8 -*-
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# ============ 图1: 远端机理流程图 ============
def plot_distal_mechanism():
    fig, ax = plt.subplots(figsize=(14, 6))
    ax.set_xlim(-0.5, 7.5)
    ax.set_ylim(-1.5, 2)
    ax.axis('off')
    ax.set_title('远端机理 (Distal Mechanism) - N₂在TiO₂(110)表面还原为NH₃', fontsize=14, fontweight='bold', pad=20)

    species = ['N₂', 'N₂H', 'NNH₂', 'N + NH₃↑', 'NH', 'NH₂', 'NH₃']
    colors = ['#BBDEFB', '#90CAF9', '#64B5F6', '#FFCC80', '#42A5F5', '#2196F3', '#A5D6A7']
    positions = [(0, 0.5), (1.5, 0.5), (3, 0.5), (4.5, 0.5), (4.5, -0.8), (6, -0.8), (7.2, -0.8)]

    for i, (sp, pos, col) in enumerate(zip(species, positions, colors)):
        box = FancyBboxPatch((pos[0]-0.55, pos[1]-0.3), 1.1, 0.6,
                             boxstyle="round,pad=0.1", facecolor=col, edgecolor='#1565C0', linewidth=1.5)
        ax.add_patch(box)
        ax.text(pos[0], pos[1], sp, ha='center', va='center', fontsize=11, fontweight='bold')

    arrows = [
        ((0.55, 0.5), (0.95, 0.5), '+H⁺+e⁻'),
        ((2.05, 0.5), (2.45, 0.5), '+H⁺+e⁻'),
        ((3.55, 0.5), (3.95, 0.5), 'N-N断裂'),
        ((4.5, 0.15), (4.5, -0.5), ''),
        ((5.05, -0.8), (5.45, -0.8), '+H⁺+e⁻'),
        ((6.55, -0.8), (6.65, -0.8), '+H⁺+e⁻'),
    ]

    for start, end, label in arrows:
        ax.annotate('', xy=end, xytext=start,
                    arrowprops=dict(arrowstyle='->', color='#D32F2F', lw=2))
        if label:
            mid = ((start[0]+end[0])/2, (start[1]+end[1])/2+0.2)
            ax.text(mid[0], mid[1], label, ha='center', va='bottom', fontsize=8, color='#D32F2F')

    ax.text(4.5, 1.5, '第一个NH₃释放', ha='center', fontsize=9, color='#E65100',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#FFF3E0', edgecolor='#E65100'))

    plt.tight_layout()
    plt.savefig(r'D:\.cloude code\图1_远端机理.png', dpi=200, bbox_inches='tight')
    plt.close()
    print('图1 已保存')

# ============ 图2: 交替机理流程图 ============
def plot_alternating_mechanism():
    fig, ax = plt.subplots(figsize=(14, 6))
    ax.set_xlim(-0.5, 8.5)
    ax.set_ylim(-1, 2)
    ax.axis('off')
    ax.set_title('交替机理 (Alternating Mechanism) - N₂在TiO₂(110)表面还原为NH₃', fontsize=14, fontweight='bold', pad=20)

    species = ['N₂', 'N₂H', 'HNNH', 'HNNH₂', 'H₂NNH₂', 'NH₂ + NH₃↑', 'NH₂', 'NH₃']
    colors = ['#BBDEFB', '#90CAF9', '#81D4FA', '#4FC3F7', '#29B6F6', '#FFCC80', '#0288D1', '#A5D6A7']
    positions = [(0, 0.5), (1.2, 0.5), (2.4, 0.5), (3.6, 0.5), (4.8, 0.5), (6, 0.5), (6, -0.8), (7.5, -0.8)]

    for sp, pos, col in zip(species, positions, colors):
        box = FancyBboxPatch((pos[0]-0.55, pos[1]-0.3), 1.1, 0.6,
                             boxstyle="round,pad=0.1", facecolor=col, edgecolor='#01579B', linewidth=1.5)
        ax.add_patch(box)
        ax.text(pos[0], pos[1], sp, ha='center', va='center', fontsize=10, fontweight='bold')

    arrow_labels = ['+H⁺+e⁻'] * 7
    for i in range(len(positions)-1):
        if i == 4:
            ax.annotate('', xy=(positions[5][0]-0.55, positions[5][1]), xytext=(positions[4][0]+0.55, positions[4][1]),
                        arrowprops=dict(arrowstyle='->', color='#D32F2F', lw=2))
            ax.text((positions[4][0]+positions[5][0])/2, 0.9, '+H⁺+e⁻', ha='center', fontsize=8, color='#D32F2F')
        elif i == 5:
            ax.annotate('', xy=(positions[6][0], positions[6][1]+0.3), xytext=(positions[5][0], positions[5][1]-0.3),
                        arrowprops=dict(arrowstyle='->', color='#D32F2F', lw=2))
        elif i == 6:
            ax.annotate('', xy=(positions[7][0]-0.55, positions[7][1]), xytext=(positions[6][0]+0.55, positions[6][1]),
                        arrowprops=dict(arrowstyle='->', color='#D32F2F', lw=2))
            ax.text((positions[6][0]+positions[7][0])/2, 0.9, '+H⁺+e⁻', ha='center', fontsize=8, color='#D32F2F')
        else:
            ax.annotate('', xy=(positions[i+1][0]-0.55, positions[i+1][1]), xytext=(positions[i][0]+0.55, positions[i][1]),
                        arrowprops=dict(arrowstyle='->', color='#D32F2F', lw=2))
            ax.text((positions[i][0]+positions[i+1][0])/2, 0.9, '+H⁺+e⁻', ha='center', fontsize=8, color='#D32F2F')

    ax.text(6, 1.5, 'N-N断裂，NH₃释放', ha='center', fontsize=9, color='#E65100',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#FFF3E0', edgecolor='#E65100'))

    plt.tight_layout()
    plt.savefig(r'D:\.cloude code\图2_交替机理.png', dpi=200, bbox_inches='tight')
    plt.close()
    print('图2 已保存')

# ============ 图3: 能量剖面图 ============
def plot_energy_profile():
    fig, ax = plt.subplots(figsize=(12, 7))

    # 远端机理能量 (相对值, eV)
    distal_labels = ['N₂', 'N₂H', 'NNH₂', 'N+NH₃', 'NH', 'NH₂', 'NH₃']
    distal_E = [0.0, 1.0, 0.6, -0.3, 0.5, 0.2, -0.8]
    distal_x = [0, 1.5, 3, 4.5, 5.5, 7, 8.5]

    # 交替机理能量
    alt_labels = ['N₂', 'N₂H', 'HNNH', 'HNNH₂', 'H₂NNH₂', 'NH₂+NH₃', 'NH₃']
    alt_E = [0.0, 1.0, 0.8, 0.5, 0.3, -0.4, -0.8]
    alt_x = [0, 1.5, 2.8, 4.0, 5.2, 6.8, 8.5]

    # 绘制远端机理
    for i in range(len(distal_x)-1):
        x_interp = np.linspace(distal_x[i], distal_x[i+1], 50)
        y_interp = np.interp(x_interp, distal_x, distal_E)
        # 添加能垒
        barrier_y = y_interp + 0.3 * np.sin(np.pi * (x_interp - distal_x[i]) / (distal_x[i+1] - distal_x[i]))
        ax.plot(x_interp, barrier_y, 'b-', linewidth=2, alpha=0.7)
    ax.plot(distal_x, distal_E, 'bo-', markersize=10, linewidth=2.5, label='远端机理 (Distal)', zorder=5)

    # 绘制交替机理
    for i in range(len(alt_x)-1):
        x_interp = np.linspace(alt_x[i], alt_x[i+1], 50)
        y_interp = np.interp(x_interp, alt_x, alt_E)
        barrier_y = y_interp + 0.25 * np.sin(np.pi * (x_interp - alt_x[i]) / (alt_x[i+1] - alt_x[i]))
        ax.plot(x_interp, barrier_y, 'r--', linewidth=2, alpha=0.7)
    ax.plot(alt_x, alt_E, 'rs-', markersize=10, linewidth=2.5, label='交替机理 (Alternating)', zorder=5)

    # 标注
    for x, e, l in zip(distal_x, distal_E, distal_labels):
        ax.text(x, e+0.15, l, ha='center', fontsize=9, color='#1565C0')

    for x, e, l in zip(alt_x, alt_E, alt_labels):
        ax.text(x, e-0.25, l, ha='center', fontsize=9, color='#C62828')

    # 标注速率限制步骤
    ax.annotate('速率限制步骤\n(N₂→N₂H)', xy=(0.75, 1.3), xytext=(2, 1.8),
                fontsize=10, color='#D32F2F', fontweight='bold',
                arrowprops=dict(arrowstyle='->', color='#D32F2F', lw=2))

    ax.axhline(y=0, color='gray', linestyle=':', alpha=0.5)
    ax.set_xlabel('反应坐标', fontsize=12)
    ax.set_ylabel('相对能量 (eV)', fontsize=12)
    ax.set_title('N₂还原为NH₃的能量剖面图 (TiO₂(110)表面)', fontsize=14, fontweight='bold')
    ax.legend(fontsize=11, loc='upper right')
    ax.set_ylim(-1.5, 2.5)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(r'D:\.cloude code\图3_能量剖面.png', dpi=200, bbox_inches='tight')
    plt.close()
    print('图3 已保存')

# ============ 图4: TiO2表面模型 ============
def plot_surface_model():
    fig, ax = plt.subplots(figsize=(14, 8))
    ax.set_xlim(-1, 13)
    ax.set_ylim(-2, 6)
    ax.axis('off')
    ax.set_title('金红石TiO₂(110)表面模型与N₂吸附', fontsize=14, fontweight='bold', pad=20)

    # 绘制表面结构
    # Ti5c位点
    ti_positions = [(1, 2), (3.5, 2), (6, 2), (8.5, 2), (11, 2)]
    for pos in ti_positions:
        circle = plt.Circle(pos, 0.35, color='#2196F3', ec='#0D47A1', linewidth=2)
        ax.add_patch(circle)
        ax.text(pos[0], pos[1], 'Ti', ha='center', va='center', fontsize=9, color='white', fontweight='bold')

    # 桥氧 Ob (上层)
    ob_positions = [(2.25, 2.8), (4.75, 2.8), (7.25, 2.8), (9.75, 2.8)]
    for pos in ob_positions:
        circle = plt.Circle(pos, 0.25, color='#F44336', ec='#B71C1C', linewidth=2)
        ax.add_patch(circle)
        ax.text(pos[0], pos[1], 'O', ha='center', va='center', fontsize=8, color='white', fontweight='bold')

    # 桥氧 Ob (下层)
    ob_bottom = [(2.25, 1.2), (4.75, 1.2), (7.25, 1.2), (9.75, 1.2)]
    for pos in ob_bottom:
        circle = plt.Circle(pos, 0.25, color='#F44336', ec='#B71C1C', linewidth=2)
        ax.add_patch(circle)
        ax.text(pos[0], pos[1], 'O', ha='center', va='center', fontsize=8, color='white', fontweight='bold')

    # 连接线
    for i in range(len(ti_positions)):
        if i < len(ob_positions):
            ax.plot([ti_positions[i][0], ob_positions[i][0]], [ti_positions[i][1], ob_positions[i][1]], 'k-', linewidth=1.5)
            ax.plot([ti_positions[i][0], ob_bottom[i][0]], [ti_positions[i][1], ob_bottom[i][1]], 'k-', linewidth=1.5)
        if i > 0:
            ax.plot([ti_positions[i][0], ob_positions[i-1][0]], [ti_positions[i][1], ob_positions[i-1][1]], 'k-', linewidth=1.5)
            ax.plot([ti_positions[i][0], ob_bottom[i-1][0]], [ti_positions[i][1], ob_bottom[i-1][1]], 'k-', linewidth=1.5)

    # N2吸附在Ti5c位点
    n2_pos = (1, 3.8)
    ax.annotate('', xy=n2_pos, xytext=(1, 2.35),
                arrowprops=dict(arrowstyle='->', color='#4CAF50', lw=2.5))
    # N2分子
    n_left = (0.6, 4.3)
    n_right = (1.4, 4.3)
    circle1 = plt.Circle(n_left, 0.25, color='#4CAF50', ec='#1B5E20', linewidth=2)
    circle2 = plt.Circle(n_right, 0.25, color='#4CAF50', ec='#1B5E20', linewidth=2)
    ax.add_patch(circle1)
    ax.add_patch(circle2)
    ax.text(n_left[0], n_left[1], 'N', ha='center', va='center', fontsize=9, color='white', fontweight='bold')
    ax.text(n_right[0], n_right[1], 'N', ha='center', va='center', fontsize=9, color='white', fontweight='bold')
    ax.plot([n_left[0]+0.25, n_right[0]-0.25], [n_left[1], n_right[1]], 'k-', linewidth=3)
    ax.plot([n_left[0]+0.28, n_right[0]-0.28], [n_left[1]+0.05, n_right[1]+0.05], 'k-', linewidth=3)
    ax.text(1, 4.8, 'N₂吸附\n(端基模式)', ha='center', fontsize=10, color='#2E7D32', fontweight='bold')

    # 氧空位
    ov_pos = (8.5, 2)
    ax.plot([7.25, 8.5], [2.8, 2], 'k--', linewidth=1.5, alpha=0.5)
    ax.text(8.5, 2.5, '氧空位 (Ov)', ha='center', fontsize=9, color='#E65100', fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.2', facecolor='#FFF3E0', edgecolor='#E65100'))

    # 标注
    legend_elements = [
        mpatches.Patch(facecolor='#2196F3', edgecolor='#0D47A1', label='Ti⁵ᶜ (五配位钛)'),
        mpatches.Patch(facecolor='#F44336', edgecolor='#B71C1C', label='Ob (桥氧)'),
        mpatches.Patch(facecolor='#4CAF50', edgecolor='#1B5E20', label='N'),
    ]
    ax.legend(handles=legend_elements, loc='lower right', fontsize=10)

    # 添加表面方向标注
    ax.annotate('', xy=(12, 0), xytext=(0, 0), arrowprops=dict(arrowstyle='->', color='gray', lw=1.5))
    ax.text(6, -0.5, '[001]方向', ha='center', fontsize=10, color='gray')
    ax.text(12.5, 0, '×', ha='center', fontsize=12, color='gray')

    ax.text(1, -1.5, '吸附位点: Ti5c\n吸附模式: 端基 (end-on)\nN≡N键长: 1.10→1.14 Å', fontsize=9,
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#E3F2FD', edgecolor='#1565C0'))

    plt.tight_layout()
    plt.savefig(r'D:\.cloude code\图4_表面模型.png', dpi=200, bbox_inches='tight')
    plt.close()
    print('图4 已保存')

# ============ 图5: 反应机理总览 ============
def plot_overview():
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))

    # 左上: 光激发过程
    ax1 = axes[0, 0]
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 6)
    ax1.axis('off')
    ax1.set_title('① 光激发过程', fontsize=12, fontweight='bold')

    # TiO2带隙
    ax1.fill_between([1, 4], [0.5, 0.5], [2, 2], color='#E3F2FD', edgecolor='#1565C0', linewidth=2)
    ax1.fill_between([1, 4], [4, 4], [5.5, 5.5], color='#FFF3E0', edgecolor='#E65100', linewidth=2)
    ax1.text(2.5, 1.2, '导带 (CB)', ha='center', fontsize=10, color='#1565C0', fontweight='bold')
    ax1.text(2.5, 4.7, '价带 (VB)', ha='center', fontsize=10, color='#E65100', fontweight='bold')
    ax1.text(2.5, 3, '带隙\n3.0 eV', ha='center', fontsize=9, color='gray')

    # 光子
    ax1.annotate('', xy=(2.5, 3.8), xytext=(2.5, 5.8),
                arrowprops=dict(arrowstyle='->', color='#FF9800', lw=3))
    ax1.text(3.5, 5, 'hν (光子)', fontsize=10, color='#FF9800', fontweight='bold')

    # 电子跃迁
    ax1.annotate('', xy=(2.5, 2.2), xytext=(2.5, 3.8),
                arrowprops=dict(arrowstyle='->', color='#2196F3', lw=3))
    ax1.text(0.3, 3, 'e⁻', fontsize=14, color='#2196F3', fontweight='bold')
    ax1.text(0.3, 4.5, 'h⁺', fontsize=14, color='#F44336', fontweight='bold')

    # 产物
    ax1.text(7, 4.5, 'h⁺ → 氧化H₂O\n      产生O₂', fontsize=10, color='#E65100',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#FFF3E0'))
    ax1.text(7, 1.5, 'e⁻ → 还原N₂\n      产生NH₃', fontsize=10, color='#1565C0',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#E3F2FD'))

    # 右上: N2吸附活化
    ax2 = axes[0, 1]
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6)
    ax2.axis('off')
    ax2.set_title('② N₂吸附与活化', fontsize=12, fontweight='bold')

    # 吸附前
    ax2.text(1.5, 5, '气相N₂', ha='center', fontsize=11, color='gray')
    ax2.text(1.5, 4.3, 'N≡N\n1.10 Å', ha='center', fontsize=10,
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#E8F5E9', edgecolor='#4CAF50'))

    # 箭头
    ax2.annotate('', xy=(4, 3), xytext=(2.5, 3),
                arrowprops=dict(arrowstyle='->', color='#D32F2F', lw=2.5))
    ax2.text(3.25, 3.4, '吸附', ha='center', fontsize=10, color='#D32F2F')

    # 吸附后
    ax2.text(6, 5, 'N₂* (吸附态)', ha='center', fontsize=11, color='#1565C0')
    ax2.text(6, 4.3, 'N-N\n1.14 Å', ha='center', fontsize=10,
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#BBDEFB', edgecolor='#1565C0'))

    # 电荷转移
    ax2.annotate('', xy=(6, 2.5), xytext=(6, 3.5),
                arrowprops=dict(arrowstyle='->', color='#FF9800', lw=2))
    ax2.text(7.5, 3, '电荷转移\nTi→N₂(π*)', fontsize=9, color='#FF9800')

    ax2.text(5, 1, '活化特征:\n• N≡N键长增加\n• 键级降低\n• 电荷密度增加', fontsize=9,
            bbox=dict(boxstyle='round,pad=0.4', facecolor='#FFF8E1', edgecolor='#FF8F00'))

    # 左下: 反应路径对比
    ax3 = axes[1, 0]
    ax3.set_xlim(0, 10)
    ax3.set_ylim(0, 6)
    ax3.axis('off')
    ax3.set_title('③ 反应路径对比', fontsize=12, fontweight='bold')

    # 远端机理
    ax3.text(2, 5.2, '远端机理 (Distal)', ha='center', fontsize=11, color='#1565C0', fontweight='bold')
    ax3.text(2, 4.4, 'N₂→N₂H→NNH₂\n→N+NH₃→NH→NH₂→NH₃', ha='center', fontsize=9,
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#E3F2FD', edgecolor='#1565C0'))
    ax3.text(2, 3, '✓ 热力学更有利\n✓ 动力学能垒较低\n✓ 第一个NH₃较早释放', fontsize=9, color='#2E7D32')

    # 交替机理
    ax3.text(7.5, 5.2, '交替机理 (Alternating)', ha='center', fontsize=11, color='#C62828', fontweight='bold')
    ax3.text(7.5, 4.4, 'N₂→N₂H→HNNH\n→HNNH₂→H₂NNH₂→NH₂+NH₃', ha='center', fontsize=9,
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#FFEBEE', edgecolor='#C62828'))
    ax3.text(7.5, 3, '✗ N-N断裂能垒高\n✗ 需要更多步骤\n✗ 两个N同时加氢', fontsize=9, color='#C62828')

    ax3.text(5, 1.5, '结论: 远端机理更有利', ha='center', fontsize=12, color='#D32F2F', fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.4', facecolor='#FFCDD2', edgecolor='#D32F2F'))

    # 右下: 关键能垒
    ax4 = axes[1, 1]
    steps = ['N₂→N₂H', 'N₂H→NNH₂', 'N-N断裂', 'NHx加氢']
    distal_barrier = [0.9, 0.6, 1.2, 0.4]
    alt_barrier = [0.9, 0.8, 1.5, 0.4]

    x = np.arange(len(steps))
    width = 0.35
    bars1 = ax4.bar(x - width/2, distal_barrier, width, label='远端机理', color='#42A5F5', edgecolor='#1565C0')
    bars2 = ax4.bar(x + width/2, alt_barrier, width, label='交替机理', color='#EF5350', edgecolor='#C62828')

    ax4.set_ylabel('能垒 (eV)', fontsize=11)
    ax4.set_title('④ 关键步骤能垒对比', fontsize=12, fontweight='bold')
    ax4.set_xticks(x)
    ax4.set_xticklabels(steps, fontsize=10)
    ax4.legend(fontsize=10)
    ax4.set_ylim(0, 2)
    ax4.grid(axis='y', alpha=0.3)

    for bar in bars1:
        height = bar.get_height()
        ax4.text(bar.get_x() + bar.get_width()/2., height, f'{height:.1f}',
                ha='center', va='bottom', fontsize=9, color='#1565C0')
    for bar in bars2:
        height = bar.get_height()
        ax4.text(bar.get_x() + bar.get_width()/2., height, f'{height:.1f}',
                ha='center', va='bottom', fontsize=9, color='#C62828')

    plt.suptitle('光催化N₂还原为NH₃反应机理总览 (TiO₂(110)表面)', fontsize=16, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig(r'D:\.cloude code\图5_反应机理总览.png', dpi=200, bbox_inches='tight')
    plt.close()
    print('图5 已保存')

# 执行绘图
plot_distal_mechanism()
plot_alternating_mechanism()
plot_energy_profile()
plot_surface_model()
plot_overview()
print('\n所有图片已保存到 D:\.cloude code\\')
