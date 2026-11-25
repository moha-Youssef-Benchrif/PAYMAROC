#!/usr/bin/env python3
"""Rapport méthodologique en Word : lit le HTML produit par build_method_report.py (/tmp/method_report/pass2.html)
et les figures PNG (make_method_docx.js), puis écrit un .docx propre avec python-docx. Lancer d'abord build_method_report.py et make_method_docx.js."""
import os, re, sys
from bs4 import BeautifulSoup, NavigableString
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f'{ROOT}/downloads/Rapport_Methodologique_Demarche_PayMaroc_G5.docx'
HTML = '/tmp/method_report/pass2.html'; FIG = '/tmp/mdoc/fig{}.png'
GREEN = RGBColor(0x1F, 0x6B, 0x45); GREY = RGBColor(0x55, 0x55, 0x55)
TAGC = {'t-cad': ('1C3F73', 'D9E6F5'), 't-cho': ('1F6B45', 'E4F1E9'), 't-hyp': ('7A4A00', 'FBEBC8'), 't-ver': ('1B5E3A', 'D7EDDF'), 't-nv': ('8B1E14', 'F9DCD8')}
ZC = {'z-hi': ('C2392B', 'F9DCD8'), 'z-mid': ('B9770E', 'FBEBC8'), 'z-lo': ('2D7D4F', 'D7EDDF')}
BODY, HEAD = 'Cambria', 'Calibri'

soup = BeautifulSoup(open(HTML, encoding='utf-8').read(), 'lxml'); body = soup.body
doc = Document()
sec = doc.sections[0]; sec.page_width, sec.page_height = Mm(210), Mm(297)
sec.left_margin = sec.right_margin = Mm(18); sec.top_margin, sec.bottom_margin = Mm(24), Mm(20); sec.header_distance = Mm(10); sec.footer_distance = Mm(9)
sec.different_first_page_header_footer = True
CW = 210 - 36  # largeur utile en mm

def setfont(style, name, size, bold=None, color=None):
    f = style.font; f.name = name; f.size = Pt(size)
    if bold is not None: f.bold = bold
    if color is not None: f.color.rgb = color
    rpr = style.element.get_or_add_rPr(); rf = rpr.find(qn('w:rFonts'))
    if rf is None: rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'): rf.set(qn(a), name)
st = doc.styles
setfont(st['Normal'], BODY, 10.5); st['Normal'].paragraph_format.space_after = Pt(5); st['Normal'].paragraph_format.line_spacing = 1.15
for n, sz, col in (('Heading 1', 18, GREEN), ('Heading 2', 13, RGBColor(0x17, 0x23, 0x1D)), ('Heading 3', 11, GREEN)):
    setfont(st[n], HEAD, sz, True, col); pf = st[n].paragraph_format; pf.keep_with_next = True
    pf.space_before = Pt({'Heading 1': 18, 'Heading 2': 12, 'Heading 3': 9}[n]); pf.space_after = Pt({'Heading 1': 8, 'Heading 2': 4, 'Heading 3': 3}[n])
setfont(st['List Bullet'], BODY, 10.5); setfont(st['List Number'], BODY, 10.5)

def shade(el, fill):
    pr = el.get_or_add_tcPr() if hasattr(el, 'get_or_add_tcPr') else el
    sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), fill); pr.append(sh)
def run_shade(run, fill):
    rpr = run._r.get_or_add_rPr(); sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), fill); rpr.append(sh)
def borders(cell, **kw):
    pr = cell._tc.get_or_add_tcPr(); b = OxmlElement('w:tcBorders')
    for side in ('top', 'left', 'bottom', 'right'):
        v = kw.get(side); e = OxmlElement(f'w:{side}')
        if v: e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), str(v[0])); e.set(qn('w:color'), v[1]); e.set(qn('w:space'), '0')
        else: e.set(qn('w:val'), 'nil')
        b.append(e)
    pr.append(b)
def cell_margins(table, top=40, bottom=40, left=70, right=70):
    pr = table._tbl.tblPr; m = OxmlElement('w:tblCellMar')
    for k, v in (('top', top), ('left', left), ('bottom', bottom), ('right', right)):
        e = OxmlElement(f'w:{k}'); e.set(qn('w:w'), str(v)); e.set(qn('w:type'), 'dxa'); m.append(e)
    pr.append(m)

