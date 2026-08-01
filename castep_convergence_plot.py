#!/usr/bin/env python3
"""
CASTEP 几何优化收敛曲线实时监控工具
实时读取 .castep 文件，绘制能量、力、应力、位移的收敛图

使用方法:
    # 实时监控模式 (需要图形界面):
    python3 castep_convergence_plot.py <path/to/your.castep> [--refresh 2]

    # 生成静态图片模式 (无需图形界面，适合WSL2无X Server时):
    python3 castep_convergence_plot.py <path/to/your.castep> --save output.png

作者: AI Assistant
"""

import os
import sys
import re
import time
import argparse
from collections import defaultdict

import numpy as np
import matplotlib

# 智能选择matplotlib后端
def setup_backend(force_agg=False):
    """智能设置matplotlib后端"""
    if force_agg:
        matplotlib.use('Agg')
        return
    try:
        display = os.environ.get('DISPLAY', '')
        has_display = bool(display)
        if not has_display and sys.platform.startswith('linux'):
            matplotlib.use('Agg')
            return
        matplotlib.use('TkAgg')
    except Exception:
        try:
            matplotlib.use('Agg')
        except Exception:
            pass


setup_backend()
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


class CastepParser:
    """解析CASTEP输出文件，提取几何优化收敛数据"""

    def __init__(self, filepath):
        self.filepath = filepath
        self._last_size = 0
        self.data = defaultdict(list)
        self.raw_steps = []
        # 用于缓存当前步的临时数据
        self._pending_data = {}
        # 从文件中提取的收敛阈值
        self.detected_thresholds = {}

    def _read_new_content(self):
        """只读取新增的文件内容"""
        try:
            current_size = os.path.getsize(self.filepath)
            if current_size <= self._last_size:
                return ""
            with open(self.filepath, 'r', encoding='utf-8', errors='ignore') as f:
                f.seek(self._last_size)
                new_content = f.read(current_size - self._last_size)
            self._last_size = current_size
            return new_content
        except (OSError, IOError) as e:
            print(f"[警告] 读取文件失败: {e}")
            return ""

    def parse_new_content(self):
        """解析新增内容，提取收敛数据"""
        content = self._read_new_content()
        if not content:
            return False
        updated = False
        lines = content.split('\n')

        for line in lines:
            line_stripped = line.strip()

            # === 解析收敛阈值 ===
            thresh_match = re.search(
                r'Energy tol\.\s*\(eV/atom\)\s*([\d.Ee+-]+)',
                line_stripped
            )
            if thresh_match:
                self.detected_thresholds['dE'] = float(thresh_match.group(1))
            thresh_match = re.search(
                r'Max\. force tol\.\s*\(eV/[ÅA]\)\s*([\d.Ee+-]+)',
                line_stripped
            )
            if thresh_match:
                self.detected_thresholds['F_max'] = float(thresh_match.group(1))
            thresh_match = re.search(
                r'Max\. stress tol\.\s*\(GPa\)\s*([\d.Ee+-]+)',
                line_stripped
            )
            if thresh_match:
                self.detected_thresholds['S_max'] = float(thresh_match.group(1))
            thresh_match = re.search(
                r'Max\. disp\. tol\.\s*\(Å\)\s*([\d.Ee+-]+)',
                line_stripped
            )
            if thresh_match:
                self.detected_thresholds['dR_max'] = float(thresh_match.group(1))

            # === 从 "Geometry optimization step: N" 开始缓存数据 ===
            step_start = re.search(
                r'Geometry optimization step:\s*(\d+)',
                line_stripped
            )
            if step_start:
                s = int(step_start.group(1))
                self._pending_data = {'step': s}

            # 解析 dE (eV/atom): X.XXXX
            de_match = re.search(
                r'dE\s*\(eV/atom\)\s*[:=]\s*([-\d.eE+]+)',
                line_stripped
            )
            if de_match and self._pending_data:
                self._pending_data['dE'] = abs(float(de_match.group(1)))

            # 解析 Max force (eV/Å): X.XXXX
            force_match = re.search(
                r'(?:Max\s*force|Maximum\s*force)\s*\(eV/[ÅA]\)\s*[:=]\s*([-\d.eE+]+)',
                line_stripped
            )
            if force_match and self._pending_data:
                self._pending_data['F_max'] = float(force_match.group(1))

            # 解析 Max stress (GPa): X.XXXX
            stress_match = re.search(
                r'(?:Max\s*stress|Maximum\s*stress)\s*\(GPa\)\s*[:=]\s*([-\d.eE+]+)',
                line_stripped
            )
            if stress_match and self._pending_data:
                self._pending_data['S_max'] = float(stress_match.group(1))

            # 解析 Max displacement (Å): X.XXXX
            disp_match = re.search(
                r'(?:Max\s*displacement|Maximum\s*displacement)\s*\(Å\)\s*[:=]\s*([-\d.eE+]+)',
                line_stripped
            )
            if disp_match and self._pending_data:
                self._pending_data['dR_max'] = float(disp_match.group(1))

            # 解析 Final energy, E = XXXXX eV
            energy_match = re.search(
                r'Final\s+energy,\s*E\s*=\s*([-\d.eE+]+)\s*eV',
                line_stripped,
                re.IGNORECASE
            )
            if energy_match:
                e_val = float(energy_match.group(1))
                if self._pending_data:
                    self._pending_data['energy'] = e_val

            # === 格式1: BFGS 汇总行（带科学计数法等任意形式） ===
            bfgs_match = re.search(
                r'BFGS:\s*step\s*=\s*(\d+)\s*,\s*E\s*=\s*([-\d.eE+]+)\s*,\s*dE\s*=\s*([-\d.eE+]+)\s*,\s*\|?F\|?_max\s*=\s*([-\d.eE+]+)\s*,\s*\|?dR\|?_max\s*=\s*([-\d.eE+]+)',
                line_stripped
            )
            if bfgs_match:
                step = int(bfgs_match.group(1))
                energy = float(bfgs_match.group(2))
                dE = abs(float(bfgs_match.group(3)))
                f_max = float(bfgs_match.group(4))
                dr_max = float(bfgs_match.group(5))

                # 优先用BFGS行的数据，但要和pending数据合并
                merged = dict(self._pending_data)
                self._pending_data = {}
                merged.setdefault('step', step)
                merged.setdefault('energy', energy)
                merged.setdefault('dE', dE)
                merged.setdefault('F_max', f_max)
                merged.setdefault('dR_max', dr_max)
                self._commit_step(merged)
                self.raw_steps.append(line_stripped)
                updated = True
                continue

            # === 格式2: 如果没有BFGS汇总行，但 pending 数据完整，则直接提交 ===
            # 当出现 "BFGS: starting step N" 时，表示上一步结束，提交pending数据
            start_next = re.search(r'BFGS:\s*starting\s*step\s*(\d+)', line_stripped)
            if start_next and self._pending_data.get('step') is not None:
                next_step = int(start_next.group(1))
                if next_step > 1 and self._pending_data['step'] == next_step - 1:
                    if all(k in self._pending_data for k in ['energy', 'dE', 'F_max', 'dR_max']):
                        self._commit_step(self._pending_data)
                        self._pending_data = {}
                        updated = True

        # 文件结尾检查：若文件末尾是成功结束标记，提交剩余pending
        if '** Geometry optimization completed' in content:
            if self._pending_data and all(k in self._pending_data for k in ['step', 'energy', 'dE', 'F_max', 'dR_max']):
                self._commit_step(self._pending_data)
                self._pending_data = {}
                updated = True

        return updated

    def _commit_step(self, step_data):
        """提交一步数据到data字典"""
        step = step_data.get('step')
        # 避免重复
        if self.data['step'] and self.data['step'][-1] == step:
            return
        self.data['step'].append(step)
        self.data['energy'].append(step_data.get('energy'))
        self.data['dE'].append(step_data.get('dE'))
        self.data['F_max'].append(step_data.get('F_max'))
        self.data['dR_max'].append(step_data.get('dR_max'))
        if 'S_max' in step_data:
            self.data['S_max'].append(step_data['S_max'])
        elif 'S_max' in self.data:
            # 保持长度一致（如果之前有stress数据）
            if len(self.data['S_max']) < len(self.data['step']) - 1:
                pass

    def full_parse(self):
        """完整解析整个文件（用于首次加载）"""
        self._last_size = 0
        self.data = defaultdict(list)
        self.raw_steps = []
        self._pending_data = {}
        return self.parse_new_content()

    def has_data(self):
        return 'step' in self.data and len(self.data['step']) > 0


