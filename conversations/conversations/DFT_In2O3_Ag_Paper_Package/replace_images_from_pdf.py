# -*- coding: utf-8 -*-
"""
从PDF文件中提取高质量图片并替换论文中的图片
保持原始比例，不拉伸
"""

import fitz  # PyMuPDF
import zipfile
import os
import shutil
import tempfile
from PIL import Image
import io

def extract_images_from_pdf(pdf_dir, output_dir):
    """
    从PDF文件中提取图片（每页转为PNG）

    参数:
        pdf_dir: PDF文件所在目录
        output_dir: 输出图片目录

    返回:
        图片字典 {图片编号: 图片数据}
    """
    # PDF文件与图片编号的映射
    pdf_mapping = {
        'Fig01_催化剂结构示意图.pdf': 'image1.png',
        'Fig02_吸附构型图.pdf': 'image2.png',
        'Fig03_吸附能柱状图.pdf': 'image3.png',
        'Fig04_反应能量剖面图.pdf': 'image4.png',
        'Fig05_过渡态结构图.pdf': 'image5.png',
        'Fig06_态密度DOS图.pdf': 'image6.png',
        'Fig07_差分电荷密度图.pdf': 'image7.png',
        'Fig08_催化剂性能对比图.pdf': 'image8.png',
        'Fig09_COHP分析图.pdf': 'image9.png',
        'Fig10_收敛性测试图.pdf': 'image10.png',
        'Fig11_温度影响图.pdf': 'image11.png',
        'Fig12_d带中心图.pdf': 'image12.png',
    }

    images = {}

    for pdf_name, img_name in pdf_mapping.items():
        pdf_path = os.path.join(pdf_dir, pdf_name)

        if not os.path.exists(pdf_path):
            print(f"警告: PDF文件不存在 {pdf_name}")
            continue

        try:
            # 打开PDF文件
            doc = fitz.open(pdf_path)

            # 获取第一页
            page = doc[0]

            # 设置高分辨率缩放矩阵 (300 DPI)
            # 原始PDF通常是72 DPI，所以缩放比例为 300/72 ≈ 4.17
            zoom = 4.0
            mat = fitz.Matrix(zoom, zoom)

            # 渲染页面为像素图
            pix = page.get_pixmap(matrix=mat, alpha=False)

            # 转换为PIL Image
            img_data = pix.tobytes("png")
            img = Image.open(io.BytesIO(img_data))

            # 保存高质量PNG
            output_path = os.path.join(output_dir, img_name)
            img.save(output_path, 'PNG', optimize=True)

            # 获取文件大小
            img_size = os.path.getsize(output_path)
            images[img_name] = {
                'data': open(output_path, 'rb').read(),
                'size': img_size,
                'width': img.width,
                'height': img.height
            }

            print(f"提取图片: {pdf_name} -> {img_name}")
            print(f"  尺寸: {img.width} x {img.height} 像素")
            print(f"  大小: {img_size:,} 字节")

            doc.close()

        except Exception as e:
            print(f"错误: 处理 {pdf_name} 时出错: {e}")

    return images

def replace_images_in_docx(paper_path, images, output_path):
    """
    将论文文档中的图片替换为从PDF提取的高质量图片

    参数:
        paper_path: 论文文档路径
        images: 图片字典
        output_path: 输出文档路径
    """
    # 创建临时目录
    temp_dir = tempfile.mkdtemp()

    try:
        # 创建新的论文文档（替换图片）
        paper_temp = os.path.join(temp_dir, 'paper_temp.docx')

        with zipfile.ZipFile(paper_path, 'r') as paper_zip:
            with zipfile.ZipFile(paper_temp, 'w', zipfile.ZIP_DEFLATED) as new_zip:
                for item in paper_zip.namelist():
                    if item.startswith('word/media/'):
                        # 替换图片
                        img_name = os.path.basename(item)
                        if img_name in images:
                            new_zip.writestr(item, images[img_name]['data'])
                            print(f"替换图片: {img_name} ({images[img_name]['width']}x{images[img_name]['height']})")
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
pdf_dir = r'D:\.cloude code\conversations\DFT_In2O3_Ag_Paper_Package\figures_scipilot'
paper_path = r'D:\.cloude code\conversations\DFT_In2O3_Ag_Paper_Package\Ag_In2O3_CO2_DFT_Paper_UnicodeMath.docx'
output_path = r'D:\.cloude code\conversations\DFT_In2O3_Ag_Paper_Package\Ag_In2O3_CO2_DFT_Paper_UnicodeMath_HD.docx'

print("=" * 60)
print("步骤1: 从PDF文件中提取高质量图片")
print("=" * 60)

# 从PDF提取图片
images = extract_images_from_pdf(pdf_dir, pdf_dir)

print("\n" + "=" * 60)
print("步骤2: 替换论文中的图片")
print("=" * 60)

# 替换论文中的图片
replace_images_in_docx(paper_path, images, output_path)

print("\n" + "=" * 60)
print("完成！")
print("=" * 60)