def add_inline(par, node, size=None, color=None, bold=False, italic=False, head=False):
    """Ajoute le contenu inline d'un nœud HTML à un paragraphe Word."""
    for ch in node.children:
        if isinstance(ch, NavigableString):
            t = re.sub(r'\s+', ' ', str(ch))
            if not t.strip() and not par.runs: continue
            if t:
                r = par.add_run(t); r.bold = bold; r.italic = italic
                if size: r.font.size = Pt(size)
                if color is not None: r.font.color.rgb = color
                if head: r.font.name = HEAD
            continue
        if ch.name == 'br': par.add_run().add_break(); continue
        if ch.name in ('b', 'strong'): add_inline(par, ch, size, color, True, italic, head); continue
        if ch.name in ('i', 'em'): add_inline(par, ch, size, color, bold, True, head); continue
        if ch.name == 'code':
            r = par.add_run(ch.get_text()); r.font.name = 'Consolas'; r.font.size = Pt((size or 10.5) - 1.5); run_shade(r, 'EEF3F0'); continue
        cls = ch.get('class') or []
        tag = next((c for c in cls if c in TAGC), None); z = next((c for c in cls if c in ZC), None)
        if tag:
            fg, bg = TAGC[tag]; r = par.add_run(' ' + ch.get_text().strip() + ' '); r.bold = True; r.font.size = Pt(7.5); r.font.name = HEAD; r.font.color.rgb = RGBColor.from_string(fg); run_shade(r, bg); continue
        if z:
            fg, bg = ZC[z]; r = par.add_run(' ' + ch.get_text().strip() + ' '); r.bold = True; r.font.color.rgb = RGBColor.from_string(fg); run_shade(r, bg)
            if size: r.font.size = Pt(size)
            continue
        add_inline(par, ch, size, color, bold, italic, head)

def para(node, style=None, size=None, color=None, align=None, space_after=None, keep=False):
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph(); add_inline(p, node, size, color)
    if align is not None: p.alignment = align
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    if keep: p.paragraph_format.keep_with_next = True
    return p

def page_break_before(p): p.paragraph_format.page_break_before = True

def widths_from(table_node, ncols):
    ths = table_node.find('thead').find_all('th') if table_node.find('thead') else []
    ws = []
    for th in ths:
        m = re.search(r'width:\s*([\d.]+)mm', th.get('style', '')); ws.append(float(m.group(1)) if m else None)
    if len(ws) != ncols: ws = [None] * ncols
    fixed = sum(w for w in ws if w); free = [i for i, w in enumerate(ws) if not w]
    if free:
        # colonnes libres : répartition selon la longueur moyenne du texte
        lens = {i: 0 for i in free}; rows = table_node.find_all('tr')
        for tr in rows:
            cs = tr.find_all(['td', 'th'])
            for i in free:
                if i < len(cs): lens[i] = max(lens[i], min(len(cs[i].get_text()), 90))
        for i in free: ws[i] = min(max(lens[i], 3) * 1.7 + 7, 85)
    return ws

def table(node):
    rows = node.find_all('tr'); ncols = max(len(r.find_all(['td', 'th'])) for r in rows)
    t = doc.add_table(rows=0, cols=ncols); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False; cell_margins(t)
    ws = widths_from(node, ncols); scale = CW / sum(ws); ws = [w * scale for w in ws]
    tbl_pr = t._tbl.tblPr; lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tbl_pr.append(lay)
    grid = t._tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn('w:gridCol'))): gc.set(qn('w:w'), str(int(ws[i] / 25.4 * 1440)))
    body_i = 0
    for tr in rows:
        is_h = tr.find('th') is not None; cs = tr.find_all(['td', 'th']); row = t.add_row()
        trpr = row._tr.get_or_add_trPr(); cs_ = OxmlElement('w:cantSplit'); trpr.append(cs_)
        if is_h: h = OxmlElement('w:tblHeader'); trpr.append(h)
        else: body_i += 1
        for i, c in enumerate(cs):
            cell = row.cells[i]; cell.width = Mm(ws[i]); p = cell.paragraphs[0]; p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.0
            add_inline(p, c, size=8.5, color=RGBColor(255, 255, 255) if is_h else None, bold=is_h, head=True)
            if is_h: shade(cell._tc, '1F6B45')
            elif body_i % 2 == 0: shade(cell._tc, 'F4F8F5')
            if 'c' in (c.get('class') or []): p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            borders(cell, bottom=(4, 'D3DDD7'))
    sp = doc.add_paragraph(); sp.paragraph_format.space_after = Pt(2); sp.paragraph_format.line_spacing = 0.5
    return t