class ConvergencePlotter:
    """收敛曲线实时绘制器"""

    def __init__(self, parser, refresh_interval=2.0):
        self.parser = parser
        self.refresh_interval = refresh_interval

        # 收敛阈值默认值
        self.thresholds = {
            'dE': 5.0e-05,
            'F_max': 0.05,
            'S_max': 0.1,
            'dR_max': 0.002
        }
        # 使用检测到的阈值覆盖默认值
        if parser.detected_thresholds:
            self.thresholds.update(parser.detected_thresholds)

        # 创建图像
        try:
            plt.style.use('seaborn-v0_8-whitegrid')
        except Exception:
            plt.style.use('ggplot')
        self.fig, self.axes = plt.subplots(2, 2, figsize=(12, 9))
        self.fig.suptitle('CASTEP Geometry Optimization - Convergence Monitoring',
                          fontsize=14, fontweight='bold')
        try:
            self.fig.canvas.manager.set_window_title('CASTEP Convergence Monitor')
        except Exception:
            pass

        self.lines = {}
        self.threshold_lines = {}

        self._setup_subplots()
        self._adjust_layout()

    def _setup_subplots(self):
        """配置四个子图"""
        # 子图1: 总能量
        ax = self.axes[0, 0]
        line, = ax.plot([], [], 'b-o', markersize=4, linewidth=1.5, label='Total Energy')
        self.lines['energy'] = line
        ax.set_xlabel('Optimization Step')
        ax.set_ylabel('Energy (eV)')
        ax.set_title('Total Energy')
        ax.legend(loc='best')
        try:
            ax.ticklabel_format(axis='y', style='sci', scilimits=(0, 0), useMathText=True)
        except Exception:
            pass

        # 子图2: 能量变化 dE (对数坐标)
        ax = self.axes[0, 1]
        line, = ax.plot([], [], 'g-s', markersize=4, linewidth=1.5, label='|dE|')
        self.lines['dE'] = line
        thresh_line = ax.axhline(y=self.thresholds['dE'], color='r', linestyle='--',
                                 label=f'Threshold ({self.thresholds["dE"]:.1e} eV/atom)')
        self.threshold_lines['dE'] = thresh_line
        ax.set_xlabel('Optimization Step')
        ax.set_ylabel('|dE| (eV/atom)')
        ax.set_title('Energy Change |dE|')
        ax.set_yscale('log')
        ax.legend(loc='best')

        # 子图3: 最大力 F_max (对数坐标)
        ax = self.axes[1, 0]
        line, = ax.plot([], [], 'm-^', markersize=4, linewidth=1.5, label='Max Force')
        self.lines['F_max'] = line
        thresh_line = ax.axhline(y=self.thresholds['F_max'], color='r', linestyle='--',
                                 label=f'Threshold ({self.thresholds["F_max"]} eV/Å)')
        self.threshold_lines['F_max'] = thresh_line
        ax.set_xlabel('Optimization Step')
        ax.set_ylabel('Max Force (eV/Å)')
        ax.set_title('Maximum Force |F|_max')
        ax.set_yscale('log')
        ax.legend(loc='best')

        # 子图4: 最大位移 & 最大应力 (双Y轴)
        ax = self.axes[1, 1]
        self.ax_dr = ax
        line_dr, = ax.plot([], [], 'c-D', markersize=4, linewidth=1.5, label='Max Displacement')
        self.lines['dR_max'] = line_dr
        thresh_dr = ax.axhline(y=self.thresholds['dR_max'], color='r', linestyle='--',
                               label=f'Disp Threshold ({self.thresholds["dR_max"]} Å)')
        self.threshold_lines['dR_max'] = thresh_dr
        ax.set_xlabel('Optimization Step')
        ax.set_ylabel('Max Displacement (Å)', color='c')
        ax.tick_params(axis='y', labelcolor='c')
        ax.set_yscale('log')

        self.ax_s = ax.twinx()
        line_s, = self.ax_s.plot([], [], 'y-v', markersize=4, linewidth=1.5, label='Max Stress')
        self.lines['S_max'] = line_s
        thresh_s = self.ax_s.axhline(y=self.thresholds['S_max'], color='orange', linestyle=':',
                                     label=f'Stress Threshold ({self.thresholds["S_max"]} GPa)')
        self.threshold_lines['S_max'] = thresh_s
        self.ax_s.set_ylabel('Max Stress (GPa)', color='#b8860b')
        self.ax_s.tick_params(axis='y', labelcolor='#b8860b')
        self.ax_s.set_yscale('log')

        lines_legend = [line_dr, line_s, thresh_dr, thresh_s]
        labels_legend = [l.get_label() for l in lines_legend]
        ax.legend(lines_legend, labels_legend, loc='best')
        ax.set_title('Max Displacement & Stress')

    def _adjust_layout(self):
        self.fig.tight_layout(rect=[0, 0, 1, 0.95])

    def _update_plot(self, frame):
        """动画更新函数"""
        self.parser.parse_new_content()

        if not self.parser.has_data():
            for ax_row in self.axes:
                for ax in ax_row:
                    ax.clear()
            self.axes[0, 0].text(0.5, 0.5, 'Waiting for CASTEP data...\n\nMake sure your .castep file is being written',
                                 transform=self.axes[0, 0].transAxes, ha='center', va='center',
                                 fontsize=12, color='gray')
            self._setup_subplots()
            return list(self.lines.values()) + list(self.threshold_lines.values())

        data = self.parser.data
        steps = np.array([s for s in data['step'] if s is not None], dtype=float)

        # 更新能量曲线
        if 'energy' in data:
            energies = np.array([e for e in data['energy'] if e is not None], dtype=float)
            s_e = steps[:len(energies)]
            self.lines['energy'].set_data(s_e, energies)
            ax = self.axes[0, 0]
            if len(s_e) > 0:
                ax.set_xlim(min(s_e) - 0.5, max(s_e) + 0.5)
                ax.relim()
                ax.autoscale_view()

        # 更新dE曲线
        if 'dE' in data:
            dEs = np.array([e for e in data['dE'] if e is not None], dtype=float)
            s_d = steps[:len(dEs)]
            self.lines['dE'].set_data(s_d, dEs)
            ax = self.axes[0, 1]
            if len(s_d) > 0:
                ax.set_xlim(min(s_d) - 0.5, max(s_d) + 0.5)
                ax.relim()
                ax.autoscale_view()

        # 更新F_max曲线
        if 'F_max' in data:
            Fs = np.array([f for f in data['F_max'] if f is not None], dtype=float)
            s_f = steps[:len(Fs)]
            self.lines['F_max'].set_data(s_f, Fs)
            ax = self.axes[1, 0]
            if len(s_f) > 0:
                ax.set_xlim(min(s_f) - 0.5, max(s_f) + 0.5)
                ax.relim()
                ax.autoscale_view()

        # 更新dR_max曲线
        if 'dR_max' in data:
            dRs = np.array([r for r in data['dR_max'] if r is not None], dtype=float)
            s_r = steps[:len(dRs)]
            self.lines['dR_max'].set_data(s_r, dRs)
            if len(s_r) > 0:
                self.ax_dr.set_xlim(min(s_r) - 0.5, max(s_r) + 0.5)
                self.ax_dr.relim()
                self.ax_dr.autoscale_view()

        # 更新S_max曲线（如果有）
        if 'S_max' in data and len(data['S_max']) > 0:
            Ss = np.array([s for s in data['S_max'] if s is not None], dtype=float)
            s_s = steps[:len(Ss)]
            if len(s_s) == 0:
                s_s = np.arange(1, len(Ss) + 1, dtype=float)
            self.lines['S_max'].set_data(s_s, Ss)
            if len(s_s) > 0:
                self.ax_s.relim()
                self.ax_s.autoscale_view()

        self._update_status_title()
        return list(self.lines.values()) + list(self.threshold_lines.values())

    def _update_status_title(self):
        """更新标题显示当前收敛状态"""
        data = self.parser.data
        if not data.get('step'):
            return
        last_step = data['step'][-1]
        status_parts = [f'Step {last_step}']
        if data.get('dE') and data['dE'][-1] is not None and data['dE'][-1] < self.thresholds['dE']:
            status_parts.append('E ✓')
        if data.get('F_max') and data['F_max'][-1] is not None and data['F_max'][-1] < self.thresholds['F_max']:
            status_parts.append('F ✓')
        if data.get('S_max') and len(data['S_max']) > 0 and data['S_max'][-1] < self.thresholds['S_max']:
            status_parts.append('S ✓')
        if data.get('dR_max') and data['dR_max'][-1] is not None and data['dR_max'][-1] < self.thresholds['dR_max']:
            status_parts.append('R ✓')
        status_str = ' | '.join(status_parts)
        self.fig.suptitle(f'CASTEP Geometry Optimization - Convergence Monitoring\n{status_str}',
                          fontsize=14, fontweight='bold')

    def run(self):
        """启动实时监控"""
        print(f"[信息] 开始监控文件: {self.parser.filepath}")
        print(f"[信息] 刷新间隔: {self.refresh_interval} 秒")
        print("[提示] 关闭绘图窗口即可退出程序")
        self.parser.full_parse()
        if self.parser.has_data():
            print(f"[信息] 已加载 {len(self.parser.data['step'])} 步历史数据")
        else:
            print("[信息] 未检测到收敛数据，等待CASTEP输出...")

        anim = FuncAnimation(
            self.fig,
            self._update_plot,
            interval=int(self.refresh_interval * 1000),
            cache_frame_data=False,
            blit=False
        )
        try:
            plt.show()
        except KeyboardInterrupt:
            print("\n[信息] 用户中断，退出程序")
        except Exception as e:
            print(f"[错误] 绘图错误: {e}")
            print("[提示] 如无GUI环境请尝试加 --save 参数生成静态图片")

    def save_figure(self, output_path, dpi=150):
        """保存当前收敛图为静态图片"""
        self._update_plot(0)
        self.fig.savefig(output_path, dpi=dpi, bbox_inches='tight')
        print(f"[信息] 收敛曲线图已保存到: {output_path}")


