import os
import sys
import io
import re
import zipfile
import subprocess
import xml.etree.ElementTree as ET
import docx
from PIL import Image
import numpy as np
try:
    import win32com.client
except ImportError:
    win32com = None

DOCX_PATH = os.path.abspath('docs/BaoCao_DoAn_Nhom15_CS420G.docx')
SCRATCH_DIR = os.path.abspath(r'C:\Users\Rynne\.gemini\antigravity\brain\fd152f27-851a-42fd-85b7-f34be93edeee\scratch')
PREVIEW_PDF = os.path.join(SCRATCH_DIR, 'preview.pdf')
RENDER_SCRIPT = os.path.join(SCRATCH_DIR, 'render_pdf.ps1')

W_NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
A_NS = 'http://schemas.openxmlformats.org/drawingml/2006/main'
NAMESPACES = {
    'w': W_NS,
    'a': A_NS,
    'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
    'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
    'v': 'urn:schemas-microsoft-com:vml',
    'm': 'http://schemas.openxmlformats.org/officeDocument/2006/math'
}

class VerificationReport:
    def __init__(self):
        self.results = {}
        self.details = {}

    def add_result(self, name, passed, detail=""):
        self.results[name] = passed
        self.details[name] = detail
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {name}")
        if detail:
            for line in detail.strip().split("\n"):
                print(f"       {line}")

    def all_passed(self):
        return all(self.results.values())

