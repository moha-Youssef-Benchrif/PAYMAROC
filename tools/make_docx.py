#!/usr/bin/env python3
"""Génère downloads/Livrable1_Rapport_PayMaroc_G5.docx à partir du rapport rendu (blocs + figures extraits par export_docx.js)."""
import json, sys, os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

src = sys.argv[1] if len(sys.argv) > 1 else '/tmp/docx_build'
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'downloads/Livrable1_Rapport_PayMaroc_G5.docx')
blocks = json.load(open(f'{src}/blocks.json', encoding='utf-8'))
GREEN = RGBColor(0x1F, 0x6B, 0x45)
d = Document()
sec = d.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.left_margin = sec.right_margin = Cm(1.9); sec.top_margin = sec.bottom_margin = Cm(2)
st = d.styles['Normal']; st.font.name = 'Times New Roman'; st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
st.paragraph_format.line_spacing = 1.15; st.paragraph_format.space_after = Pt(3)
for name, size, before in (('Heading 1', 17, 14), ('Heading 2', 13, 10), ('Heading 3', 11, 8)):
    h = d.styles[name]; h.font.name = 'Times New Roman'; h.font.size = Pt(size); h.font.bold = True
    h.font.color.rgb = GREEN if name == 'Heading 1' else RGBColor(0x17, 0x23, 0x1D)
    h.element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman'); h.element.rPr.rFonts.set(qn('w:ascii'), 'Times New Roman'); h.element.rPr.rFonts.set(qn('w:hAnsi'), 'Times New Roman')
    h.paragraph_format.space_before = Pt(before); h.paragraph_format.space_after = Pt(4); h.paragraph_format.keep_with_next = True

def add_runs(par, runs, size=None, color=None):
    for r in runs:
        if r['t'] == '\n': par.add_run().add_break(); continue
        run = par.add_run(r['t']); run.bold = r.get('b') or None; run.italic = r.get('i') or None
        if size: run.font.size = Pt(size)
        if color: run.font.color.rgb = color

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), hexcol); tcPr.append(s)

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr(); e = OxmlElement('w:tblHeader'); e.set(qn('w:val'), 'true'); trPr.append(e)
def no_split(row):
    trPr = row._tr.get_or_add_trPr(); e = OxmlElement('w:cantSplit'); e.set(qn('w:val'), 'true'); trPr.append(e)

def caption(text, kind):
    p = d.add_paragraph(); r = p.add_run(text); r.bold = True; r.font.size = Pt(9.5); p.paragraph_format.space_after = Pt(2)
    if kind == 'table': p.paragraph_format.keep_with_next = True
    return p
def source(text):
    p = d.add_paragraph(); r = p.add_run(text); r.italic = True; r.font.size = Pt(8.5); r.font.color.rgb = RGBColor(0x44, 0x44, 0x44); p.paragraph_format.space_after = Pt(8)

# pied de page : numéro de page
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
def fld(par, instr):
    for t, txt in (('begin', None), (None, instr), ('end', None)):
        r = par.add_run(); r.font.size = Pt(9)
        if t: e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), t); r._r.append(e)
        else: e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt; r._r.append(e)
r = fp.add_run('PayMaroc — Maîtrise des risques · Groupe G5 · EMSI Tanger — page '); r.font.size = Pt(9); fld(fp, 'PAGE')

# --- en-tête avec logo (docx_header_logo) : absent de la page de garde, qui a déjà son grand logo ---
from docx.enum.text import WD_TAB_ALIGNMENT
sec.different_first_page_header_footer = True
ffp = sec.first_page_footer.paragraphs[0]; ffp.alignment = WD_ALIGN_PARAGRAPH.CENTER
rr = ffp.add_run('PayMaroc — Maîtrise des risques · Groupe G5 · EMSI Tanger — page '); rr.font.size = Pt(9); fld(ffp, 'PAGE')
hp = sec.header.paragraphs[0]; hp.paragraph_format.tab_stops.add_tab_stop(Cm(17.2), WD_TAB_ALIGNMENT.RIGHT); hp.paragraph_format.space_after = Pt(6)
_mk = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets/logo-192.png')
if os.path.exists(_mk): hp.add_run().add_picture(_mk, height=Cm(0.7))
r1 = hp.add_run('  PayMaroc'); r1.bold = True; r1.font.size = Pt(10.5); r1.font.color.rgb = GREEN
r2 = hp.add_run('\tMaîtrise des risques d\'une fintech en phase de croissance · Groupe G5'); r2.font.size = Pt(8.5); r2.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
_pPr = hp._p.get_or_add_pPr(); _b = OxmlElement('w:pBdr'); _e = OxmlElement('w:bottom')
for _k, _v in (('val', 'single'), ('sz', '6'), ('space', '4'), ('color', '1F6B45')): _e.set(qn('w:' + _k), _v)
_b.append(_e); _pPr.append(_b)

