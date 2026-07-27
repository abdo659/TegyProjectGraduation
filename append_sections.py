"""
Appends the additional sections (4.2.4, 4.2.5, 4.5, 4.6, 4.7)
from chapter4_additional_sections.md into the existing
Chapter4_Mobile_Application.docx

Run with:  python3 append_sections.py
"""

import re
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

MD_FILE  = "/home/mohamedkaram/.gemini/antigravity/brain/49830e29-d662-4627-a06a-7f73549560e3/artifacts/chapter4_additional_sections.md"
OUT_FILE = "/home/mohamedkaram/Downloads/Chapter4_Mobile_Application.docx"

# ── Open the existing document ────────────────────────────────────────────────
doc = Document(OUT_FILE)

# ── Helpers (same as the original script) ─────────────────────────────────────

def add_code_block(lines):
    for line in lines:
        p = doc.add_paragraph(style='Normal')
        p.paragraph_format.space_after  = Pt(0)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.left_indent  = Inches(0.3)
        run = p.add_run(line)
        run.font.name = 'Courier New'
        run.font.size = Pt(9)
        pPr = p._p.get_or_add_pPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'),   'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'),  'F2F2F2')
        pPr.append(shd)
    doc.add_paragraph()


def add_table_from_md(header_row, rows):
    col_count = len(header_row)
    table = doc.add_table(rows=1 + len(rows), cols=col_count)
    table.style = 'Table Grid'
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(header_row):
        hdr_cells[i].text = h.strip()
        for run in hdr_cells[i].paragraphs[0].runs:
            run.bold = True
            run.font.size = Pt(10)
    for r_idx, row in enumerate(rows):
        row_cells = table.rows[r_idx + 1].cells
        for c_idx, cell in enumerate(row):
            row_cells[c_idx].text = cell.strip().strip('`')
            for run in row_cells[c_idx].paragraphs[0].runs:
                run.font.size = Pt(10)
    doc.add_paragraph()


def add_screenshot_placeholder(label):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(f"[ INSERT SCREENSHOT: {label} ]")
    run.bold = True
    run.font.color.rgb = RGBColor(0x80, 0x80, 0x80)
    run.font.size = Pt(11)


def add_inline_paragraph(text, style_name='Normal'):
    p = doc.add_paragraph(style=style_name)
    p.paragraph_format.space_after = Pt(6)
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
    return p


# ── Page break before new content ─────────────────────────────────────────────
doc.add_page_break()

# ── Parse and append ──────────────────────────────────────────────────────────
with open(MD_FILE, 'r', encoding='utf-8') as f:
    lines = f.readlines()

i = 0
while i < len(lines):
    line = lines[i].rstrip('\n')

    # Skip blank lines
    if line.strip() == '':
        i += 1
        continue

    # Skip comment/instruction lines (lines starting with #── or ---)
    if line.strip().startswith('#') and ('─' in line or 'Insert' in line or 'ADDITIONAL' in line or 'goes' in line or 'position' in line):
        i += 1
        continue

    # Horizontal rule
    if line.strip() in ('---', '***', '___'):
        i += 1
        continue

    # Headings
    if line.startswith('# '):
        doc.add_heading(line[2:].strip(), level=1)
        i += 1
        continue
    if line.startswith('## '):
        doc.add_heading(line[3:].strip(), level=2)
        i += 1
        continue
    if line.startswith('### '):
        doc.add_heading(line[4:].strip(), level=3)
        i += 1
        continue
    if line.startswith('#### '):
        doc.add_heading(line[5:].strip(), level=4)
        i += 1
        continue

    # Fenced code block
    if line.strip().startswith('```'):
        code_lines = []
        i += 1
        while i < len(lines) and not lines[i].strip().startswith('```'):
            code_lines.append(lines[i].rstrip('\n'))
            i += 1
        i += 1
        add_code_block(code_lines)
        continue

    # Markdown table
    if line.strip().startswith('|'):
        table_lines = []
        while i < len(lines) and lines[i].strip().startswith('|'):
            table_lines.append(lines[i].rstrip('\n'))
            i += 1
        if len(table_lines) >= 2:
            header_row = [c for c in table_lines[0].split('|') if c.strip() not in ('', '---', ':---:', '---:')]
            data_rows = []
            for tl in table_lines[2:]:
                cells = [c for c in tl.split('|') if c != '']
                if cells:
                    data_rows.append(cells)
            add_table_from_md(header_row, data_rows)
        continue

    # Screenshot placeholder
    if line.strip().startswith('**[INSERT SCREENSHOT'):
        inner = re.search(r'\[INSERT SCREENSHOT[^\]]*\]', line)
        label = inner.group(0).replace('[INSERT SCREENSHOT — ', '').rstrip(']') if inner else 'Screenshot'
        add_screenshot_placeholder(label)
        i += 1
        continue

    # Figure caption (bold centered)
    if line.strip().startswith('**Figure') and line.strip().endswith('**'):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(line.strip().strip('*'))
        run.bold = True
        run.italic = True
        run.font.size = Pt(11)
        i += 1
        continue

    # Bullet list
    if re.match(r'^\s*[-*] ', line):
        text = re.sub(r'^\s*[-*] ', '', line)
        p = doc.add_paragraph(style='List Bullet')
        parts = re.split(r'(\*\*.*?\*\*|`[^`]+`)', text)
        for part in parts:
            if part.startswith('**') and part.endswith('**'):
                run = p.add_run(part[2:-2]); run.bold = True
            elif part.startswith('`') and part.endswith('`'):
                run = p.add_run(part[1:-1]); run.font.name = 'Courier New'; run.font.size = Pt(10)
            else:
                run = p.add_run(part)
            run.font.name = 'Times New Roman'
        i += 1
        continue

    # Numbered list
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
            run.font.name = 'Times New Roman'
        i += 1
        continue

    # Blockquote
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
    add_inline_paragraph(line.strip())
    i += 1

# ── Save ──────────────────────────────────────────────────────────────────────
doc.save(OUT_FILE)
print(f"✅ Appended and saved: {OUT_FILE}")
