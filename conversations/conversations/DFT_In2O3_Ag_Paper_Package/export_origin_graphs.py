# -*- coding: utf-8 -*-
"""
导出Origin 2021中的图表
在Origin中运行此脚本（Tools -> Python -> Run Script）
"""
import originpro as op
import os

# 设置输出目录
output_dir = r'D:\.cloude code\origin_figures'
os.makedirs(output_dir, exist_ok=True)

print('=' * 50)
print('导出Origin图表')
print('=' * 50)

# 图表文件名映射
graph_files = {
    'Graph1': 'Fig3_adsorption_energy.png',
    'Graph2': 'Fig4_energy_profile.png',
    'Graph3': 'Fig6_dos.png',
    'Graph4': 'Fig9_cohp.png',
    'Graph5': 'Fig10_convergence.png',
    'Graph6': 'Fig11_temperature.png',
    'Graph7': 'Fig12_dband.png'
}

# 遍历并导出每个图表
for graph_name, filename in graph_files.items():
    try:
        # 查找图表页面
        gpage = op.find_page(graph_name, 'G')
        if gpage:
            # 激活图表
            gpage.activate()

            # 保存为PNG
            filepath = os.path.join(output_dir, filename)
            gpage.save_fig(filepath, dpi=300)

            if os.path.exists(filepath):
                size = os.path.getsize(filepath) / 1024
                print(f'已导出: {filename} ({size:.1f} KB)')
            else:
                print(f'导出失败: {filename}')
        else:
            print(f'未找到: {graph_name}')
    except Exception as e:
        print(f'错误 {graph_name}: {e}')

print('')
print('导出完成！')
print(f'图表保存位置: {output_dir}')