first_h1 = True
for b in blocks:
    k = b['k']
    if k == 'cover':
        L = b['lines']
        if b.get('logo') and os.path.exists(f'{src}/cover-logo.png'):
            d.add_paragraph().paragraph_format.space_after = Pt(30)
            lp = d.add_paragraph(); lp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            lp.add_run().add_picture(f'{src}/cover-logo.png', width=Cm(6.2)); lp.paragraph_format.space_after = Pt(30)
        else:
            d.add_paragraph().paragraph_format.space_after = Pt(90)
        def cp(t, size, bold=False, color=None, after=8):
            p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = p.add_run(t); r.font.size = Pt(size); r.bold = bold
            if color: r.font.color.rgb = color
            p.paragraph_format.space_after = Pt(after)
        cp(L[0], 11, True, GREEN, 28); cp(L[1], 11, False, None, 40); cp(L[2], 24, True, GREEN, 14); cp(L[3], 15, False, None, 30)
        cp(L[4], 11, False, None, 14)
        for l in L[5:7]: cp(l, 12, True, None, 2)
        cp('', 11, after=26)
        for l in L[7:9]: cp(l, 11, after=2)
        cp('', 11, after=40)
        for l in L[9:]: cp(l, 9.5, color=RGBColor(0x55, 0x55, 0x55))
    elif k == 'h1':
        if b['pb'] or first_h1: d.add_page_break() if not first_h1 or True else None
        first_h1 = False
        d.add_heading(b['t'], 1)
    elif k == 'h2': d.add_heading(b['t'], 2)
    elif k == 'h3': d.add_heading(b['t'], 3)
    elif k == 'p':
        p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY; add_runs(p, b['r'])
    elif k == 'ul':
        for it in b['items']:
            p = d.add_paragraph(style='List Bullet'); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY; p.paragraph_format.space_after = Pt(2); add_runs(p, it)
    elif k == 'ref':
        for it in b['items']:
            p = d.add_paragraph(); p.paragraph_format.left_indent = Cm(1); p.paragraph_format.first_line_indent = Cm(-1); add_runs(p, it)
    elif k == 'table':
        caption(b['cap'], 'table')
        n = len(b['head']); t = d.add_table(rows=1, cols=n); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for i, h in enumerate(b['head']):
            c = t.rows[0].cells[i]; shade(c, '1F6B45'); c.paragraphs[0].paragraph_format.space_after = Pt(0)
            rr = c.paragraphs[0].add_run(h); rr.bold = True; rr.font.size = Pt(8.5); rr.font.color.rgb = RGBColor(255, 255, 255)
        repeat_header(t.rows[0])
        for row in b['rows']:
            cells = t.add_row().cells; no_split(t.rows[-1])
            for i, runs in enumerate(row):
                par = cells[i].paragraphs[0]; par.paragraph_format.space_after = Pt(0); par.paragraph_format.line_spacing = 1.0
                add_runs(par, runs, size=8.5)
        # largeurs de colonnes proportionnelles au contenu
        txt = lambda runs: ''.join(r['t'] for r in runs)
        wts = []
        for i in range(n):
            lens = [max((len(x) for x in txt(row[i]).split('\n')), default=0) for row in b['rows']] + [len(b['head'][i])]
            avg = sum(lens) / len(lens); mx = max(lens)
            words = [len(w) for row in b['rows'] for w in txt(row[i]).split()] + [len(w) for w in b['head'][i].split()]
            longest = min(max(words, default=3), 14)
            wts.append(max(longest + 2, min(0.5 * avg + 0.5 * min(mx, 70), 55)))
        total_cm = 17.2
        mins = []
        for i in range(n):
            words = [len(w) for row in b['rows'] for w in txt(row[i]).split()] + [len(w) for w in b['head'][i].split()]
            mins.append(min(max(words, default=3), 16) * 0.2 + 0.5)
        if sum(mins) > total_cm: mins = [m * total_cm / sum(mins) for m in mins]
        extra = total_cm - sum(mins); tw = sum(wts)
        widths = [mins[i] + extra * wts[i] / tw for i in range(n)]
        t.autofit = False
        for i, col in enumerate(t.columns): col.width = Cm(widths[i])
        for row in t.rows:
            for i, c in enumerate(row.cells): c.width = Cm(widths[i])
        if b.get('src'): source(b['src'])
        else: d.add_paragraph().paragraph_format.space_after = Pt(2)
    elif k == 'fig':
        caption(b['cap'], 'fig').paragraph_format.keep_with_next = True
        p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.keep_with_next = True
        from PIL import Image
        w, h = Image.open(f"{src}/{b['img']}").size; width = Cm(13.5 if w / h > 1.4 else 10)
        p.add_run().add_picture(f"{src}/{b['img']}", width=width)
        if b.get('src'): source(b['src'])
os.makedirs(os.path.dirname(out), exist_ok=True); d.save(out); print('OK', out)
