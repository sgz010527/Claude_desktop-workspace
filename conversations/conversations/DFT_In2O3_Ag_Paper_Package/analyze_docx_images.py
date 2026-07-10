# -*- coding: utf-8 -*-
"""
分析Word文档中的图片信息
"""

from docx import Document
import os

def analyze_docx_images(docx_path):
    """分析Word文档中的图片"""
    doc = Document(docx_path)

    print(f"\n文件: {os.path.basename(docx_path)}")
    print(f"路径: {docx_path}")
    print("=" * 60)

    # 统计图片数量
    image_count = 0
    image_info = []

    # 遍历文档中的所有关系
    for rel in doc.part.rels.values():
        if "image" in rel.reltype:
            image_count += 1
            # 获取图片信息
            img_part = rel.target_part
            img_name = os.path.basename(img_part.partname)
            img_size = len(img_part.blob)

            # 查找图片在文档中的位置
            # 通过检查段落中的图片元素
            for i, para in enumerate(doc.paragraphs):
                for run in para.runs:
                    if run._element.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing'):
                        # 检查是否是当前图片
                        drawings = run._element.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing')
                        for drawing in drawings:
                            # 获取图片的rId
                            blips = drawing.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}blip')
                            for blip in blips:
                                embed = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
                                if embed == rel.rId:
                                    # 查找该段落前后的标题
                                    context = ""
                                    for j in range(max(0, i-3), min(len(doc.paragraphs), i+4)):
                                        if doc.paragraphs[j].style.name.startswith('Heading'):
                                            context = doc.paragraphs[j].text
                                            break
                                    image_info.append({
                                        'rId': rel.rId,
                                        'name': img_name,
                                        'size': img_size,
                                        'paragraph': i,
                                        'context': context
                                    })

    print(f"图片总数: {image_count}")
    print("\n图片详情:")
    print("-" * 60)

    for info in image_info:
        print(f"rId: {info['rId']}")
        print(f"文件名: {info['name']}")
        print(f"大小: {info['size']:,} 字节")
        print(f"段落位置: {info['paragraph']}")
        print(f"上下文: {info['context']}")
        print("-" * 40)

    return image_info

# 分析论文文档
paper_path = r'D:\.cloude code\conversations\DFT_In2O3_Ag_Paper_Package\Ag_In2O3_CO2_DFT_Paper_UnicodeMath.docx'
paper_images = analyze_docx_images(paper_path)

# 分析图表分析报告
report_path = r'D:\.cloude code\conversations\DFT_In2O3_Ag_Paper_Package\figures_scipilot\图表分析报告.docx'
report_images = analyze_docx_images(report_path)
