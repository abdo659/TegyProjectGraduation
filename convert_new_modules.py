"""
Converts new_modules.md → Chapter4_NewModules.docx
(Favourites 4.3.8 / My Tickets 4.3.9 / User Profile 4.3.10)

Does NOT touch the existing FULL docx.
Run with:  python3 convert_new_modules.py
"""

import re
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

MD_FILE  = "/home/mohamedkaram/Downloads/windows/bookly_app/event_app/new_modules.md"
OUT_FILE = "/home/mohamedkaram/Downloads/Chapter4_NewModules.docx"

doc = Document()

for section in doc.sections:
    section.top_margin    = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin   = Inches(1.25)
    section.right_margin  = Inches(1.25)

doc.styles['Normal'].font.name = 'Times New Roman'
doc.styles['Normal'].font.size = Pt(12)


def add_code_block(code_lines):
    for ln in code_lines:
        p = doc.add_paragraph(style='Normal')
        p.paragraph_format.space_after  = Pt(0)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.left_indent  = Inches(0.3)
        run = p.add_run(ln)
        run.font.name = 'Courier New'
        run.font.size = Pt(9)
        pPr = p._p.get_or_add_pPr()
        shd  = OxmlElement('w:shd')
        shd.set(qn('w:val'),   'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'),  'F2F2F2')
        pPr.append(shd)
    doc.add_paragraph()


def add_table_from_md(header_row, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(header_row))
    table.style = 'Table Grid'
    for i, h in enumerate(header_row):
        cell = table.rows[0].cells[i]
        cell.text = h.strip()
        for run in cell.paragraphs[0].runs:
            run.bold = True
            run.font.size = Pt(10)
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = val.strip().strip('`')
            for run in cell.paragraphs[0].runs:
                run.font.size = Pt(10)
    doc.add_paragraph()


def add_screenshot_placeholder(label):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f"[ INSERT SCREENSHOT: {label} ]")
    run.bold = True
    run.font.color.rgb = RGBColor(0x80, 0x80, 0x80)
    run.font.size = Pt(11)


def add_inline_para(text, list_style=None):
    p = doc.add_paragraph(style=list_style or 'Normal')
    p.paragraph_format.space_after = Pt(6)
    for part in re.split(r'(\*\*.*?\*\*|`[^`]+`)', text):
        if part.startswith('**') and part.endswith('**'):
            run = p.add_run(part[2:-2]); run.bold = True
        elif part.startswith('`') and part.endswith('`'):
            run = p.add_run(part[1:-1])
            run.font.name = 'Courier New'; run.font.size = Pt(10)
        else:
            run = p.add_run(part)
        run.font.name = 'Times New Roman'
        run.font.size  = Pt(12)
    return p


# ── Parse ─────────────────────────────────────────────────────────────────────
with open(MD_FILE, 'r', encoding='utf-8') as f:
    lines = f.readlines()

i = 0
while i < len(lines):
    line = lines[i].rstrip('\n')

    if line.strip() == '':
        i += 1; continue

    if line.strip() in ('---', '***', '___'):
        i += 1; continue

    # Headings
    if line.startswith('# '):
        doc.add_heading(line[2:].strip(), level=1); i += 1; continue
    if line.startswith('## '):
        doc.add_heading(line[3:].strip(), level=2); i += 1; continue
    if line.startswith('### '):
        doc.add_heading(line[4:].strip(), level=3); i += 1; continue
    if line.startswith('#### '):
        doc.add_heading(line[5:].strip(), level=4); i += 1; continue

    # Fenced code block
    if line.strip().startswith('```'):
        code_lines = []
        i += 1
        while i < len(lines) and not lines[i].strip().startswith('```'):
            code_lines.append(lines[i].rstrip('\n')); i += 1
        i += 1
        add_code_block(code_lines); continue

    # Markdown table
    if line.strip().startswith('|'):
        tbl = []
        while i < len(lines) and lines[i].strip().startswith('|'):
            tbl.append(lines[i].rstrip('\n')); i += 1
        if len(tbl) >= 2:
            hdr   = [c for c in tbl[0].split('|') if c.strip() not in ('', '---', ':---:', '---:')]
            drows = []
            for tl in tbl[2:]:
                cells = [c for c in tl.split('|') if c != '']
                if cells: drows.append(cells)
            add_table_from_md(hdr, drows)
        continue

    # Screenshot placeholder
    if line.strip().startswith('**[INSERT SCREENSHOT'):
        inner = re.search(r'\[INSERT SCREENSHOT[^\]]*\]', line)
        label = inner.group(0).replace('[INSERT SCREENSHOT — ', '').rstrip(']') if inner else 'Screenshot'
        add_screenshot_placeholder(label)
        i += 1; continue

    # Figure caption
    if line.strip().startswith('**Figure') and line.strip().endswith('**'):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(line.strip().strip('*'))
        run.bold = True; run.italic = True; run.font.size = Pt(11)
        i += 1; continue

    # Bullet list
    if re.match(r'^\s*[-*] ', line):
        add_inline_para(re.sub(r'^\s*[-*] ', '', line), 'List Bullet')
        i += 1; continue

    # Numbered list
    if re.match(r'^\d+\. ', line):
        add_inline_para(re.sub(r'^\d+\. ', '', line), 'List Number')
        i += 1; continue

    # Blockquote
    if line.strip().startswith('>'):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.4)
        run = p.add_run(re.sub(r'^>\s?', '', line.strip()).strip('*').strip())
        run.italic = True; run.font.size = Pt(11)
        i += 1; continue

    # Normal paragraph
    add_inline_para(line.strip())
    i += 1

doc.save(OUT_FILE)
print(f"✅ Saved: {OUT_FILE}")
