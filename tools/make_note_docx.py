#!/usr/bin/env python3
"""Génère downloads/Livrable4_Note_de_decision_PayMaroc_G5.docx (1 page A4) à partir de la note rendue."""
import json, sys, os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

src = sys.argv[1] if len(sys.argv) > 1 else '/tmp/note_build'
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'downloads/Livrable4_Note_de_decision_PayMaroc_G5.docx')
blocks = json.load(open(f'{src}/blocks.json', encoding='utf-8'))
GREEN = RGBColor(0x1F, 0x6B, 0x45)
d = Document(); sec = d.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.left_margin = sec.right_margin = Cm(1.8); sec.top_margin = Cm(1.5); sec.bottom_margin = Cm(1.4)
st = d.styles['Normal']; st.font.name = 'Times New Roman'; st.font.size = Pt(9.5)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
st.paragraph_format.line_spacing = 1.08; st.paragraph_format.space_after = Pt(3)
SZ = 10.5; TS = 9.5

def add_runs(par, runs, size=SZ):
    for r in runs:
        if r['t'] == '\n': par.add_run().add_break(); continue
        x = par.add_run(r['t']); x.bold = r.get('b') or None; x.italic = r.get('i') or None; x.font.size = Pt(size)
def shade(cell, col):
    pr = cell._tc.get_or_add_tcPr(); s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), col); pr.append(s)
def border_bottom(par):
    pPr = par._p.get_or_add_pPr(); b = OxmlElement('w:pBdr'); e = OxmlElement('w:bottom')
    for k, v in (('val', 'single'), ('sz', '12'), ('space', '1'), ('color', '1F6B45')): e.set(qn('w:' + k), v)
    b.append(e); pPr.append(b)
txt = lambda runs: ''.join(r['t'] for r in runs)

for b in blocks:
    k = b['k']
    if k == 'header':
        has_logo = b.get('logo') and os.path.exists(f'{src}/note-logo.png')
        t = d.add_table(rows=1, cols=3 if has_logo else 2); t.autofit = False
        widths = (Cm(1.8), Cm(6.7), Cm(8.9)) if has_logo else (Cm(8), Cm(9.4))
        for i, w in enumerate(widths): t.columns[i].width = w
        for c, w in zip(t.rows[0].cells, widths): c.width = w; c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        cells = t.rows[0].cells
        if has_logo: cells[0].paragraphs[0].add_run().add_picture(f'{src}/note-logo.png', height=Cm(0.95))
        p = cells[1 if has_logo else 0].paragraphs[0]
        r = p.add_run(b['l']); r.bold = True; r.font.size = Pt(13); r.font.color.rgb = GREEN
        p2 = cells[-1].paragraphs[0]; p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT; r2 = p2.add_run(b['r']); r2.font.size = Pt(9)
        sp = d.add_paragraph(); sp.paragraph_format.space_after = Pt(2); border_bottom(sp); sp.paragraph_format.line_spacing = 0.3
    elif k == 'h2':
        p = d.add_paragraph(); p.paragraph_format.space_before = Pt(5); p.paragraph_format.space_after = Pt(2); p.paragraph_format.keep_with_next = True
        r = p.add_run(b['t']); r.bold = True; r.font.size = Pt(11); r.font.color.rgb = GREEN
    elif k == 'p':
        p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        add_runs(p, b['r'], 8.5 if b.get('small') else SZ)
    elif k == 'table':
        head = b['head']; n = len(b['rows'][0]); t = d.add_table(rows=1 if head else 0, cols=n); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
        if head:
            for i, h in enumerate(head):
                c = t.rows[0].cells[i]; shade(c, '1F6B45'); c.paragraphs[0].paragraph_format.space_after = Pt(0)
                x = c.paragraphs[0].add_run(h); x.bold = True; x.font.size = Pt(TS); x.font.color.rgb = RGBColor(255, 255, 255)
        for row in b['rows']:
            cells = t.add_row().cells
            for i, runs in enumerate(row):
                par = cells[i].paragraphs[0]; par.paragraph_format.space_after = Pt(0); par.paragraph_format.line_spacing = 1.0
                add_runs(par, runs, TS)
        tot = 17.4
        if not head: ws = [3.2, tot - 3.2]
        else:
            wts = []
            for i in range(n):
                lens = [len(txt(r[i])) for r in b['rows']] + [len(head[i])]
                words = [len(w) for r in b['rows'] for w in txt(r[i]).split()] + [len(w) for w in head[i].split()]
                wts.append((max(lens) * 0.5 + sum(lens) / len(lens) * 0.5, min(max(words), 16) * 0.19 + 0.5))
            mins = [m for _, m in wts]; extra = max(tot - sum(mins), 0); sw = sum(w for w, _ in wts)
            ws = [m + extra * w / sw for w, m in wts]
        t.autofit = False
        for i, col in enumerate(t.columns): col.width = Cm(ws[i])
        for row in t.rows:
            for i, c in enumerate(row.cells): c.width = Cm(ws[i])
        sp = d.add_paragraph(); sp.paragraph_format.space_after = Pt(0); sp.paragraph_format.line_spacing = 0.4
os.makedirs(os.path.dirname(out), exist_ok=True); d.save(out); print('OK', out)
