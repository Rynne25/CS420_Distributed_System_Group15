# -*- coding: utf-8 -*-
import os
import sys
import shutil

# Ngăn Python tạo thư mục __pycache__ trong docs
sys.dont_write_bytecode = True

import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import zipfile
import re
import win32com.client

# Import dữ liệu nội dung từ module report_content
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import report_content as rc

# ---------------------------------------------------------------------------
# ĐƯỜNG DẪN TÀI NGUYÊN VÀ THƯ MỤC
# ---------------------------------------------------------------------------
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SCRATCH_REF_DIR = r"C:\Users\Rynne\.gemini\antigravity\brain\af864091-abfe-4d6a-ae8a-57b29fe03d90\scratch\vi"
REF_AC_PATH = os.path.join(SCRATCH_REF_DIR, "ref_ac.xml")
LOGO_TRANSPARENT_PATH = os.path.join(SCRATCH_REF_DIR, "logo_transparent.png")
IMG_DIR = os.path.join(SCRIPT_DIR, "IMG")
OUTPUT_DOCX = os.path.join(SCRIPT_DIR, "BaoCao_DoAn_Nhom15_CS420G.docx")

# ---------------------------------------------------------------------------
# CÁC HÀM TIỆN ÍCH ĐỊNH DẠNG XML VÀ TYPOGRAPHY CHUẨN FILE MẪU NHOM-03
# ---------------------------------------------------------------------------
def set_run_font(run, font_name="Times New Roman", size_pt=12, bold=False, italic=False, color_rgb=(0, 0, 0)):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor(*color_rgb)
    rPr = run._r.get_or_add_rPr()
    rFonts = parse_xml(
        f'<w:rFonts {nsdecls("w")} w:ascii="{font_name}" w:hAnsi="{font_name}" '
        f'w:cs="{font_name}" w:eastAsia="{font_name}"/>'
    )
    rPr.append(rFonts)
    if italic:
        rPr.append(parse_xml(f'<w:i {nsdecls("w")}/>'))
        rPr.append(parse_xml(f'<w:iCs {nsdecls("w")}/>'))

def set_cell_background(cell, fill_hex):
    """Đặt màu nền cho ô trong bảng"""
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shd)

