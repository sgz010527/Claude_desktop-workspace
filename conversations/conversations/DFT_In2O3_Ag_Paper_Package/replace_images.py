# -*- coding: utf-8 -*-
"""
将论文文档中的图片替换为图表分析报告中的图片
"""

import zipfile
import os
import shutil
import tempfile

def replace_images_in_docx(paper_path, report_path, output_path):
    """
    将论文文档中的图片替换为图表分析报告中的图片

    参数:
        paper_path: 论文文档路径
        report_path: 图表分析报告路径
        output_path: 输出文档路径
    """
    # 创建临时目录
    temp_dir = tempfile.mkdtemp()

    try:
        # 解压图表分析报告，提取图片
        report_images = {}
        with zipfile.ZipFile(report_path, 'r') as report_zip:
            for item in report_zip.namelist():
                if item.startswith('word/media/'):
                    img_name = os.path.basename(item)
                    img_data = report_zip.read(item)
                    report_images[img_name] = img_data
                    print(f"从报告中提取图片: {img_name} ({len(img_data):,} 字节)")

        print(f"\n共提取 {len(report_images)} 张图片")
        print("=" * 60)

        # 创建新的论文文档（替换图片）
        paper_temp = os.path.join(temp_dir, 'paper_temp.docx')

        with zipfile.ZipFile(paper_path, 'r') as paper_zip:
            with zipfile.ZipFile(paper_temp, 'w', zipfile.ZIP_DEFLATED) as new_zip:
                for item in paper_zip.namelist():
                    if item.startswith('word/media/'):
                        # 替换图片
                        img_name = os.path.basename(item)
                        if img_name in report_images:
                            new_zip.writestr(item, report_images[img_name])
                            print(f"替换图片: {img_name}")
                        else:
                            # 保留原图片
                            new_zip.writestr(item, paper_zip.read(item))
                            print(f"保留原图片: {img_name}")
                    else:
                        # 保留其他内容
                        new_zip.writestr(item, paper_zip.read(item))

        # 复制到输出路径
        shutil.copy2(paper_temp, output_path)
        print(f"\n替换完成！")
        print(f"输出文件: {output_path}")

    finally:
        # 清理临时目录
        shutil.rmtree(temp_dir, ignore_errors=True)

# 文件路径
paper_path = r'D:\.cloude code\conversations\DFT_In2O3_Ag_Paper_Package\Ag_In2O3_CO2_DFT_Paper_UnicodeMath.docx'
report_path = r'D:\.cloude code\conversations\DFT_In2O3_Ag_Paper_Package\figures_scipilot\图表分析报告.docx'
output_path = r'D:\.cloude code\conversations\DFT_In2O3_Ag_Paper_Package\Ag_In2O3_CO2_DFT_Paper_UnicodeMath_Updated.docx'

# 执行替换
replace_images_in_docx(paper_path, report_path, output_path)