def print_status_report(parser, thresholds):
    """在终端打印收敛状态报告"""
    data = parser.data
    if not parser.has_data():
        print("未检测到收敛数据")
        return
    print()
    print("=" * 70)
    print("  CASTEP 几何优化收敛状态报告")
    print("=" * 70)
    n = len(data['step'])
    print(f"  已完成步骤数: {n}")
    print()
    print(f"  {'Step':>5}  {'Energy(eV)':>14}  {'|dE|(eV/at)':>13}  {'|F|max(eV/Å)':>14}  {'|dR|max(Å)':>12}  {'Smax(GPa)':>10}")
    print("  " + "-" * 73)
    for i in range(n):
        step = data['step'][i]
        e = data['energy'][i]
        de = data['dE'][i]
        fm = data['F_max'][i]
        dr = data['dR_max'][i]
        sm = data['S_max'][i] if (i < len(data.get('S_max', []))) else None
        e_str = f"{e:.6f}" if e is not None else "    N/A   "
        de_str = f"{de:.2e}" if de is not None else "   N/A  "
        fm_str = f"{fm:.2e}" if fm is not None else "   N/A   "
        dr_str = f"{dr:.2e}" if dr is not None else "  N/A  "
        sm_str = f"{sm:.2e}" if sm is not None else "   N/A  "
        print(f"  {step:>5}  {e_str:>14}  {de_str:>13}  {fm_str:>14}  {dr_str:>12}  {sm_str:>10}")
    print()
    print("  收敛状态 (当前最后一步):")
    last = n - 1
    def status(val, thr, name, unit):
        if val is None:
            return f"    {name}: N/A"
        ok = val < thr
        tag = "✅ 达标" if ok else "❌ 未达标"
        return f"    {name}: {val:.2e} {unit}  (阈值 {thr:.1e}) → {tag}"
    if data.get('dE'):
        print(status(data['dE'][last], thresholds['dE'], '|dE|    ', 'eV/atom'))
    if data.get('F_max'):
        print(status(data['F_max'][last], thresholds['F_max'], '|F|max  ', 'eV/Å'))
    if data.get('dR_max'):
        print(status(data['dR_max'][last], thresholds['dR_max'], '|dR|max ', 'Å'))
    if data.get('S_max') and len(data['S_max']) > last:
        print(status(data['S_max'][last], thresholds['S_max'], 'Smax    ', 'GPa'))
    all_ok = True
    if data.get('dE') and data['dE'][last] is not None:
        all_ok = all_ok and data['dE'][last] < thresholds['dE']
    if data.get('F_max') and data['F_max'][last] is not None:
        all_ok = all_ok and data['F_max'][last] < thresholds['F_max']
    if data.get('dR_max') and data['dR_max'][last] is not None:
        all_ok = all_ok and data['dR_max'][last] < thresholds['dR_max']
    print()
    if all_ok:
        print("  🎉 所有收敛条件已满足！")
    else:
        print("  ⏳ 部分收敛条件未满足，继续等待...")
    print("=" * 70)
    print()


