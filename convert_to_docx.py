"""
Converts chapter4_FINAL.md → Chapter4_Mobile_Application.docx
Run with:  python3 convert_to_docx.py
"""

import re
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

MD_FILE = "/home/mohamedkaram/.gemini/antigravity/brain/49830e29-d662-4627-a06a-7f73549560e3/artifacts/chapter4_FINAL.md"
OUT_FILE = "/home/mohamedkaram/Downloads/Chapter4_Mobile_Application.docx"

doc = Document()

# ── Page margins ──────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin   = Inches(1.25)
    section.right_margin  = Inches(1.25)

# ── Default body style ────────────────────────────────────────────────────────
style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(12)

def set_heading(para, level):
    sizes   = {1: 18, 2: 16, 3: 14, 4: 13}
    para.style = doc.styles[f'Heading {level}']
    for run in para.runs:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(sizes.get(level, 12))
        run.font.bold = True

def add_paragraph(text, bold=False, italic=False, style_name='Normal'):
    p = doc.add_paragraph(style=style_name)
    p.paragraph_format.space_after = Pt(6)
    # Handle inline **bold** and `code` formatting
    parts = re.split(r'(\*\*.*?\*\*|`[^`]+`)', text)
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            run = p.add_run(part[2:-2])
            run.bold = True
        elif part.startswith('`') and part.endswith('`'):
            run = p.add_run(part[1:-1])
            run.font.name = 'Courier New'
            run.font.size = Pt(10)
        else:
            run = p.add_run(part)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        if bold:
            run.bold = True
        if italic:
            run.italic = True
    return p

def add_code_block(lines):
    """Add a shaded code/mermaid block."""
    for line in lines:
        p = doc.add_paragraph(style='Normal')
        p.paragraph_format.space_after  = Pt(0)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.left_indent  = Inches(0.3)
        run = p.add_run(line)
        run.font.name = 'Courier New'
        run.font.size = Pt(9)
        # Light grey background on the paragraph
        pPr = p._p.get_or_add_pPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'),   'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'),  'F2F2F2')
        pPr.append(shd)
    doc.add_paragraph()  # spacer

def add_table_from_md(header_row, rows):
    col_count = len(header_row)
    table = doc.add_table(rows=1 + len(rows), cols=col_count)
    table.style = 'Table Grid'
    # Header
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(header_row):
        hdr_cells[i].text = h.strip()
        for run in hdr_cells[i].paragraphs[0].runs:
            run.bold = True
            run.font.size = Pt(10)
    # Data rows
    for r_idx, row in enumerate(rows):
        row_cells = table.rows[r_idx + 1].cells
        for c_idx, cell in enumerate(row):
            row_cells[c_idx].text = cell.strip().strip('`')
            for run in row_cells[c_idx].paragraphs[0].runs:
                run.font.size = Pt(10)
    doc.add_paragraph()  # spacer after table

def add_screenshot_placeholder(caption_text):
    """Add a visible placeholder box for app screenshots."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f"[ {caption_text} ]")
    run.bold = True
    run.font.color.rgb = RGBColor(0x80, 0x80, 0x80)
    run.font.size = Pt(11)

# ── Parse and convert ─────────────────────────────────────────────────────────
with open(MD_FILE, 'r', encoding='utf-8') as f:
    lines = f.readlines()

i = 0
while i < len(lines):
    line = lines[i].rstrip('\n')

    # Skip blank lines between blocks
    if line.strip() == '':
        i += 1
        continue

    # Horizontal rule
    if line.strip() in ('---', '***', '___'):
        doc.add_paragraph('─' * 60)
        i += 1
        continue

    # Headings
    if line.startswith('# '):
        p = doc.add_heading(line[2:].strip(), level=1)
        i += 1
        continue
    if line.startswith('## '):
        p = doc.add_heading(line[3:].strip(), level=2)
        i += 1
        continue
    if line.startswith('### '):
        p = doc.add_heading(line[4:].strip(), level=3)
        i += 1
        continue
    if line.startswith('#### '):
        p = doc.add_heading(line[5:].strip(), level=4)
        i += 1
        continue

    # Fenced code block (``` ... ```)
    if line.strip().startswith('```'):
        code_lines = []
        i += 1
        while i < len(lines) and not lines[i].strip().startswith('```'):
            code_lines.append(lines[i].rstrip('\n'))
            i += 1
        i += 1  # skip closing ```
        add_code_block(code_lines)
        continue

    # Markdown table (| col | col |)
    if line.strip().startswith('|'):
        table_lines = []
        while i < len(lines) and lines[i].strip().startswith('|'):
            table_lines.append(lines[i].rstrip('\n'))
            i += 1
        if len(table_lines) >= 2:
            header_row = [c for c in table_lines[0].split('|') if c.strip() not in ('', '---', ':---:', '---:')]
            data_rows  = []
            for tl in table_lines[2:]:  # skip separator row
                cells = [c for c in tl.split('|') if c != '']
                if cells:
                    data_rows.append(cells)
            add_table_from_md(header_row, data_rows)
        continue

    # Screenshot placeholder
    if line.strip().startswith('**[INSERT SCREENSHOT'):
        caption = re.sub(r'\*\*\[INSERT SCREENSHOT[^]]*\]\*\*', '', line).strip()
        inner   = re.search(r'\[INSERT SCREENSHOT[^\]]*\]', line)
        label   = inner.group(0).replace('[INSERT SCREENSHOT — ', '').rstrip(']') if inner else 'Screenshot'
        add_screenshot_placeholder(f"INSERT SCREENSHOT: {label}")
        i += 1
        continue

    # Bold caption line (Figure X.Y captions)
    if line.strip().startswith('**Figure') and line.strip().endswith('**'):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(line.strip().strip('*'))
        run.bold = True
        run.italic = True
        run.font.size = Pt(11)
        i += 1
        continue

    # Bullet list item
    if re.match(r'^\s*[-*] ', line):
        text = re.sub(r'^\s*[-*] ', '', line)
        p = doc.add_paragraph(style='List Bullet')
        # inline formatting
        parts = re.split(r'(\*\*.*?\*\*|`[^`]+`)', text)
        for part in parts:
            if part.startswith('**') and part.endswith('**'):
                run = p.add_run(part[2:-2]); run.bold = True
            elif part.startswith('`') and part.endswith('`'):
                run = p.add_run(part[1:-1]); run.font.name = 'Courier New'; run.font.size = Pt(10)
            else:
                run = p.add_run(part)
        i += 1
        continue

    # Numbered list item
    if re.match(r'^\d+\. ', line):
        text = re.sub(r'^\d+\. ', '', line)
        p = doc.add_paragraph(style='List Number')
        parts = re.split(r'(\*\*.*?\*\*|`[^`]+`)', text)
        for part in parts:
            if part.startswith('**') and part.endswith('**'):
                run = p.add_run(part[2:-2]); run.bold = True
            elif part.startswith('`') and part.endswith('`'):
                run = p.add_run(part[1:-1]); run.font.name = 'Courier New'; run.font.size = Pt(10)
            else:
                run = p.add_run(part)
        i += 1
        continue

    # Blockquote (> ...)
    if line.strip().startswith('>'):
        text = re.sub(r'^>\s?', '', line.strip())
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.4)
        run = p.add_run(text.strip('*').strip())
        run.italic = True
        run.font.size = Pt(11)
        i += 1
        continue

    # Normal paragraph
    add_paragraph(line.strip())
    i += 1

doc.save(OUT_FILE)
print(f"✅ Saved: {OUT_FILE}")