def callout(node):
    cls = node.get('class') or []; col = 'B9770E' if 'warn' in cls else 'C2392B' if 'lim' in cls else '1F6B45'; bg = 'FBEBC8' if 'warn' in cls else 'FBE6E3' if 'lim' in cls else 'E4F1E9'
    t = doc.add_table(rows=1, cols=1); t.autofit = False; cell_margins(t, 70, 70, 120, 120); c = t.rows[0].cells[0]; c.width = Mm(CW); shade(c._tc, bg); borders(c, left=(24, col))
    first = True
    for ch in node.children:
        if isinstance(ch, NavigableString):
            if not ch.strip(): continue
            continue
    p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
    # titre (b) puis <br> puis texte
    b = node.find('b');
    if b is not None:
        r = p.add_run(b.get_text().upper()); r.bold = True; r.font.size = Pt(8.5); r.font.name = HEAD; r.font.color.rgb = RGBColor.from_string(col)
        p2 = c.add_paragraph(); p2.paragraph_format.space_after = Pt(0); b.extract(); br = node.find('br')
        if br: br.extract()
        add_inline(p2, node, size=10)
    else: add_inline(p, node, size=10)
    sp = doc.add_paragraph(); sp.paragraph_format.space_after = Pt(2); sp.paragraph_format.line_spacing = 0.5

def add_field(par, instr, size=8):
    for kind, txt in (('begin', None), (None, instr), ('end', None)):
        r = par.add_run(); r.font.size = Pt(size); r.font.color.rgb = GREY
        if kind: f = OxmlElement('w:fldChar'); f.set(qn('w:fldCharType'), kind); r._r.append(f)
        else: it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = txt; r._r.append(it)

# ---------------- en-tête / pied de page (pas sur la couverture) ----------------
hp = sec.header.paragraphs[0]; hp.paragraph_format.space_after = Pt(0)
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.shared import Twips
for _p in (hp, sec.footer.paragraphs[0]):
    for _pos in (4680, 9360): _p.paragraph_format.tab_stops.add_tab_stop(Twips(_pos), WD_TAB_ALIGNMENT.CLEAR)
hp.paragraph_format.tab_stops.add_tab_stop(Mm(CW), alignment=2)
hp.add_run().add_picture(f'{ROOT}/assets/logo-192.png', height=Mm(5.5))
r = hp.add_run('  PayMaroc'); r.bold = True; r.font.size = Pt(8); r.font.name = HEAD; r.font.color.rgb = GREEN
r = hp.add_run('\tRapport méthodologique : processus et démarches de travail'); r.font.size = Pt(8); r.font.name = HEAD; r.font.color.rgb = GREY
ppr = hp._p.get_or_add_pPr(); bd = OxmlElement('w:pBdr'); bt = OxmlElement('w:bottom'); bt.set(qn('w:val'), 'single'); bt.set(qn('w:sz'), '6'); bt.set(qn('w:color'), '1F6B45'); bt.set(qn('w:space'), '3'); bd.append(bt); ppr.append(bd)
fp = sec.footer.paragraphs[0]; fp.paragraph_format.tab_stops.add_tab_stop(Mm(CW), alignment=2)
r = fp.add_run('Groupe G5 · 5GF · EMSI Tanger\tPage '); r.font.size = Pt(8); r.font.name = HEAD; r.font.color.rgb = GREY
add_field(fp, 'PAGE'); r = fp.add_run(' / '); r.font.size = Pt(8); r.font.color.rgb = GREY; add_field(fp, 'NUMPAGES')

# ---------------- couverture ----------------
cover = body.find('section', class_='cover')
doc.add_paragraph().add_run().add_picture(f'{ROOT}/assets/logo-horizontal.png', width=Mm(70))
for _ in range(2): doc.add_paragraph()
p = doc.add_paragraph(); r = p.add_run(cover.find(class_='kick').get_text().upper()); r.bold = True; r.font.size = Pt(9); r.font.name = HEAD; r.font.color.rgb = GREEN
p = doc.add_paragraph(); r = p.add_run('Rapport méthodologique'); r.bold = True; r.font.size = Pt(28); r.font.name = HEAD; r.font.color.rgb = GREEN; p.paragraph_format.space_after = Pt(6)
sub = cover.find(class_='sub'); p = doc.add_paragraph(); add_inline(p, sub, size=13, color=RGBColor(0x4A, 0x5A, 0x51), head=True); p.paragraph_format.space_after = Pt(30)
callout(cover.find(class_='callout'))
for _ in range(7): doc.add_paragraph()
meta = cover.find(class_='meta'); p = doc.add_paragraph(); add_inline(p, meta, size=9.5, color=RGBColor(0x4A, 0x5A, 0x51), head=True)
ppr = p._p.get_or_add_pPr(); bd = OxmlElement('w:pBdr'); bt = OxmlElement('w:top'); bt.set(qn('w:val'), 'single'); bt.set(qn('w:sz'), '8'); bt.set(qn('w:color'), '1F6B45'); bt.set(qn('w:space'), '6'); bd.append(bt); ppr.append(bd)