def main():
    parser = argparse.ArgumentParser(
        description='CASTEP Geometry Optimization Convergence Monitor',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 实时监控 (需要GUI):
  python3 castep_convergence_plot.py ./Si2_bulk.castep
  python3 castep_convergence_plot.py ./calc/Si.castep --refresh 3

  # 生成静态图片 (无需GUI, WSL2推荐):
  python3 castep_convergence_plot.py ./Si2_bulk.castep --save convergence.png

  # 只看终端文本报告:
  python3 castep_convergence_plot.py ./Si2_bulk.castep --text-only
        """
    )
    parser.add_argument('castep_file', help='CASTEP输出文件路径 (.castep)')
    parser.add_argument('--refresh', '-r', type=float, default=2.0,
                        help='画面刷新间隔（秒），默认2秒')
    parser.add_argument('--save', '-s', type=str, default=None, metavar='FILE',
                        help='直接保存收敛曲线图为图片文件 (无需GUI)')
    parser.add_argument('--text-only', action='store_true',
                        help='只在终端输出文本收敛报告，不显示图片')
    parser.add_argument('--watch', '-w', action='store_true',
                        help='终端文本模式下持续监控文件变化（循环输出）')
    parser.add_argument('--threshold-dE', type=float, default=None,
                        help='能量收敛阈值 (eV/atom)')
    parser.add_argument('--threshold-F', type=float, default=None,
                        help='力收敛阈值 (eV/Å)')
    parser.add_argument('--threshold-S', type=float, default=None,
                        help='应力收敛阈值 (GPa)')
    parser.add_argument('--threshold-R', type=float, default=None,
                        help='位移收敛阈值 (Å)')
    parser.add_argument('--dpi', type=int, default=150,
                        help='保存图片的DPI，默认150')

    args = parser.parse_args()

    if not os.path.exists(args.castep_file):
        print(f"[错误] 文件不存在: {args.castep_file}")
        sys.exit(1)
    if not os.path.isfile(args.castep_file):
        print(f"[错误] 不是有效文件: {args.castep_file}")
        sys.exit(1)

    # 如果是保存模式，强制用Agg后端
    if args.save or args.text_only:
        setup_backend(force_agg=True)

    castep_parser = CastepParser(args.castep_file)

    # 首次解析 (--text-only 模式
    if args.text_only:
        print(f"[信息] 文本模式: {args.castep_file}")
        if args.watch:
            print(f"[信息] 监控模式: 每 {args.refresh} 秒刷新一次, Ctrl+C 退出")
            try:
                while True:
                    castep_parser.parse_new_content()
                    os.system('clear' if os.name == 'posix' else 'cls')
                    thresholds = {
                        'dE': args.threshold_dE or castep_parser.detected_thresholds.get('dE', 5e-5),
                        'F_max': args.threshold_F or castep_parser.detected_thresholds.get('F_max', 0.05),
                        'S_max': args.threshold_S or castep_parser.detected_thresholds.get('S_max', 0.1),
                        'dR_max': args.threshold_R or castep_parser.detected_thresholds.get('dR_max', 0.002),
                    }
                    print_status_report(castep_parser, thresholds)
                    time.sleep(args.refresh)
            except KeyboardInterrupt:
                print("\n[信息] 已退出")
        else:
            castep_parser.full_parse()
            thresholds = {
                'dE': args.threshold_dE or castep_parser.detected_thresholds.get('dE', 5e-5),
                'F_max': args.threshold_F or castep_parser.detected_thresholds.get('F_max', 0.05),
                'S_max': args.threshold_S or castep_parser.detected_thresholds.get('S_max', 0.1),
                'dR_max': args.threshold_R or castep_parser.detected_thresholds.get('dR_max', 0.002),
            }
            print_status_report(castep_parser, thresholds)
        return

    # 创建绘图器
    plotter = ConvergencePlotter(castep_parser, refresh_interval=args.refresh)

    # 用户指定阈值覆盖
    if args.threshold_dE is not None:
        plotter.thresholds['dE'] = args.threshold_dE
    if args.threshold_F is not None:
        plotter.thresholds['F_max'] = args.threshold_F
    if args.threshold_S is not None:
        plotter.thresholds['S_max'] = args.threshold_S
    if args.threshold_R is not None:
        plotter.thresholds['dR_max'] = args.threshold_R

    # 保存图片模式
    if args.save:
        castep_parser.full_parse()
        if castep_parser.has_data():
            print(f"[信息] 已加载 {len(castep_parser.data['step'])} 步数据")
        plotter.save_figure(args.save, dpi=args.dpi)
        thresholds = dict(plotter.thresholds)
        print_status_report(castep_parser, thresholds)
        return

    # 实时监控模式
    plotter.run()


if __name__ == '__main__':
    main()
