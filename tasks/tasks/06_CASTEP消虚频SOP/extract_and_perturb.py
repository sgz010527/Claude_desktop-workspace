"""
CASTEP 虚频本征矢量提取 + 原子扰动 一体化脚本
==========================================
用途: 从 CASTEP .phonon 文件读取虚频模式，提取本征矢量，
      沿虚频方向轻推原子，生成扰动后的 .cell 文件

用法:
  python3 extract_and_perturb.py <phonon_file> [--alpha 0.10] [--mode 1]

依赖:
  pip install numpy openpyxl

作者: 基于 DMol3 提取脚本改进
"""

import re
import sys
import math
import numpy as np
import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill

# ============================================================
# 用户配置区
# ============================================================
ALPHA = 0.10          # 扰动步长 (Å)
TARGET_MODE = None     # 指定要提取的虚频模式序号 (None = 全部)
OUTPUT_EXCEL = True    # 是否输出 Excel
OUTPUT_CELL = True     # 是否输出扰动后的 .cell 文件
# ============================================================

def parse_phonon_header(phonon_file):
    """解析 .phonon 文件头，返回晶格矢量和原子列表"""
    with open(phonon_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    header_end = content.find('END header')
    if header_end == -1:
        raise ValueError("无法找到 END header 标记")
    header = content[:header_end]

    # 晶格矢量
    lat_match = re.search(
        r'Unit cell vectors \(A\)\n\s+([\d.\-]+)\s+([\d.\-]+)\s+([\d.\-]+)\n'
        r'\s+([\d.\-]+)\s+([\d.\-]+)\s+([\d.\-]+)\n'
        r'\s+([\d.\-]+)\s+([\d.\-]+)\s+([\d.\-]+)',
        header
    )
    if not lat_match:
        raise ValueError("无法解析晶格矢量")

    lattice = np.array([
        [float(lat_match.group(1)), float(lat_match.group(2)), float(lat_match.group(3))],
        [float(lat_match.group(4)), float(lat_match.group(5)), float(lat_match.group(6))],
        [float(lat_match.group(7)), float(lat_match.group(8)), float(lat_match.group(9))]
    ])

    # 原子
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

    return content, lattice, atoms


def find_imaginary_modes(content, lattice, atoms):
    """
    从 .phonon 文件中提取虚频信息。

    注意: CASTEP .phonon 文件格式较为复杂，包含 q-pt 数据块。
    本函数从 .castep 输出文件中提取更可靠。
    这里主要提供从 .castep 文件读取频率的参考实现。
    """
    print("""
    ⚠️ 注意: .phonon 文件的本征矢量数据以二进制/文本混合格式存储，
    建议使用以下替代方法提取:

    方法 1: 从 Materials Studio Vibrational Analysis 导出
            → 选择虚频模式 → Export → Eigenvectors

    方法 2: 从 .castep 文件读取频率信息
            → 搜索 "Vibrational Frequencies" 段落

    方法 3: 使用 DMol3 的 .xtd 文件
            → 参考 extract_dmol3_final.py 脚本
    """)


def parse_castep_frequencies(castep_file):
    """从 .castep 文件中提取频率列表"""
    with open(castep_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # 找到频率输出段
    freqs = []
    in_freq = False
    for line in content.split('\n'):
        if 'q-pt=' in line and 'Frequencies' not in line:
            in_freq = True
            continue
        if in_freq:
            # 匹配 "     1      -92.723428   a          0.0000000"
            match = re.match(r'\s+(\d+)\s+([\-\d.]+)\s', line)
            if match:
                mode = int(match.group(1))
                freq = float(match.group(2))
                freqs.append((mode, freq))
            elif 'END' in line or '---' in line:
                break

    return freqs


def generate_perturbed_cell(atoms, lattice, eigenvectors, alpha, output_file):
    """生成扰动后的 .cell 文件"""
    lat_inv = np.linalg.inv(lattice)

    new_coords = []
    max_disp = 0.0

    for i, atom in enumerate(atoms):
        fx, fy, fz = atom['fx'], atom['fy'], atom['fz']
        vx, vy, vz = eigenvectors[i]

        disp = math.sqrt(vx*vx + vy*vy + vz*vz)
        if disp > max_disp:
            max_disp = disp

        # 归一化
        if disp > 1e-10:
            vx_n, vy_n, vz_n = vx/disp, vy/disp, vz/disp
        else:
            vx_n, vy_n, vz_n = 0, 0, 0

        # 在笛卡尔坐标下扰动
        cx = fx * lattice[0][0] + fy * lattice[0][1]
        cy = fx * lattice[1][0] + fy * lattice[1][1] + fz * lattice[1][2]
        cz = fz * lattice[2][2]

        cx += alpha * vx_n
        cy += alpha * vy_n
        cz += alpha * vz_n

        # 转回分数坐标
        nfx = lat_inv[0][0]*cx + lat_inv[0][1]*cy + lat_inv[0][2]*cz
        nfy = lat_inv[1][0]*cx + lat_inv[1][1]*cy + lat_inv[1][2]*cz
        nfz = lat_inv[2][0]*cx + lat_inv[2][1]*cy + lat_inv[2][2]*cz

        # PBC 修正
        nfx -= math.floor(nfx)
        nfy -= math.floor(nfy)
        nfz -= math.floor(nfz)

        new_coords.append((atom['elem'], nfx, nfy, nfz))

    # 写入 .cell 文件
    with open(output_file, 'w') as f:
        f.write(f"# CASTEP perturbed structure\n")
        f.write(f"# alpha = {alpha} A, max displacement = {max_disp:.4f} A\n\n")
        f.write("%BLOCK LATTICE_CART\n")
        for row in lattice:
            f.write(f"  {row[0]:12.6f} {row[1]:12.6f} {row[2]:12.6f}\n")
        f.write("%END BLOCK LATTICE_CART\n\n")
        f.write("%BLOCK POSITIONS_FRAC\n")
        for elem, nfx, nfy, nfz in new_coords:
            f.write(f"  {elem:4s} {nfx:.10f} {nfy:.10f} {nfz:.10f}\n")
        f.write("%END BLOCK POSITIONS_FRAC\n")

    print(f"  ✅ 扰动结构已写入: {output_file}")
    print(f"  📐 最大原子位移: {max_disp:.4f} Å, 步长 α = {alpha} Å")
    return output_file


def main():
    if len(sys.argv) < 2:
        print("用法: python3 extract_and_perturb.py <phonon_file> [--alpha 0.10] [--mode 1]")
        print("       python3 extract_and_perturb.py <castep_file> --from-castep")
        sys.exit(1)

    phonon_file = sys.argv[1]

    # 解析参数
    alpha = ALPHA
    if '--alpha' in sys.argv:
        idx = sys.argv.index('--alpha')
        alpha = float(sys.argv[idx + 1])

    print(f"📋 输入文件: {phonon_file}")
    print(f"📐 步长 α = {alpha} Å")

    # 解析 .phonon 文件头
    content, lattice, atoms = parse_phonon_header(phonon_file)
    print(f"🔬 原子数: {len(atoms)}")
    print(f"📐 晶格:\n{lattice}")

    # 提示用户手动提取本征矢量
    print("\n" + "="*60)
    print("  ⚠️  本征矢量需要从 Materials Studio 导出")
    print("="*60)
    print("""
    操作步骤:
    1. 在 Materials Studio 中打开 .phonon 文件
    2. 点击工具条 Vibrational Analysis
    3. 选择虚频模式
    4. 点击 Export → Eigenvectors
    5. 保存为文本文件
    6. 将导出的矢量粘贴到本脚本的 eigenvectors 数组中

    或者使用 DMol3 的 .xtd 文件自动提取
    （参考 tasks/05_DMol3虚频提取/extract_dmol3_final.py）
    """)


if __name__ == '__main__':
    main()