# ---------------- corps ----------------
fig_i = 0; first_h1 = True
for el in cover.find_next_siblings():
    cls = el.get('class') or []
    if el.name == 'h1':
        p = doc.add_paragraph(style='Heading 1'); add_inline(p, el)
        if first_h1 or 'pb' in cls: page_break_before(p)
        first_h1 = False
        ppr = p._p.get_or_add_pPr(); bd = OxmlElement('w:pBdr'); bt = OxmlElement('w:bottom'); bt.set(qn('w:val'), 'single'); bt.set(qn('w:sz'), '8'); bt.set(qn('w:color'), '1F6B45'); bt.set(qn('w:space'), '3'); bd.append(bt); ppr.append(bd)
    elif el.name == 'h2': p = doc.add_paragraph(style='Heading 2'); add_inline(p, el)
    elif el.name == 'h3': p = doc.add_paragraph(style='Heading 3'); add_inline(p, el)
    elif el.name == 'p':
        if 'src' in cls: para(el, size=8, color=GREY, space_after=8)
        else: para(el, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    elif el.name in ('ul', 'ol'):
        for li in el.find_all('li', recursive=False): para(li, style='List Bullet' if el.name == 'ul' else 'List Number', space_after=3)
    elif el.name == 'table': table(el)
    elif el.name == 'div' and 'toc' in cls:
        for row in el.find_all('div', recursive=False):
            n = row.find(class_='n').get_text().strip(); t = row.find(class_='t').get_text().strip(); l2 = 'l2' in (row.get('class') or [])
            p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(1.5); p.paragraph_format.left_indent = Mm(6 if l2 else 0)
            r = p.add_run((n + '  ' if n else '') + t); r.font.name = HEAD; r.font.size = Pt(9 if l2 else 10); r.bold = not l2
            if not l2: r.font.color.rgb = RGBColor(0x17, 0x23, 0x1D)
    elif el.name == 'div' and 'callout' in cls: callout(el)
    elif el.name == 'div' and 'kpis' in cls:
        items = el.find_all('div', recursive=False); t = doc.add_table(rows=1, cols=len(items)); t.autofit = False; cell_margins(t, 60, 60, 60, 60)
        for i, d in enumerate(items):
            c = t.rows[0].cells[i]; c.width = Mm(CW / len(items)); borders(c, top=(4, 'D3DDD7'), bottom=(4, 'D3DDD7'), left=(4, 'D3DDD7'), right=(4, 'D3DDD7'))
            p = c.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after = Pt(0)
            r = p.add_run(d.find('b').get_text()); r.bold = True; r.font.size = Pt(18); r.font.name = HEAD; r.font.color.rgb = GREEN
            p2 = c.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER; p2.paragraph_format.space_after = Pt(0); d.find('b').extract(); r = p2.add_run(d.get_text().strip()); r.font.size = Pt(8); r.font.name = HEAD; r.font.color.rgb = GREY
        sp = doc.add_paragraph(); sp.paragraph_format.space_after = Pt(2)
    elif el.name == 'div' and 'fig' in cls:
        sq = el.find('svg', class_='sq') is not None
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.keep_with_next = True; p.paragraph_format.space_after = Pt(2)
        p.add_run().add_picture(FIG.format(fig_i), width=Mm(95 if sq else CW - 4)); fig_i += 1
        c = el.find(class_='cap')
        if c: q = para(c, size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2); [setattr(r, 'bold', True) for r in q.runs]
        s = el.find(class_='src')
        if s: para(s, size=8, color=GREY, space_after=8, align=WD_ALIGN_PARAGRAPH.CENTER)
    elif el.name == 'div' and 'cap' in cls:
        p = para(el, size=9, keep=True, space_after=3); [setattr(r, 'bold', True) for r in p.runs]
    elif el.name == 'div' and 'src' in cls: para(el, size=8, color=GREY, space_after=8)

cp = doc.core_properties; cp.title = 'Rapport méthodologique : processus et démarches de travail (PayMaroc, G5)'; cp.author = 'Groupe G5 (avec assistance IA)'; cp.subject = "Sujet 04 : maîtrise des risques d'une fintech en phase de croissance"
doc.save(OUT); print('OK', OUT, 'figures', fig_i)