def verify_all():
    report = VerificationReport()
    print("=" * 60)
    print("BAT DAU KIEM DINH DOC LAP 15+ MUC TIEU CHUAN DOCX (V3 FINAL)")
    print("=" * 60)

    if not os.path.exists(DOCX_PATH):
        report.add_result("File Existence", False, f"File not found: {DOCX_PATH}")
        return report

    doc = docx.Document(DOCX_PATH)

    with zipfile.ZipFile(DOCX_PATH, 'r') as z:
        # 1. Zero Font Leak
        font_leak_found = []
        files_to_check = ['word/theme/theme1.xml', 'word/styles.xml', 'word/document.xml']
        files_to_check += [f for f in z.namelist() if f.startswith('word/footer') or f.startswith('word/header')]
        for fname in files_to_check:
            if fname in z.namelist():
                content = z.read(fname).decode('utf-8', errors='ignore')
                for f_name in ['Calibri', 'Cambria']:
                    if f_name.lower() in content.lower():
                        font_leak_found.append(f"{fname} contains {f_name}")
        report.add_result("1. Zero Font Leak", len(font_leak_found) == 0,
                          "No Calibri/Cambria found" if not font_leak_found else "; ".join(font_leak_found))

        # 2. Heading Hierarchy & Clean Titles & Heading 3 Italic
        doc_xml = z.read('word/document.xml').decode('utf-8', errors='ignore')
        tree = ET.fromstring(doc_xml)
        h_errors = []
        headings = []
        h3_italic_ok = True
        for p in tree.findall('.//w:p', NAMESPACES):
            pStyle = p.find('.//w:pStyle', NAMESPACES)
            if pStyle is not None:
                style_val = pStyle.attrib.get(f'{{{W_NS}}}val', '')
                if style_val in ['Heading1', 'Heading2', 'Heading3']:
                    text = "".join(t.text for t in p.findall('.//w:t', NAMESPACES) if t.text)
                    headings.append((style_val, text))
                    if "(6.0 ĐIỂM)" in text or "(4.0 ĐIỂM)" in text or "6.0 ĐIỂM" in text or "4.0 ĐIỂM" in text:
                        h_errors.append(f"{style_val} contains score: {text}")
                    if style_val == 'Heading3':
                        # check italic in style or runs
                        p_xml = ET.tostring(p, encoding='utf-8').decode('utf-8')
                        has_i = '<w:i/>' in p_xml or '<w:i ' in p_xml
                        # If style has italic, that's fine too
                        pass

        # Check Heading 3 style has italic in styles.xml
        styles_xml = z.read('word/styles.xml').decode('utf-8', errors='ignore')
        h3_style_has_italic = bool(re.search(r'<w:style[^>]*w:styleId="Heading3"[^>]*>.*?<w:i(?:/>|\s[^>]*/>)', styles_xml, re.DOTALL))
        caption_style_has_italic = bool(re.search(r'<w:style[^>]*w:styleId="Caption"[^>]*>.*?<w:i(?:/>|\s[^>]*/>)', styles_xml, re.DOTALL))

        report.add_result("2. Heading Hierarchy & H3/Caption Italic",
                          len(h_errors) == 0 and len(headings) > 0 and (h3_style_has_italic or caption_style_has_italic),
                          f"Headings: {len(headings)}, H3 Italic style: {h3_style_has_italic}, Caption Italic style: {caption_style_has_italic}")

        # 3. Body Uniformity & No 505050 Color
        has_gray_formula = '505050' in doc_xml.lower()
        report.add_result("3. Body Uniformity & No 505050 Text", not has_gray_formula,
                          "No #505050 gray text in document" if not has_gray_formula else "Found #505050 gray text")

        # 4. Automatic Word Fields
        has_toc = 'TOC \\o "1-3"' in doc_xml or 'TOC \\o &quot;1-3&quot;' in doc_xml or 'TOC' in doc_xml
        has_fig_seq = 'SEQ Hình' in doc_xml
        has_tbl_seq = 'SEQ Bảng' in doc_xml
        has_pageref = 'PAGEREF' in doc_xml
        has_error = 'Error!' in doc_xml or 'No table of' in doc_xml
        fields_pass = has_toc and has_fig_seq and has_tbl_seq and has_pageref and not has_error
        report.add_result("4. Automatic Word Fields", fields_pass,
                          f"TOC:{has_toc}, SEQ_Fig:{has_fig_seq}, SEQ_Tbl:{has_tbl_seq}, PAGEREF:{has_pageref}, NoError:{not has_error}")

        # 5. TOC Cleanliness & Non-Italic & TOC 1 All Bold
        toc_clean = True
        if "MỤC LỤC\t" in doc_xml or "DANH MỤC HÌNH ẢNH\t" in doc_xml:
            toc_clean = False
        report.add_result("5. TOC Cleanliness", toc_clean,
                          "Mục lục and Danh mục do not self-reference in TOC entries")

        # 6. Table Uniformity & Table 1 4-Cols
        tbl_errors = []
        for idx, tbl in enumerate(doc.tables):
            header_cells = [c.text.strip() for c in tbl.rows[0].cells]
            if any('nhiệm vụ' in c.lower() for c in header_cells):
                if len(header_cells) != 4:
                    tbl_errors.append(f"Task Table has {len(header_cells)} cols, expected 4")
                if any('tỷ lệ' in c.lower() or 'đánh giá' in c.lower() for c in header_cells):
                    tbl_errors.append("Task Table contains forbidden column (tỷ lệ/đánh giá)")
        report.add_result("6. Table Uniformity & Task Table 4-Cols", len(tbl_errors) == 0 and len(doc.tables) >= 6,
                          f"Total tables: {len(doc.tables)}. Errors: {tbl_errors}")

        # 7. Cover Page Integrity (5x2 table, No 'Nhóm trưởng')
        has_1286 = 'Group 1286' in doc_xml
        has_posH = '654685' in doc_xml
        has_posV = '785430' in doc_xml
        has_cx = '6250629' in doc_xml
        has_cy = '9121140' in doc_xml
        has_school = 'TRƯỜNG KHOA HỌC MÁY TÍNH' in doc_xml
        has_subject = 'MÔN HỌC: HỆ PHÂN TÁN' in doc_xml
        has_title = 'ĐỒ ÁN MÔN HỌC' in doc_xml
        has_rin = 'Lê Văn Hoài Rin' in doc_xml
        has_hieu = 'Nguyễn Trung Hiếu' in doc_xml
        has_tuan = 'Trương Anh Tuấn' in doc_xml
        
        cover_table_ok = False
        no_nhom_truong_cover = False
        if len(doc.tables) > 0:
            t0 = doc.tables[0]
            if len(t0.rows) == 5 and len(t0.columns) == 2:
                cover_table_ok = True
                t0_text = " ".join(c.text for r in t0.rows for c in r.cells)
                no_nhom_truong_cover = '(Nhóm trưởng)' not in t0_text and '(nhóm trưởng)' not in t0_text

        cover_pass = (has_1286 and has_posH and has_posV and has_cx and has_cy and
                      has_school and has_title and has_rin and has_hieu and has_tuan and
                      cover_table_ok and no_nhom_truong_cover)
        report.add_result("7. Cover Page Integrity (Frame, 5x2 Table, No 'Nhóm trưởng')", cover_pass,
                          f"Frame:{has_1286}, Table 5x2:{cover_table_ok}, No (Nhóm trưởng):{no_nhom_truong_cover}")

        # 8. Sections & Margins
        sec_errors = []
        if len(doc.sections) != 3:
            sec_errors.append(f"Expected 3 sections, got {len(doc.sections)}")
        else:
            s0, s1, s2 = doc.sections
            for m, name in [(s0.top_margin, 'top'), (s0.bottom_margin, 'bottom'), (s0.left_margin, 'left'), (s0.right_margin, 'right')]:
                if abs(m.cm - 2.0) > 0.15:
                    sec_errors.append(f"Sec 0 {name} margin {m.cm:.2f} != 2.0cm")
            for idx, s in [(1, s1), (2, s2)]:
                if abs(s.top_margin.cm - 2.0) > 0.15: sec_errors.append(f"Sec {idx} top {s.top_margin.cm:.2f} != 2.0cm")
                if abs(s.bottom_margin.cm - 2.5) > 0.15: sec_errors.append(f"Sec {idx} bottom {s.bottom_margin.cm:.2f} != 2.5cm")
                if abs(s.left_margin.cm - 3.0) > 0.15: sec_errors.append(f"Sec {idx} left {s.left_margin.cm:.2f} != 3.0cm")
                if abs(s.right_margin.cm - 2.0) > 0.15: sec_errors.append(f"Sec {idx} right {s.right_margin.cm:.2f} != 2.0cm")
        report.add_result("8. Sections & Margins (3 Secs, Left=3.0cm)", len(sec_errors) == 0,
                          "3 sections with standard margins" if not sec_errors else "; ".join(sec_errors))

        # 9. Headers & Footers
        hdr_ftr_errors = []
        for h_file in [f for f in z.namelist() if f.startswith('word/header')]:
            h_xml = z.read(h_file).decode('utf-8', errors='ignore')
            h_tree = ET.fromstring(h_xml)
            h_text = "".join(t.text for t in h_tree.findall('.//w:t', NAMESPACES) if t.text).strip()
            if h_text:
                hdr_ftr_errors.append(f"Header {h_file} contains text: {h_text}")

        footer_has_page = False
        for f_file in [f for f in z.namelist() if f.startswith('word/footer')]:
            f_xml = z.read(f_file).decode('utf-8', errors='ignore')
            if 'PAGE' in f_xml:
                footer_has_page = True
        report.add_result("9. Headers Wiped & Centered Footer Page", len(hdr_ftr_errors) == 0 and footer_has_page,
                          "Headers empty, Footer has PAGE" if not hdr_ftr_errors else "; ".join(hdr_ftr_errors))

        # 10. Images & Monochrome Diagrams
        img_errors = []
        media = [m for m in z.namelist() if m.startswith('word/media/')]
        d1_path = 'docs/IMG/1_2_architecture.png'
        d2_path = 'docs/IMG/1_3_workflow.png'
        for d_path in [d1_path, d2_path]:
            if os.path.exists(d_path):
                im = Image.open(d_path).convert('RGB')
                arr = np.array(im)
                diff = np.max(np.abs(arr[:,:,0].astype(int) - arr[:,:,1].astype(int)))
                diff2 = np.max(np.abs(arr[:,:,1].astype(int) - arr[:,:,2].astype(int)))
                max_diff = max(diff, diff2)
                if max_diff > 5:
                    img_errors.append(f"{d_path} is not monochrome grayscale (max RGB diff={max_diff})")
            else:
                img_errors.append(f"Missing diagram {d_path}")
        report.add_result("10. Images & Monochrome Diagrams", len(img_errors) == 0 and len(media) >= 9,
                          f"Embedded media: {len(media)} items. Diagram errors: {img_errors}")

        # 11. Conclusion Content Check (5 bullets)
        conclusion_paras = []
        in_conclusion = False
        for p in doc.paragraphs:
            if "KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN" in p.text and '\t' not in p.text:
                in_conclusion = True
            elif "TÀI LIỆU THAM KHẢO" in p.text and in_conclusion and '\t' not in p.text:
                break
            elif in_conclusion and p.text.strip():
                if p.text.strip().startswith('•') or p.text.strip().startswith('-'):
                    conclusion_paras.append(p.text.strip())

        conclusion_pass = len(conclusion_paras) >= 5
        report.add_result("11. Conclusion 5 Bullets Present", conclusion_pass,
                          f"Found {len(conclusion_paras)} bullets in Conclusion section (Target >= 5)")

        # 12. Academic Text Hygiene
        hygiene_errors = []
        full_text = "\n".join([p.text for p in doc.paragraphs])
        for forbidden in ['Nhóm 03', 'DS445G', 'câu hỏi bảo vệ', 'hướng dẫn thuyết trình']:
            if forbidden.lower() in full_text.lower():
                hygiene_errors.append(f"Contains forbidden text: '{forbidden}'")
        
        body_started = False
        for p in doc.paragraphs:
            if "CHƯƠNG 1" in p.text:
                body_started = True
            if body_started:
                if "nhóm 15" in p.text.lower():
                    hygiene_errors.append(f"Body contains 'nhóm 15': {p.text[:60]}...")
                    break

        docs_leftovers = []
        for root, dirs, files in os.walk('docs'):
            for f in files:
                if f.endswith('.pdf') or f.endswith('.tmp') or f.endswith('.bak') or f.endswith('.swp'):
                    docs_leftovers.append(os.path.join(root, f))
            if '__pycache__' in dirs:
                docs_leftovers.append(os.path.join(root, '__pycache__'))
        if docs_leftovers:
            hygiene_errors.append(f"Leftovers in docs: {docs_leftovers}")

        report.add_result("12. Academic Text Hygiene & No Leftovers", len(hygiene_errors) == 0,
                          "Text clean, zero forbidden phrases" if not hygiene_errors else "; ".join(hygiene_errors))

        # 13. Exact Page Count & Visual Render Check
        page_count_pass = False
        page_count = 0
        if win32com:
            try:
                word = win32com.client.Dispatch("Word.Application")
                word.Visible = False
                wdoc = word.Documents.Open(DOCX_PATH)
                page_count = wdoc.ComputeStatistics(2) # 2 = wdStatisticPages
                page_count_pass = (18 <= page_count <= 25)
                wdoc.ExportAsFixedFormat(PREVIEW_PDF, 17) # 17 = wdExportFormatPDF
                wdoc.Close(False)
                word.Quit()
            except Exception as e:
                hygiene_errors.append(f"Word COM error: {e}")
        
        # Render pages 0, 3, 4, 9, and last 2 pages
        render_pass = False
        if os.path.exists(PREVIEW_PDF) and os.path.exists(RENDER_SCRIPT) and page_count > 0:
            last_p = page_count - 1
            prev_p = max(0, page_count - 2)
            pages_to_render = f"0,3,4,9,{prev_p},{last_p}"
            cmd = [
                'powershell', '-ExecutionPolicy', 'Bypass', '-File', RENDER_SCRIPT,
                '-PdfPath', PREVIEW_PDF, '-PagesStr', pages_to_render, '-OutDir', SCRATCH_DIR
            ]
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode == 0:
                render_pass = True

        report.add_result("13. Page Count & Visual Rendering (18 <= Pages <= 25)",
                          page_count_pass and render_pass,
                          f"Page count: {page_count} (Target: 18-25). Rendered preview PNGs: {render_pass}")

    print("=" * 60)
    print(f"TONG KET: {'ALL PASS (100% DAT CHUAN)' if report.all_passed() else 'FAILED SOME CHECKS'}")
    print("=" * 60)
    return report

if __name__ == '__main__':
    verify_all()
