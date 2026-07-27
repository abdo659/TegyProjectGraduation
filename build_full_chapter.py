"""
Merges chapter4_FINAL.md + chapter4_additional_sections.md
into the correct section order, then converts to a single
clean Chapter4_Mobile_Application.docx

Insertion logic:
  • 4.2.4 & 4.2.5  → inserted before "## 4.3 Core Modules"
  • 4.5, 4.6, 4.7  → appended after 4.4 (end of FINAL file)

Run with:  python3 build_full_chapter.py
"""

import re
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FINAL_MD  = "/home/mohamedkaram/.gemini/antigravity/brain/49830e29-d662-4627-a06a-7f73549560e3/artifacts/chapter4_FINAL.md"
EXTRA_MD  = "/home/mohamedkaram/.gemini/antigravity/brain/49830e29-d662-4627-a06a-7f73549560e3/artifacts/chapter4_additional_sections.md"
OUT_FILE  = "/home/mohamedkaram/Downloads/Chapter4_Mobile_Application_FULL.docx"

# ── Step 1: Build merged line list ────────────────────────────────────────────

with open(FINAL_MD, 'r', encoding='utf-8') as f:
    final_lines = f.readlines()

with open(EXTRA_MD, 'r', encoding='utf-8') as f:
    extra_lines = f.readlines()

# Split extra content into three parts:
#   part_A = sections 4.2.4 and 4.2.5   (up to "## 4.5")
#   part_B = sections 4.5, 4.6, 4.7     (from "## 4.5" onwards)

part_A, part_B = [], []
in_B = False
for line in extra_lines:
    # Skip the file-header comment block (lines before first real ##)
    if line.strip().startswith('#') and '─' in line:
        continue
    if line.strip().startswith('# ADDITIONAL') or line.strip().startswith('# ─') or line.strip().startswith('# •') or line.strip().startswith('# Insert') or line.strip().startswith('# ──'):
        continue
    if re.match(r'^## 4\.5', line):
        in_B = True
    if in_B:
        part_B.append(line)
    else:
        part_A.append(line)

# Find insertion point in final_lines: just before "## 4.3 Core Modules"
insert_idx = None
for idx, line in enumerate(final_lines):
    if re.match(r'^## 4\.3 Core Modules', line):
        insert_idx = idx
        break

if insert_idx is None:
    raise RuntimeError("Could not find '## 4.3 Core Modules' in the FINAL file.")

# Build merged list
merged_lines = (
    final_lines[:insert_idx]          # 4.1 + 4.2 (4.2.1–4.2.3)
    + ['\n']
    + part_A                           # 4.2.4 + 4.2.5
    + ['\n']
    + final_lines[insert_idx:]         # 4.3 → 4.4 (rest of FINAL)
    + ['\n']
    + part_B                           # 4.5 + 4.6 + 4.7
)

# ── Step 2: Convert merged lines → .docx ─────────────────────────────────────

doc = Document()

for section in doc.sections:
    section.top_margin    = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin   = Inches(1.25)
    section.right_margin  = Inches(1.25)

style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(12)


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


def add_inline_para(text, list_style=None):
    style_name = list_style if list_style else 'Normal'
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


# ── Parser ────────────────────────────────────────────────────────────────────
i = 0
while i < len(merged_lines):
    line = merged_lines[i].rstrip('\n')

    if line.strip() == '':
        i += 1
        continue

    # Skip comment-only lines from the extra file header
    if re.match(r'^# [─•]', line) or 'ADDITIONAL SECTIONS' in line or 'Insert these' in line or 'goes at' in line:
        i += 1
        continue

    # Horizontal rule
    if line.strip() in ('---', '***', '___'):
        i += 1
        continue

    # Headings
    if line.startswith('# '):
        doc.add_heading(line[2:].strip(), level=1)
        i += 1; continue
    if line.startswith('## '):
        doc.add_heading(line[3:].strip(), level=2)
        i += 1; continue
    if line.startswith('### '):
        doc.add_heading(line[4:].strip(), level=3)
        i += 1; continue
    if line.startswith('#### '):
        doc.add_heading(line[5:].strip(), level=4)
        i += 1; continue

    # Fenced code block
    if line.strip().startswith('```'):
        code_lines = []
        i += 1
        while i < len(merged_lines) and not merged_lines[i].strip().startswith('```'):
            code_lines.append(merged_lines[i].rstrip('\n'))
            i += 1
        i += 1
        add_code_block(code_lines)
        continue

    # Markdown table
    if line.strip().startswith('|'):
        table_lines = []
        while i < len(merged_lines) and merged_lines[i].strip().startswith('|'):
            table_lines.append(merged_lines[i].rstrip('\n'))
            i += 1
        if len(table_lines) >= 2:
            header_row = [c for c in table_lines[0].split('|') if c.strip() not in ('', '---', ':---:', '---:')]
            data_rows  = []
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
        i += 1; continue

    # Figure caption
    if line.strip().startswith('**Figure') and line.strip().endswith('**'):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(line.strip().strip('*'))
        run.bold = True
        run.italic = True
        run.font.size = Pt(11)
        i += 1; continue

    # Bullet list
    if re.match(r'^\s*[-*] ', line):
        text = re.sub(r'^\s*[-*] ', '', line)
        add_inline_para(text, list_style='List Bullet')
        i += 1; continue

    # Numbered list
    if re.match(r'^\d+\. ', line):
        text = re.sub(r'^\d+\. ', '', line)
        add_inline_para(text, list_style='List Number')
        i += 1; continue

    # Blockquote
    if line.strip().startswith('>'):
        text = re.sub(r'^>\s?', '', line.strip()).strip('*').strip()
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.4)
        run = p.add_run(text)
        run.italic = True
        run.font.size = Pt(11)
        i += 1; continue

    # Normal paragraph
    add_inline_para(line.strip())
    i += 1

# ── Save ──────────────────────────────────────────────────────────────────────
doc.save(OUT_FILE)
print(f"✅ Full chapter saved: {OUT_FILE}")
