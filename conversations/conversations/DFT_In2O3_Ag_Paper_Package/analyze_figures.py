# -*- coding: utf-8 -*-
"""
分析论文中的图表描述
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

from docx import Document
import os

def extract_figure_captions(docx_path):
    """提取Word文档中的图表标题和描述"""
    doc = Document(docx_path)

    print(f"文件: {os.path.basename(docx_path)}")
    print("=" * 80)

    # 存储图表信息
    figures = []
    current_figure = None
    figure_content = []

    for i, para in enumerate(doc.paragraphs):
        text = para.text.strip()

        # 检测图表标题（通常以"图"或"Figure"开头）
        if text.startswith('图') or text.startswith('Figure') or text.startswith('Fig'):
            # 保存之前的图表内容
            if current_figure:
                figures.append({
                    'caption': current_figure,
                    'content': '\n'.join(figure_content),
                    'paragraph': i - len(figure_content) - 1
                })

            current_figure = text
            figure_content = []
        elif current_figure and text:
            # 收集图表描述内容
            figure_content.append(text)

            # 如果遇到新的段落样式（如Heading），结束当前图表描述
            if para.style.name.startswith('Heading') and len(figure_content) > 1:
                figures.append({
                    'caption': current_figure,
                    'content': '\n'.join(figure_content[:-1]),
                    'paragraph': i - len(figure_content)
                })
                current_figure = None
                figure_content = []

    # 保存最后一个图表
    if current_figure:
        figures.append({
            'caption': current_figure,
            'content': '\n'.join(figure_content),
            'paragraph': len(doc.paragraphs) - len(figure_content) - 1
        })

    return figures

# 分析论文
paper_path = r'D:\.cloude code\conversations\DFT_In2O3_Ag_Paper_Package\Ag_In2O3_CO2_DFT_Paper_UnicodeMath.docx'

if os.path.exists(paper_path):
    figures = extract_figure_captions(paper_path)

    print(f"\n共找到 {len(figures)} 个图表:")
    print("=" * 80)

    for i, fig in enumerate(figures, 1):
        print(f"\n【图表 {i}】")
        print(f"标题: {fig['caption']}")
        print(f"段落位置: {fig['paragraph']}")
        if fig['content']:
            print(f"描述内容:")
            print(f"  {fig['content'][:200]}..." if len(fig['content']) > 200 else f"  {fig['content']}")
        else:
            print(f"描述内容: (无)")
        print("-" * 60)
else:
    print(f"文件不存在: {paper_path}")
