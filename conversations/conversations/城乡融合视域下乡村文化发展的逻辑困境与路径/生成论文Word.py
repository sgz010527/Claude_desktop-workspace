# -*- coding: utf-8 -*-
"""生成城乡融合视域下乡村文化发展论文的Word文档"""

from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import re
import json
import os

# 从JSON文件读取内容，避免中文引号导致的语法问题
CONTENT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "content.json")

def load_content():
    with open(CONTENT_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def add_hyperlink(paragraph, text, url):
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = parse_xml(
        f'<w:hyperlink {nsdecls("w")} r:id="{r_id}" '
        f'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        f"  <w:r>"
        f"    <w:rPr>"
        f'      <w:vertAlign w:val="superscript"/>'
        f'      <w:color w:val="0563C1"/>'
        f'      <w:u w:val="single"/>'
        f'      <w:sz w:val="18"/>'
        f'      <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="宋体"/>'
        f"    </w:rPr>"
        f"    <w:t>{text}</w:t>"
        f"  </w:r>"
        f"</w:hyperlink>"
    )
    paragraph._p.append(hyperlink)


def add_run_with_refs(paragraph, text, font_name="宋体", font_size=12, bold=False):
    parts = re.split(r"(\[\d+\])", text)
    for part in parts:
        m = re.match(r"\[(\d+)\]", part)
        if m:
            num = m.group(1)
            add_hyperlink(paragraph, f"[{num}]", f"#ref{num}")
        elif part:
            run = paragraph.add_run(part)
            run.font.name = font_name
            run._element.rPr.rFonts.set(qn("w:eastAsia"), font_name)
            run.font.size = Pt(font_size)
            run.bold = bold


def set_spacing(paragraph, before=0, after=0, line_spacing=1.5):
    fmt = paragraph.paragraph_format
    fmt.space_before = Pt(before)
    fmt.space_after = Pt(after)
    fmt.line_spacing = line_spacing


def add_heading_paragraph(doc, text, font_size, is_main=True):
    p = doc.add_paragraph()
    if not is_main:
        pass
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    run.font.size = Pt(font_size)
    run.bold = True
    before = 18 if is_main else 12
    set_spacing(p, before=before, after=6, line_spacing=1.5)
    return p


def create_document():
    data = load_content()
    doc = Document()

    # 页面设置
    sec = doc.sections[0]
    sec.top_margin = Cm(2.54)
    sec.bottom_margin = Cm(2.54)
    sec.left_margin = Cm(3.17)
    sec.right_margin = Cm(3.17)

    # 正文样式
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    style._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    style.paragraph_format.line_spacing = 1.5

    # 标题
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(data["title"])
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    run.font.size = Pt(18)
    run.bold = True
    set_spacing(p, before=24, after=12, line_spacing=1.5)

    # 摘要
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = p.add_run("摘　要：")
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    run.font.size = Pt(12)
    run.bold = True
    add_run_with_refs(p, data["abstract"])
    set_spacing(p, before=6, after=6, line_spacing=1.5)

    # 关键词
    p = doc.add_paragraph()
    run = p.add_run("关键词：")
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    run.font.size = Pt(12)
    run.bold = True
    run2 = p.add_run(data["keywords"])
    run2.font.name = "Times New Roman"
    run2._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    run2.font.size = Pt(12)
    set_spacing(p, before=6, after=12, line_spacing=1.5)

    # 正文
    for sec_data in data["sections"]:
        heading = sec_data["heading"]
        paragraphs = sec_data.get("paragraphs")
        is_main = sec_data.get("is_main", False)
        font_size = 15 if is_main else 14

        add_heading_paragraph(doc, heading, font_size, is_main)

        if paragraphs:
            for para_text in paragraphs:
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.first_line_indent = Pt(24)
                add_run_with_refs(p, para_text)
                set_spacing(p, before=0, after=0, line_spacing=1.5)

    # 参考文献标题
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("参考文献")
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    run.font.size = Pt(15)
    run.bold = True
    set_spacing(p, before=24, after=12, line_spacing=1.5)

    # 参考文献列表
    for i, ref in enumerate(data["references"]):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        ref_id = str(i + 1)
        bookmark_start = parse_xml(
            f'<w:bookmarkStart {nsdecls("w")} w:id="{i+100}" w:name="ref{ref_id}"/>'
        )
        p._p.append(bookmark_start)

        run = p.add_run(ref)
        run.font.name = "Times New Roman"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
        run.font.size = Pt(10.5)
        set_spacing(p, before=0, after=0, line_spacing=1.25)

        bookmark_end = parse_xml(
            f'<w:bookmarkEnd {nsdecls("w")} w:id="{i+100}"/>'
        )
        p._p.append(bookmark_end)

    output_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "城乡融合视域下乡村文化发展的逻辑困境与路径研究.docx"
    )
    doc.save(output_path)
    return output_path


if __name__ == "__main__":
    path = create_document()
    print(f"Done: {path}")