def set_cell_margins(cell, top=75, bottom=75, left=100, right=100):
    """Đặt lề trong cho ô (dxa) rộng thoáng đúng chuẩn Nhom-03"""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for margin_name, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(margin_name)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_grid_borders(cell, color="000000", sz="4"):
    """Đặt viền 4 cạnh đầy đủ cho từng ô bảng theo chuẩn Nhom-03"""
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
        </w:tcBorders>
    ''')
    tcPr.append(borders)

def set_table_grid_borders(table, color="000000", sz="4"):
    """Đặt đường viền lưới 4 cạnh + đường chia dọc/ngang đầy đủ chuẩn Nhom-03"""
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def set_table_none_borders(table):
    """Xóa toàn bộ viền bảng (cho bảng thông tin bìa)"""
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="none"/>
            <w:bottom w:val="none"/>
            <w:left w:val="none"/>
            <w:right w:val="none"/>
            <w:insideH w:val="none"/>
            <w:insideV w:val="none"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def add_heading_1(doc, text, space_before=7, space_after=3.5):
    """Heading 1 chuẩn Nhom-03: 16pt Bold, Center, Black, Bottom Border sz=6"""
    h = doc.add_heading(text, level=1)
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h.paragraph_format.space_before = Pt(space_before)
    h.paragraph_format.space_after = Pt(space_after)
    h.paragraph_format.line_spacing = 1.18
    h.paragraph_format.keep_with_next = True
    
    for r in h.runs:
        set_run_font(r, "Times New Roman", 16, bold=True, color_rgb=(0, 0, 0))

    pPr = h._p.get_or_add_pPr()
    pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="6" w:space="4" w:color="000000"/></w:pBdr>')
    pPr.append(pBdr)
    return h

def add_toc_title(doc, text):
    """Tiêu đề Danh mục (MỤC LỤC, DANH MỤC HÌNH ẢNH, DANH MỤC BẢNG BIỂU) chuẩn Nhom-03:
    16pt Bold Center, không tự tham chiếu vào TOC."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.keep_with_next = True
    
    r = p.add_run(text)
    set_run_font(r, "Times New Roman", 16, bold=True, color_rgb=(0, 0, 0))
    return p

def add_heading_2(doc, text):
    """Heading 2 chuẩn Nhom-03: 14pt Bold, Left, Black, before=5.5pt, after=2.5pt"""
    h = doc.add_heading(text, level=2)
    h.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h.paragraph_format.space_before = Pt(5.5)
    h.paragraph_format.space_after = Pt(2.5)
    h.paragraph_format.line_spacing = 1.18
    h.paragraph_format.keep_with_next = True
    for r in h.runs:
        set_run_font(r, "Times New Roman", 14, bold=True, color_rgb=(0, 0, 0))
    return h

def add_heading_3(doc, text):
    """Heading 3 chuẩn Nhom-03: 13pt Bold + Italic, Left, Black, before=4pt, after=1.5pt"""
    h = doc.add_heading(text, level=3)
    h.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h.paragraph_format.space_before = Pt(4)
    h.paragraph_format.space_after = Pt(1.5)
    h.paragraph_format.line_spacing = 1.18
    h.paragraph_format.keep_with_next = True
    for r in h.runs:
        set_run_font(r, "Times New Roman", 13, bold=True, italic=True, color_rgb=(0, 0, 0))
    return h

def add_body_paragraph(doc, text, bold_prefix="", space_after=2.2, first_line_cm=0.8, line_spacing=1.20):
    """Đoạn văn thân bài chuẩn Nhom-03: Times New Roman 12pt, Justified, thụt đầu dòng 0.8cm, giãn dòng 1.20, after=2.2pt"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = line_spacing
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    if first_line_cm is not None and first_line_cm > 0:
        p.paragraph_format.first_line_indent = Cm(first_line_cm)
    
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        set_run_font(r_pre, "Times New Roman", 12, bold=True, color_rgb=(0, 0, 0))
        
    r = p.add_run(text)
    set_run_font(r, "Times New Roman", 12, bold=False, color_rgb=(0, 0, 0))
    return p

def add_bullet_item(doc, text, prefix="• "):
    """Bullet item chuẩn Nhom-03: thụt lề treo (left_indent=0.7cm, first_line_indent=-0.35cm), tự động in đậm cụm từ khóa trước dấu hai chấm"""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.18
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1.5)
    p.paragraph_format.left_indent = Cm(0.70)
    p.paragraph_format.first_line_indent = Cm(-0.35)

    if ":" in text:
        lead, rest = text.split(":", 1)
        if len(lead) <= 85:
            r_pre = p.add_run(f"{prefix}{lead.strip()}: ")
            set_run_font(r_pre, "Times New Roman", 12, bold=True, color_rgb=(0, 0, 0))
            r_body = p.add_run(rest.strip())
            set_run_font(r_body, "Times New Roman", 12, bold=False, color_rgb=(0, 0, 0))
            return p

    r_pre = p.add_run(prefix)
    set_run_font(r_pre, "Times New Roman", 12, bold=True, color_rgb=(0, 0, 0))
    r_body = p.add_run(text)
    set_run_font(r_body, "Times New Roman", 12, bold=False, color_rgb=(0, 0, 0))
    return p

def add_table_caption(doc, caption_text, table_num):
    """Chú thích Bảng TRÊN BẢNG với trường SEQ Bảng: Times New Roman 11.5pt Bold+Italic Center đúng chuẩn Nhom-03"""
    title_part = caption_text
    if ":" in caption_text:
        title_part = caption_text.split(":", 1)[1].strip()
        
    p_xml = f'''
        <w:p {nsdecls("w")}>
            <w:pPr>
                <w:pStyle w:val="Caption"/>
                <w:jc w:val="center"/>
                <w:keepNext/>
                <w:spacing w:before="90" w:after="50"/>
                <w:rPr>
                    <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>
                    <w:b/>
                    <w:i/>
                    <w:iCs/>
                    <w:sz w:val="23"/>
                    <w:color w:val="000000"/>
                </w:rPr>
            </w:pPr>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:b/><w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr>
                <w:t xml:space="preserve">Bảng </w:t>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:b/><w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr>
                <w:fldChar w:fldCharType="begin"/>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:b/><w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr>
                <w:instrText xml:space="preserve"> SEQ Bảng \\* ARABIC </w:instrText>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:b/><w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr>
                <w:fldChar w:fldCharType="separate"/>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:b/><w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr>
                <w:t>{table_num}</w:t>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:b/><w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr>
                <w:fldChar w:fldCharType="end"/>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:b/><w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr>
                <w:t xml:space="preserve">: {title_part}</w:t>
            </w:r>
        </w:p>
    '''
    doc.add_paragraph()
    p_last = doc.paragraphs[-1]
    new_p = parse_xml(p_xml)
    p_last._p.addnext(new_p)
    p_last._p.getparent().remove(p_last._p)

def add_figure_caption(doc, caption_text, fig_num):
    """Chú thích Hình DƯỚI HÌNH với trường SEQ Hình: Times New Roman 11.5pt Italic Center đúng chuẩn Nhom-03"""
    title_part = caption_text
    if ":" in caption_text:
        title_part = caption_text.split(":", 1)[1].strip()
        
    p_xml = f'''
        <w:p {nsdecls("w")}>
            <w:pPr>
                <w:pStyle w:val="Caption"/>
                <w:jc w:val="center"/>
                <w:spacing w:before="40" w:after="90"/>
                <w:rPr>
                    <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/>
                    <w:i/>
                    <w:iCs/>
                    <w:sz w:val="23"/>
                    <w:color w:val="000000"/>
                </w:rPr>
            </w:pPr>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:b/><w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr>
                <w:t xml:space="preserve">Hình </w:t>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:b/><w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr>
                <w:fldChar w:fldCharType="begin"/>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:b/><w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr>
                <w:instrText xml:space="preserve"> SEQ Hình \\* ARABIC </w:instrText>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:b/><w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr>
                <w:fldChar w:fldCharType="separate"/>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:b/><w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr>
                <w:t>{fig_num}</w:t>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:b/><w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr>
                <w:fldChar w:fldCharType="end"/>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:b/><w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr>
                <w:t xml:space="preserve">: </w:t>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr>
                <w:t xml:space="preserve">{title_part}</w:t>
            </w:r>
        </w:p>
    '''
    doc.add_paragraph()
    p_last = doc.paragraphs[-1]
    new_p = parse_xml(p_xml)
    p_last._p.addnext(new_p)
    p_last._p.getparent().remove(p_last._p)

def render_table(doc, tbl_data, table_num):
    """Vẽ bảng lưới 4 cạnh đen chuẩn Nhom-03: 11.5pt Times New Roman, nền tiêu đề #E7E6E6, nền dữ liệu #FFFFFF, rộng 16.0cm"""
    headers = tbl_data['headers']
    rows = tbl_data['rows']
    raw_widths = tbl_data.get('col_widths', [1.0] * len(headers))
    caption = tbl_data.get('caption', '')
    
    if caption:
        add_table_caption(doc, caption, table_num)

    total_raw = sum(raw_widths)
    target_cm = 16.0
    norm_widths_cm = [w * target_cm / total_raw for w in raw_widths]

    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_grid_borders(tbl, color="000000", sz="4")

    tblPr = tbl._tbl.tblPr
    tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    tblPr.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="9071" w:type="dxa"/>'))

    header_tr = tbl.rows[0]._tr
    header_trPr = header_tr.get_or_add_trPr()
    header_trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    header_trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

    for c_idx, h_text in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.width = Cm(norm_widths_cm[c_idx])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_background(cell, "E7E6E6")
        set_cell_grid_borders(cell, color="000000", sz="4")
        set_cell_margins(cell, top=75, bottom=75, left=95, right=95)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_before = Pt(1.5)
        p.paragraph_format.space_after = Pt(1.5)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(h_text)
        set_run_font(r, "Times New Roman", 11.5, bold=True, color_rgb=(0, 0, 0))

    for r_idx, row_values in enumerate(rows):
        row_tr = tbl.rows[r_idx + 1]._tr
        row_trPr = row_tr.get_or_add_trPr()
        row_trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        
        for c_idx, val in enumerate(row_values):
            cell = tbl.cell(r_idx + 1, c_idx)
            cell.width = Cm(norm_widths_cm[c_idx])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_background(cell, "FFFFFF")
            set_cell_grid_borders(cell, color="000000", sz="4")
            set_cell_margins(cell, top=60, bottom=60, left=95, right=95)
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_before = Pt(1.5)
            p.paragraph_format.space_after = Pt(1.5)
            
            if (c_idx == 0 and len(val) <= 4) or (len(headers) == 4 and c_idx == 2) or (len(headers) >= 5 and c_idx >= 1 and len(val) <= 18):
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                
            r = p.add_run(val)
            set_run_font(r, "Times New Roman", 11.5, bold=False, color_rgb=(0, 0, 0))

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(3)

def render_code_block(doc, code_data):
    """Vẽ hộp mã nguồn 2x1 đúng chuẩn Nhom-03:
    Row 0: nền #E5E7EB, Consolas 9.5pt Bold; Row 1: nền #FAFAFA, Consolas 9.5pt, viền #404040 sz=4"""
    title = code_data['title']
    code_text = code_data['code']

    tbl = doc.add_table(rows=2, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_grid_borders(tbl, color="404040", sz="4")

    tblPr = tbl._tbl.tblPr
    tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    tblPr.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="9071" w:type="dxa"/>'))

    for r_idx in range(2):
        trPr = tbl.rows[r_idx]._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

    c0 = tbl.cell(0, 0)
    c0.width = Cm(16.0)
    set_cell_background(c0, "E5E7EB")
    set_cell_grid_borders(c0, color="404040", sz="4")
    set_cell_margins(c0, top=55, bottom=55, left=110, right=110)
    p0 = c0.paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p0.paragraph_format.line_spacing = 1.15
    p0.paragraph_format.space_before = Pt(1)
    p0.paragraph_format.space_after = Pt(1)
    r0 = p0.add_run(title)
    set_run_font(r0, "Consolas", 9.5, bold=True, color_rgb=(0, 0, 0))

    c1 = tbl.cell(1, 0)
    c1.width = Cm(16.0)
    set_cell_background(c1, "FAFAFA")
    set_cell_grid_borders(c1, color="404040", sz="4")
    set_cell_margins(c1, top=70, bottom=70, left=110, right=110)
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_before = Pt(0)
    p1.paragraph_format.space_after = Pt(0)
    r1 = p1.add_run(code_text)
    set_run_font(r1, "Consolas", 9.5, bold=False, color_rgb=(0, 0, 0))

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(3)

def render_example_box(doc, box_data):
    """Vẽ hộp ví dụ minh họa 1x1 đúng chuẩn Nhom-03:
    Nền #F5F5F5, viền #404040 sz=6, Times New Roman 11.5pt"""
    title = box_data['title']
    lines = box_data['lines']

    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_grid_borders(tbl, color="404040", sz="6")

    tblPr = tbl._tbl.tblPr
    tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    tblPr.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="9071" w:type="dxa"/>'))

    trPr = tbl.rows[0]._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

    c0 = tbl.cell(0, 0)
    c0.width = Cm(16.0)
    set_cell_background(c0, "F5F5F5")
    set_cell_grid_borders(c0, color="404040", sz="4")
    set_cell_margins(c0, top=85, bottom=85, left=140, right=130)

    p_title = c0.paragraphs[0]
    p_title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_title.paragraph_format.line_spacing = 1.22
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(3)
    r_t = p_title.add_run(title)
    set_run_font(r_t, "Times New Roman", 11.5, bold=True, color_rgb=(0, 0, 0))

    for idx, line in enumerate(lines):
        p_l = c0.add_paragraph()
        p_l.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_l.paragraph_format.line_spacing = 1.22
        p_l.paragraph_format.space_before = Pt(0)
        p_l.paragraph_format.space_after = Pt(2 if idx < len(lines) - 1 else 0)
        if ":" in line:
            lead, rest = line.split(":", 1)
            r_lead = p_l.add_run(f"{lead}: ")
            set_run_font(r_lead, "Times New Roman", 11.5, bold=True, color_rgb=(0, 0, 0))
            r_rest = p_l.add_run(rest.strip())
            set_run_font(r_rest, "Times New Roman", 11.5, bold=False, color_rgb=(0, 0, 0))
        else:
            r_line = p_l.add_run(line)
            set_run_font(r_line, "Times New Roman", 11.5, bold=False, color_rgb=(0, 0, 0))

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(3)

def render_figure(doc, fig_data, fig_num):
    """Chèn hình ảnh sắc nét chuẩn Nhom-03"""
    filename = fig_data['filename']
    caption = fig_data.get('caption', '')
    width_in = Inches(fig_data.get('width', 4.8))
        
    img_path = os.path.join(IMG_DIR, filename)
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(5)
        p_img.paragraph_format.space_after = Pt(2)
        p_img.paragraph_format.keep_with_next = True
        run_img = p_img.add_run()
        run_img.add_picture(img_path, width=width_in)
        
        if caption:
            add_figure_caption(doc, caption, fig_num)
    else:
        p_err = doc.add_paragraph(f"[Ảnh minh họa: {caption}]")
        p_err.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_err.paragraph_format.space_after = Pt(4)

def render_formula(doc, formula_data):
    """Khối công thức toán học chuẩn Nhom-03:
    Bảng 1x2 rộng 16.0cm, viền 4 cạnh #808080 sz=4, nền #F9F9F9, chữ công thức 12pt Bold, số thứ tự 11.5pt Italic"""
    text = formula_data['text']
    name = formula_data['name']
    
    tbl = doc.add_table(rows=1, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_grid_borders(tbl, color="808080", sz="4")
    
    tblPr = tbl._tbl.tblPr
    tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    tblPr.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="9071" w:type="dxa"/>'))
    
    row = tbl.rows[0]
    row._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
    
    c0 = row.cells[0]
    c1 = row.cells[1]
    c0.width = Cm(14.1)
    c1.width = Cm(1.9)
    c0.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    c1.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    set_cell_background(c0, "F9F9F9")
    set_cell_background(c1, "F9F9F9")
    set_cell_grid_borders(c0, color="808080", sz="4")
    set_cell_grid_borders(c1, color="808080", sz="4")
    set_cell_margins(c0, top=70, bottom=70, left=110, right=110)
    set_cell_margins(c1, top=70, bottom=70, left=80, right=80)
    
    p0 = c0.paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p0.paragraph_format.line_spacing = 1.15
    p0.paragraph_format.space_before = Pt(1.5)
    p0.paragraph_format.space_after = Pt(1.5)
    r0 = p0.add_run(text)
    set_run_font(r0, "Times New Roman", 12, bold=True, color_rgb=(0, 0, 0))
    
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_before = Pt(1.5)
    p1.paragraph_format.space_after = Pt(1.5)
    r1 = p1.add_run(f"({name})")
    set_run_font(r1, "Times New Roman", 11.5, bold=False, italic=True, color_rgb=(0, 0, 0))
    
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(3)

def add_toc_field(doc, instr_text):
    """Chèn trường phức hợp TOC / TOF vào tài liệu"""
    p = doc.add_paragraph()
    p_xml = f'''
        <w:p {nsdecls("w")}>
            <w:pPr><w:spacing w:before="20" w:after="40"/></w:pPr>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:sz w:val="24"/><w:color w:val="000000"/></w:rPr>
                <w:fldChar w:fldCharType="begin"/>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:sz w:val="24"/><w:color w:val="000000"/></w:rPr>
                <w:instrText xml:space="preserve"> {instr_text} </w:instrText>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:sz w:val="24"/><w:color w:val="000000"/></w:rPr>
                <w:fldChar w:fldCharType="separate"/>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:sz w:val="24"/><w:color w:val="000000"/></w:rPr>
                <w:t>Đang cập nhật danh mục...</w:t>
            </w:r>
            <w:r>
                <w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="Times New Roman"/><w:sz w:val="24"/><w:color w:val="000000"/></w:rPr>
                <w:fldChar w:fldCharType="end"/>
            </w:r>
        </w:p>
    '''
    new_p = parse_xml(p_xml)
    p._p.addnext(new_p)
    p._p.getparent().remove(p._p)

# ---------------------------------------------------------------------------
# XÂY DỰNG TOÀN BỘ VĂN BẢN (BUILD DOCUMENT)
# ---------------------------------------------------------------------------
def build_report_document():
    doc = Document()

    # SECTION 0: TRANG BÌA (Cover Page) - Khớp chính xác tỷ lệ của Nhom-03
    sec0 = doc.sections[0]
    sec0.top_margin = Cm(2.0)
    sec0.bottom_margin = Cm(2.0)
    sec0.left_margin = Cm(2.0)
    sec0.right_margin = Cm(2.0)
    sec0.different_first_page_header_footer = True

    p_edu = doc.add_paragraph()
    p_edu.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_edu.paragraph_format.space_before = Pt(36)
    p_edu.paragraph_format.space_after = Pt(3)
    p_edu.paragraph_format.line_spacing = 1.15
    r_edu = p_edu.add_run("BỘ GIÁO DỤC VÀ ĐÀO TẠO")
    set_run_font(r_edu, "Times New Roman", 13, bold=True, color_rgb=(0x1F, 0x4E, 0x79))

    p_uni = doc.add_paragraph()
    p_uni.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_uni.paragraph_format.space_before = Pt(0)
    p_uni.paragraph_format.space_after = Pt(4)
    p_uni.paragraph_format.line_spacing = 1.15
    r_uni = p_uni.add_run("ĐẠI HỌC DUY TÂN")
    set_run_font(r_uni, "Times New Roman", 14, bold=True, color_rgb=(0x1F, 0x4E, 0x79))

    p_sch = doc.add_paragraph()
    p_sch.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sch.paragraph_format.space_before = Pt(0)
    p_sch.paragraph_format.space_after = Pt(10)
    p_sch.paragraph_format.line_spacing = 1.15
    r_sch = p_sch.add_run("TRƯỜNG KHOA HỌC MÁY TÍNH")
    set_run_font(r_sch, "Times New Roman", 13.5, bold=True, color_rgb=(0, 0, 0))

    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(4)
    p_logo.paragraph_format.space_after = Pt(10)
    if os.path.exists(LOGO_TRANSPARENT_PATH):
        p_logo.add_run().add_picture(LOGO_TRANSPARENT_PATH, width=Inches(1.9685))

    p_main_title = doc.add_paragraph()
    p_main_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_main_title.paragraph_format.space_before = Pt(10)
    p_main_title.paragraph_format.space_after = Pt(4)
    p_main_title.paragraph_format.line_spacing = 1.15
    r_main_title = p_main_title.add_run(rc.METADATA['title'])
    set_run_font(r_main_title, "Times New Roman", 18, bold=True, color_rgb=(0x1F, 0x4E, 0x79))

    p_course = doc.add_paragraph()
    p_course.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_course.paragraph_format.space_before = Pt(2)
    p_course.paragraph_format.space_after = Pt(12)
    p_course.paragraph_format.line_spacing = 1.15
    r_course = p_course.add_run(rc.METADATA['subject'])
    set_run_font(r_course, "Times New Roman", 13, bold=True, color_rgb=(0, 0, 0))

    p_dt_lbl = doc.add_paragraph()
    p_dt_lbl.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_dt_lbl.paragraph_format.space_before = Pt(4)
    p_dt_lbl.paragraph_format.space_after = Pt(6)
    p_dt_lbl.paragraph_format.line_spacing = 1.15
    r_dt_lbl = p_dt_lbl.add_run("ĐỀ TÀI:")
    set_run_font(r_dt_lbl, "Times New Roman", 13, bold=True, italic=True, color_rgb=(0x33, 0x33, 0x33))

    p_topic = doc.add_paragraph()
    p_topic.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_topic.paragraph_format.space_before = Pt(0)
    p_topic.paragraph_format.space_after = Pt(18)
    p_topic.paragraph_format.line_spacing = 1.3
    r_topic = p_topic.add_run(
        "NGHIÊN CỨU KIẾN TRÚC PHÂN TÁN CỦA GITHUB/GITLAB\n"
        "VÀ TRIỂN KHAI HỆ THỐNG ĐIỀU PHỐI\n"
        "TÍNH TOÁN SONG SONG"
    )
    set_run_font(r_topic, "Times New Roman", 13.5, bold=True, color_rgb=(0x1F, 0x4E, 0x79))

    tbl_info = doc.add_table(rows=5, cols=2)
    tbl_info.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_none_borders(tbl_info)

    col0_w = Cm(5.4)
    col1_w = Cm(9.0)
    info_rows = [
        ("Giảng viên hướng dẫn:", "TS. NGUYỄN MINH NHẬT"),
        ("Lớp học phần:", f"{rc.METADATA['class_code']}"),
        ("Thành viên 1:", f"{rc.METADATA['members'][0][0]}  –  MSSV: {rc.METADATA['members'][0][1]}"),
        ("Thành viên 2:", f"{rc.METADATA['members'][1][0]}  –  MSSV: {rc.METADATA['members'][1][1]}"),
        ("Thành viên 3:", f"{rc.METADATA['members'][2][0]}  –  MSSV: {rc.METADATA['members'][2][1]}")
    ]

    for r_idx, (label, val) in enumerate(info_rows):
        c0 = tbl_info.cell(r_idx, 0)
        c1 = tbl_info.cell(r_idx, 1)
        c0.width = col0_w
        c1.width = col1_w
        set_cell_margins(c0, top=65, bottom=65, left=50, right=40)
        set_cell_margins(c1, top=65, bottom=65, left=40, right=50)
        
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p0.paragraph_format.line_spacing = 1.15
        p0.paragraph_format.space_before = Pt(1)
        p0.paragraph_format.space_after = Pt(1)
        r0 = p0.add_run(label)
        set_run_font(r0, "Times New Roman", 13, bold=True, color_rgb=(0, 0, 0))
        
        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p1.paragraph_format.line_spacing = 1.15
        p1.paragraph_format.space_before = Pt(1)
        p1.paragraph_format.space_after = Pt(1)
        r1 = p1.add_run(val)
        set_run_font(r1, "Times New Roman", 13, bold=("TS." in val), color_rgb=(0, 0, 0))

    p_bot = doc.add_paragraph()
    p_bot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_bot.paragraph_format.space_before = Pt(110)
    p_bot.paragraph_format.space_after = Pt(0)
    r_bot = p_bot.add_run(rc.METADATA['location'])
    set_run_font(r_bot, "Times New Roman", 13, bold=True, color_rgb=(0x1F, 0x4E, 0x79))

    # =========================================================================
    # SECTION 1: CÁC TRANG DANH MỤC ĐẦU BÁO CÁO (Front Matter)
    # =========================================================================
    sec1 = doc.add_section()
    sec1.top_margin = Cm(2.0)
    sec1.bottom_margin = Cm(2.5)
    sec1.left_margin = Cm(3.0)
    sec1.right_margin = Cm(2.0)
    sec1.different_first_page_header_footer = False

    sec1_hdr = sec1.header
    sec1_hdr.is_linked_to_previous = False
    sec1_ftr = sec1.footer
    sec1_ftr.is_linked_to_previous = False

    # Trang i: BẢNG PHÂN CHIA CÔNG VIỆC THÀNH VIÊN
    add_heading_1(doc, "BẢNG PHÂN CHIA CÔNG VIỆC THÀNH VIÊN", space_before=4, space_after=6)
    render_table(doc, rc.TEAM_TASKS, table_num=1)

    doc.add_page_break()

    # Trang ii: LỜI MỞ ĐẦU
    add_heading_1(doc, "LỜI MỞ ĐẦU", space_before=6, space_after=6)
    for pref_p in rc.PREFACE_PARAGRAPHS:
        add_body_paragraph(doc, pref_p, space_after=6.0, first_line_cm=0.8, line_spacing=1.30)

    doc.add_page_break()

    # Trang ii-iii: MỤC LỤC TỰ ĐỘNG
    add_toc_title(doc, "MỤC LỤC")
    add_toc_field(doc, r'TOC \o "1-3" \h \z \u')

    doc.add_page_break()

    # Trang iv: DANH MỤC HÌNH ẢNH & DANH MỤC BẢNG BIỂU
    add_toc_title(doc, "DANH MỤC HÌNH ẢNH")
    add_toc_field(doc, r'TOC \h \z \c "Hình"')

    p_gap = doc.add_paragraph()
    p_gap.paragraph_format.space_before = Pt(6)
    p_gap.paragraph_format.space_after = Pt(6)

    add_toc_title(doc, "DANH MỤC BẢNG BIỂU")
    add_toc_field(doc, r'TOC \h \z \c "Bảng"')

    # =========================================================================
    # SECTION 2: THÂN BÀI CHÍNH (Main Body)
    # =========================================================================
    sec2 = doc.add_section()
    sec2.top_margin = Cm(2.0)
    sec2.bottom_margin = Cm(2.5)
    sec2.left_margin = Cm(3.0)
    sec2.right_margin = Cm(2.0)
    sec2.different_first_page_header_footer = False

    sec2_hdr = sec2.header
    sec2_hdr.is_linked_to_previous = False
    sec2_ftr = sec2.footer
    sec2_ftr.is_linked_to_previous = False

    tbl_counter = 2
    fig_counter = 1

    for ch_idx, ch in enumerate(rc.CHAPTERS):
        if ch_idx > 0:
            doc.add_page_break()
        add_heading_1(doc, ch['title'])
        for sec in ch.get('sections', []):
            add_heading_2(doc, sec['title'])
            for sub in sec.get('subsections', []):
                add_heading_3(doc, sub['title'])
                for item in sub.get('content', []):
                    item_type = item.get('type')
                    if item_type == 'paragraph':
                        add_body_paragraph(doc, item['text'], space_after=2.0, first_line_cm=0.8, line_spacing=1.18)
                    elif item_type == 'bullet':
                        add_bullet_item(doc, item['text'], prefix=item.get('prefix', '• '))
                    elif item_type == 'table':
                        tbl_id = item['id']
                        if tbl_id in rc.TABLES:
                            render_table(doc, rc.TABLES[tbl_id], table_num=tbl_counter)
                            tbl_counter += 1
                    elif item_type == 'image':
                        fig_id = item['id']
                        if fig_id in rc.FIGURES:
                            render_figure(doc, rc.FIGURES[fig_id], fig_num=fig_counter)
                            fig_counter += 1
                    elif item_type == 'formula':
                        formula_id = item['id']
                        if formula_id in rc.FORMULAS:
                            render_formula(doc, rc.FORMULAS[formula_id])
                    elif item_type == 'code':
                        code_id = item['id']
                        if code_id in rc.CODE_BLOCKS:
                            render_code_block(doc, rc.CODE_BLOCKS[code_id])
                    elif item_type == 'example_box':
                        box_id = item['id']
                        if box_id in rc.EXAMPLE_BOXES:
                            render_example_box(doc, rc.EXAMPLE_BOXES[box_id])

    # KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN tiếp nối ngay sau 2.5 không bị ngắt trang lãng phí
    p_kc_gap = doc.add_paragraph()
    p_kc_gap.paragraph_format.space_before = Pt(4)
    p_kc_gap.paragraph_format.space_after = Pt(2)
    add_heading_1(doc, rc.CONCLUSION['title'], space_before=10, space_after=4)
    if rc.CONCLUSION.get('intro'):
        add_body_paragraph(doc, rc.CONCLUSION['intro'], space_after=2.0, first_line_cm=0.8, line_spacing=1.18)
    for c_sec in rc.CONCLUSION.get('sections', []):
        add_heading_2(doc, c_sec['title'])
        items_list = c_sec.get('items', []) or c_sec.get('content', [])
        for item in items_list:
            if isinstance(item, str):
                add_bullet_item(doc, item, prefix="• ")
            elif isinstance(item, dict):
                i_type = item.get('type')
                if i_type == 'paragraph':
                    add_body_paragraph(doc, item['text'], space_after=2.0, first_line_cm=0.8, line_spacing=1.18)
                elif i_type == 'bullet':
                    add_bullet_item(doc, item['text'], prefix=item.get('prefix', '• '))

    doc.add_page_break()

    # TÀI LIỆU THAM KHẢO (Trang riêng trang trọng như Nhom-03)
    add_heading_1(doc, "TÀI LIỆU THAM KHẢO")
    for ref_str in rc.REFERENCES:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ref.paragraph_format.line_spacing = 1.35
        p_ref.paragraph_format.left_indent = Cm(1.0)
        p_ref.paragraph_format.first_line_indent = Cm(-1.0)
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(6.0)
        r = p_ref.add_run(ref_str)
        set_run_font(r, "Times New Roman", 12, bold=False, color_rgb=(0, 0, 0))

    temp_docx = os.path.join(SCRIPT_DIR, "temp_report.docx")
    doc.save(temp_docx)
    print(f"[+] Đã tạo file docx thô tại: {temp_docx}")
    return temp_docx

# ---------------------------------------------------------------------------
# HẬU XỬ LÝ XML (Post-Processing)
# ---------------------------------------------------------------------------
def post_process_docx(temp_docx, target_docx):
    with open(REF_AC_PATH, "r", encoding="utf-8") as f:
        ref_ac_xml = f.read()

    with zipfile.ZipFile(temp_docx, "r") as z_in:
        all_files = {name: z_in.read(name) for name in z_in.namelist()}
        doc_xml = all_files["word/document.xml"].decode("utf-8")
        styles_xml = all_files.get("word/styles.xml", b"").decode("utf-8")
        theme_xml = all_files.get("word/theme/theme1.xml", b"").decode("utf-8")

    if theme_xml:
        theme_xml = re.sub(r'typeface="Calibri[^"]*"', 'typeface="Times New Roman"', theme_xml)
        theme_xml = re.sub(r'typeface="Cambria[^"]*"', 'typeface="Times New Roman"', theme_xml)
        all_files["word/theme/theme1.xml"] = theme_xml.encode("utf-8")

    if styles_xml:
        styles_xml = re.sub(r'w:asciiTheme="[^"]*"', 'w:ascii="Times New Roman"', styles_xml)
        styles_xml = re.sub(r'w:hAnsiTheme="[^"]*"', 'w:hAnsi="Times New Roman"', styles_xml)
        styles_xml = re.sub(r'w:cstheme="[^"]*"', 'w:cs="Times New Roman"', styles_xml)
        styles_xml = re.sub(r'w:eastAsiaTheme="[^"]*"', 'w:eastAsia="Times New Roman"', styles_xml)
        styles_xml = re.sub(r'w:val="Calibri[^"]*"', 'w:val="Times New Roman"', styles_xml)
        styles_xml = re.sub(r'w:val="Cambria[^"]*"', 'w:val="Times New Roman"', styles_xml)
        
        styles_xml = styles_xml.replace('w:styleId="u1"', 'w:styleId="Heading1"')
        styles_xml = styles_xml.replace('w:styleId="u2"', 'w:styleId="Heading2"')
        styles_xml = styles_xml.replace('w:styleId="u3"', 'w:styleId="Heading3"')
        
        if 'w:styleId="Caption"' not in styles_xml:
            caption_style_xml = (
                '<w:style w:type="paragraph" w:styleId="Caption">'
                '<w:name w:val="caption"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/>'
                '<w:pPr><w:jc w:val="center"/><w:spacing w:before="80" w:after="80"/></w:pPr>'
                '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
                '<w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr></w:style>'
            )
            styles_xml = styles_xml.replace('</w:styles>', caption_style_xml + '</w:styles>')
        else:
            styles_xml = re.sub(
                r'(<w:style[^>]*w:styleId="Caption"[^>]*>.*?<w:rPr>)(.*?)(</w:rPr>)',
                r'\1<w:i/><w:iCs/>\2\3',
                styles_xml,
                flags=re.DOTALL
            )

        # Giảm khoảng cách dòng và sau đoạn cho các style Mục lục (Mucluc1, Mucluc2, Mucluc3)
        styles_xml = re.sub(
            r'(<w:style[^>]*w:styleId="Mucluc[123]"[^>]*>.*?<w:pPr>)(.*?)(</w:pPr>)',
            r'\1<w:spacing w:before="0" w:after="20" w:line="240" w:lineRule="auto"/>\3',
            styles_xml,
            flags=re.DOTALL
        )
            
        all_files["word/styles.xml"] = styles_xml.encode("utf-8")

    doc_xml = doc_xml.replace('w:val="u1"', 'w:val="Heading1"')
    doc_xml = doc_xml.replace('w:val="u2"', 'w:val="Heading2"')
    doc_xml = doc_xml.replace('w:val="u3"', 'w:val="Heading3"')

    doc_xml = re.sub(r'<wp:extent cx="17999\d+" cy="52781\d+"/>', r'<wp:extent cx="1800000" cy="527819"/>', doc_xml)
    doc_xml = re.sub(r'<a:ext cx="17999\d+" cy="52781\d+"/>', r'<a:ext cx="1800000" cy="527819"/>', doc_xml)

    body_idx = doc_xml.find("<w:body>") + 8
    first_p_border = (
        '<w:p w14:paraId="19FE4AC5" w14:textId="77777777" w:rsidR="00FA7CC2" w:rsidRDefault="003A0F67">'
        '<w:pPr><w:spacing w:after="0" w:line="20" w:lineRule="exact"/></w:pPr>'
        '<w:r w:rsidRPr="008E7551">'
        '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:noProof/><w:szCs w:val="26"/></w:rPr>'
        + ref_ac_xml +
        '</w:r>'
        '</w:p>'
    )
    doc_xml = doc_xml[:body_idx] + first_p_border + doc_xml[body_idx:]

    sec0_mar = '<w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="708" w:footer="708" w:gutter="0"/><w:cols w:space="708"/><w:titlePg/>'
    sec1_mar = '<w:pgMar w:top="1134" w:right="1134" w:bottom="1417" w:left="1701" w:header="708" w:footer="708" w:gutter="0"/><w:pgNumType w:fmt="lowerRoman" w:start="1"/><w:cols w:space="708"/>'
    sec2_mar = '<w:pgMar w:top="1134" w:right="1134" w:bottom="1417" w:left="1701" w:header="708" w:footer="708" w:gutter="0"/><w:pgNumType w:start="1"/><w:cols w:space="708"/>'

    sects = list(re.finditer(r'<w:sectPr\b.*?</w:sectPr>', doc_xml, flags=re.DOTALL))
    if len(sects) >= 3:
        s0_str = sects[0].group(0)
        s0_new = re.sub(r'<w:pgMar[^>]*/>', sec0_mar, s0_str)
        doc_xml = doc_xml[:sects[0].start()] + s0_new + doc_xml[sects[0].end():]
        
        sects = list(re.finditer(r'<w:sectPr\b.*?</w:sectPr>', doc_xml, flags=re.DOTALL))
        s1_str = sects[1].group(0)
        s1_new = re.sub(r'<w:pgMar[^>]*/>', sec1_mar, s1_str)
        doc_xml = doc_xml[:sects[1].start()] + s1_new + doc_xml[sects[1].end():]

        sects = list(re.finditer(r'<w:sectPr\b.*?</w:sectPr>', doc_xml, flags=re.DOTALL))
        s2_str = sects[2].group(0)
        s2_new = re.sub(r'<w:pgMar[^>]*/>', sec2_mar, s2_str)
        doc_xml = doc_xml[:sects[2].start()] + s2_new + doc_xml[sects[2].end():]

    empty_hdr = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<w:hdr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:p/>'
        '</w:hdr>'
    )
    for name in list(all_files.keys()):
        if name.startswith("word/header") and name.endswith(".xml"):
            all_files[name] = empty_hdr.encode("utf-8")

    plain_ftr = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<w:ftr xmlns:wpc="http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas" '
        'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" '
        'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml">'
        '<w:p w14:paraId="7FE12BAD" w14:textId="69FA0C90">'
        '<w:pPr><w:jc w:val="right"/></w:pPr>'
        '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:color w:val="000000"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr>'
        '<w:t xml:space="preserve">Trang </w:t></w:r>'
        '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:b/><w:color w:val="000000"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr>'
        '<w:fldChar w:fldCharType="begin"/></w:r>'
        '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:b/><w:color w:val="000000"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr>'
        '<w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
        '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:b/><w:color w:val="000000"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr>'
        '<w:fldChar w:fldCharType="separate"/></w:r>'
        '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:b/><w:color w:val="000000"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr>'
        '<w:t>1</w:t></w:r>'
        '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:b/><w:color w:val="000000"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr>'
        '<w:fldChar w:fldCharType="end"/></w:r>'
        '</w:p>'
        '</w:ftr>'
    )
    for name in list(all_files.keys()):
        if name.startswith("word/footer") and name.endswith(".xml"):
            all_files[name] = plain_ftr.encode("utf-8")

    all_files["word/document.xml"] = doc_xml.encode("utf-8")

    with zipfile.ZipFile(target_docx, "w", compression=zipfile.ZIP_DEFLATED) as z_out:
        for name, content in all_files.items():
            z_out.writestr(name, content)

    if os.path.exists(temp_docx):
        os.remove(temp_docx)

    print(f"[+] Đã xuất file docx đã xử lý XML tại: {target_docx}")

# ---------------------------------------------------------------------------
# CẬP NHẬT TRƯỜNG TỰ ĐỘNG BẰNG MICROSOFT WORD COM
# ---------------------------------------------------------------------------
def update_word_com(docx_path):
    abs_path = os.path.abspath(docx_path)
    print(f"[*] Bắt đầu cập nhật trường tự động bằng Microsoft Word COM: {abs_path}")
    
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    word.DisplayAlerts = False
    try:
        doc = word.Documents.Open(abs_path)
        doc.Fields.Update()
        for toc in doc.TablesOfContents:
            toc.Update()
        for tof in doc.TablesOfFigures:
            tof.Update()

        for p in doc.Paragraphs:
            st_name = p.Style.NameLocal
            p_txt = p.Range.Text
            if (st_name in ["TOC 1", "TOC 2", "TOC 3", "Mục lục 1", "Mục lục 2", "Mục lục 3", 
                            "Mucluc1", "Mucluc2", "Mucluc3", "Table of Figures", "table of figures", 
                            "Bảng hình minh họa", "Banghinhminhhoa"] or 
                ("\t" in p_txt and ("CHƯƠNG" in p_txt or "Hình " in p_txt or "Bảng " in p_txt))):
                rng = p.Range
                rng.Font.Name = "Times New Roman"
                rng.Font.Italic = False
                rng.Font.Underline = 0
                rng.Font.Color = 0x000000

                # Kiểm tra mục lục hay danh mục hình/bảng để đặt kích thước tối ưu
                is_tof = (st_name in ["Table of Figures", "table of figures", "Bảng hình minh họa", "Banghinhminhhoa"] or 
                          p_txt.startswith("Hình ") or p_txt.startswith("Bảng "))
                
                if is_tof:
                    rng.Font.Size = 11.5
                    p.Format.LineSpacingRule = 4
                    p.Format.LineSpacing = 13.5
                    p.Format.SpaceBefore = 1.0
                    p.Format.SpaceAfter = 1.0
                    rng.Font.Bold = False
                    colon_pos = p_txt.find(":")
                    if 0 < colon_pos <= 10:
                        prefix_rng = doc.Range(rng.Start, rng.Start + colon_pos + 1)
                        prefix_rng.Font.Bold = True
                else:
                    # Mục lục: 11pt, line spacing 12.5pt để 35 mục khớp trọn vẹn trong đúng 1 trang iii
                    rng.Font.Size = 11
                    p.Format.LineSpacingRule = 4
                    p.Format.LineSpacing = 12.5
                    p.Format.SpaceBefore = 0.5
                    p.Format.SpaceAfter = 0.5
                    if (st_name in ["TOC 1", "Mục lục 1", "Mucluc1"] or 
                        any(k in p_txt for k in ["CHƯƠNG", "KẾT LUẬN", "TÀI LIỆU", "BẢNG PHÂN CHIA", "LỜI MỞ ĐẦU"])):
                        rng.Font.Bold = True
                    else:
                        rng.Font.Bold = False

        doc.Save()
        page_count = doc.ComputeStatistics(2)
        print(f"[+] Microsoft Word COM cập nhật thành công! Tổng số trang: {page_count}")
        doc.Close(False)
        return page_count
    finally:
        word.Quit()

# ---------------------------------------------------------------------------
# BƯỚC HẬU XỬ LÝ XML CUỐI CÙNG SAU KHI WORD COM LƯU FILE
# ---------------------------------------------------------------------------
def final_xml_touch(target_docx):
    with zipfile.ZipFile(target_docx, "r") as z_in:
        all_files = {name: z_in.read(name) for name in z_in.namelist()}
        doc_xml = all_files["word/document.xml"].decode("utf-8")
        styles_xml = all_files.get("word/styles.xml", b"").decode("utf-8")
        theme_xml = all_files.get("word/theme/theme1.xml", b"").decode("utf-8")

    doc_xml = doc_xml.replace('w:val="u1"', 'w:val="Heading1"').replace('w:val="u2"', 'w:val="Heading2"').replace('w:val="u3"', 'w:val="Heading3"')
    
    if styles_xml:
        styles_xml = styles_xml.replace('w:styleId="u1"', 'w:styleId="Heading1"').replace('w:styleId="u2"', 'w:styleId="Heading2"').replace('w:styleId="u3"', 'w:styleId="Heading3"')
        styles_xml = re.sub(r'w:val="Calibri[^"]*"', 'w:val="Times New Roman"', styles_xml)
        styles_xml = re.sub(r'w:val="Cambria[^"]*"', 'w:val="Times New Roman"', styles_xml)
        
        if 'w:styleId="Caption"' not in styles_xml:
            caption_style_xml = (
                '<w:style w:type="paragraph" w:styleId="Caption">'
                '<w:name w:val="caption"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/>'
                '<w:pPr><w:jc w:val="center"/><w:spacing w:before="80" w:after="80"/></w:pPr>'
                '<w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
                '<w:i/><w:iCs/><w:sz w:val="23"/><w:color w:val="000000"/></w:rPr></w:style>'
            )
            styles_xml = styles_xml.replace('</w:styles>', caption_style_xml + '</w:styles>')
        elif '<w:i/>' not in styles_xml.split('w:styleId="Caption"')[1].split('</w:style>')[0]:
            styles_xml = re.sub(
                r'(<w:style[^>]*w:styleId="Caption"[^>]*>.*?<w:rPr>)(.*?)(</w:rPr>)',
                r'\1<w:i/><w:iCs/>\2\3',
                styles_xml,
                flags=re.DOTALL
            )

    if theme_xml:
        theme_xml = re.sub(r'typeface="Calibri[^"]*"', 'typeface="Times New Roman"', theme_xml)
        theme_xml = re.sub(r'typeface="Cambria[^"]*"', 'typeface="Times New Roman"', theme_xml)
        all_files["word/theme/theme1.xml"] = theme_xml.encode("utf-8")

    def clean_toc_paragraphs(p_match):
        p_xml = p_match.group(0)
        if any(k in p_xml for k in ['w:val="Mucluc', 'w:val="Banghinhminhhoa', 'w:val="TOC', 'w:val="TableofFigures', 'w:val="toc']):
            p_xml = re.sub(r'<w:i\b[^>]*/>', '', p_xml)
            p_xml = re.sub(r'<w:iCs\b[^>]*/>', '', p_xml)
            if any(k in p_xml for k in ['w:val="Mucluc1"', 'w:val="TOC1"', 'w:val="toc 1"']):
                def bold_toc1_run(r_m):
                    r_str = r_m.group(0)
                    if '<w:tab/>' in r_str:
                        r_str = re.sub(r'<w:b\b[^>]*/>', '', r_str)
                        r_str = re.sub(r'<w:bCs\b[^>]*/>', '', r_str)
                        return r_str
                    if '<w:t' in r_str and '<w:b/>' not in r_str and '<w:b ' not in r_str:
                        if '<w:rPr>' in r_str:
                            r_str = r_str.replace('<w:rPr>', '<w:rPr><w:b/><w:bCs/>', 1)
                        else:
                            r_str = r_str.replace('<w:r>', '<w:r><w:rPr><w:b/><w:bCs/></w:rPr>', 1)
                    return r_str
                p_xml = re.sub(r'<w:r\b.*?</w:r>', bold_toc1_run, p_xml, flags=re.DOTALL)
        return p_xml

    doc_xml = re.sub(r'<w:p\b.*?</w:p>', clean_toc_paragraphs, doc_xml, flags=re.DOTALL)
    doc_xml = re.sub(r'w:color="505050"', 'w:color="000000"', doc_xml)

    all_files["word/document.xml"] = doc_xml.encode("utf-8")
    all_files["word/styles.xml"] = styles_xml.encode("utf-8")

    with zipfile.ZipFile(target_docx, "w", compression=zipfile.ZIP_DEFLATED) as z_out:
        for name, content in all_files.items():
            z_out.writestr(name, content)

    for root, dirs, files in os.walk(SCRIPT_DIR):
        if "__pycache__" in dirs:
            shutil.rmtree(os.path.join(root, "__pycache__"), ignore_errors=True)

def main():
    print("=== BẮT ĐẦU QUY TRÌNH TẠO BÁO CÁO WORD CS420G CHUẨN MẪU NHOM-03 ===")
    temp_docx = build_report_document()
    post_process_docx(temp_docx, OUTPUT_DOCX)
    page_count = update_word_com(OUTPUT_DOCX)
    final_xml_touch(OUTPUT_DOCX)
    print(f"=== HOÀN TẤT: {OUTPUT_DOCX} | SỐ TRANG: {page_count} ===")

if __name__ == "__main__":
    main()
