#!/usr/bin/env python3
"""Ajoute les captures de l'interface du site (FR) au Livrable 5 (PowerPoint) et au Livrable 1 (Word).
Usage : python3 tools/add_interface_shots.py <pptx> <docx> [dossier_captures]
Idempotent : ne fait rien si la diapositive / l'annexe existe déjà."""
import copy, os, re, sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from docx import Document
from docx.shared import Inches as DI
from PIL import Image

PPTX, DOCX = sys.argv[1], sys.argv[2]
SHOTS = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'interface_shots')
shot = lambda n: os.path.join(SHOTS, n)
URL = 'https://moha-youssef-benchrif.github.io/PAYMAROC/'
MUTED, LINE = RGBColor.from_string('6B7B72'), RGBColor.from_string('D8E2DC')

# ------------------------------------------------------------------ PowerPoint
def patch_pptx(path):
    """Intègre la capture du tableau de bord à la diapositive « Méthode » (3e) sans ajouter de diapositive :
    le livret impose 10 à 12 diapositives, le fichier en compte déjà 12."""
    prs = Presentation(path)
    s = prs.slides[2]
    if any(sh.shape_type == 13 for sh in s.shapes):
        print('pptx : capture déjà présente'); return
    sh = list(s.shapes)
    assert sh[0].text_frame.text.startswith('2 · MÉTHODE') and len(sh) == 9, 'diapositive 3 inattendue'
    def geo(shape, x, y, w, h):
        shape.left, shape.top, shape.width, shape.height = Inches(x), Inches(y), Inches(w), Inches(h)
    def fsize(shape, big, small):
        for para in shape.text_frame.paragraphs:
            for r in para.runs:
                r.font.size = Pt(big if (r.font.bold or (r.font.size and r.font.size.pt >= 16)) else small)
    geo(sh[5], 0.65, 1.7, 5.6, 3.0); fsize(sh[5], 14, 13)
    geo(sh[6], 0.65, 4.15, 5.6, 1.05); geo(sh[7], 0.8, 4.2, 5.3, 0.95); fsize(sh[7], 12, 12)
    geo(sh[8], 0.65, 5.75, 12.0, 1.1); fsize(sh[8], 13, 13)
    f = '1_tableau_de_bord.png'; w, h = Image.open(shot(f)).size
    W = 6.15; x = 6.55; y = 1.7; H = W * h / w
    pic = s.shapes.add_picture(shot(f), Inches(x), Inches(y), Inches(W), Inches(H))
    pic.line.color.rgb = LINE; pic.line.width = Pt(0.75)
    c = pic._element.nvPicPr.cNvPr
    c.set('descr', "Capture d'écran : tableau de bord du site PayMaroc, avec la question, les points à retenir et le compromis à arbitrer"); c.set('name', 'Interface du site')
    t = s.shapes.add_textbox(Inches(x), Inches(y + H + 0.05), Inches(W), Inches(0.5)); tf = t.text_frame; tf.word_wrap = True
    r = tf.paragraphs[0].add_run(); r.text = "Le site interactif (tableau de bord) : même source de données que le rapport et le classeur · " + URL.replace('https://', '')
    r.font.size = Pt(11); r.font.name = 'Calibri'; r.font.color.rgb = MUTED
    nt = s.notes_slide.notes_text_frame
    nt.text = nt.text.rstrip() + " Montrer le site (ou la capture) : le tableau de bord reprend les mêmes chiffres que le rapport et le classeur."
    prs.save(path); print('pptx : capture ajoutée à la diapositive 3,', len(prs.slides), 'diapositives')

# ------------------------------------------------------------------ Word
def patch_docx(path):
    d = Document(path)
    if any(p.text.startswith('Annexe H.') for p in d.paragraphs):
        print('docx : annexe H déjà présente'); return
    ps = d.paragraphs
    idx = lambda start: next(i for i, p in enumerate(ps) if p.text.startswith(start))
    head, intro = ps[idx('Annexe G.')], ps[idx('Annexe G.') + 1]
    cap, imgp, src = ps[idx('Figure 1.')], ps[idx('Figure 1.') + 1], ps[idx('Figure 1.') + 2]
    figs = [int(m.group(1)) for p in ps for m in [re.match(r'^Figure (\d+)\.', p.text)] if m]
    nf = max(figs); body = d.element.body; sect = body.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}sectPr')
    def clone(tpl, text=None):
        e = copy.deepcopy(tpl._p)
        runs = e.findall('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}r')
        for r in runs[1:]: e.remove(r)
        if text is not None:
            t = runs[0].find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t'); t.text = text
        sect.addprevious(e)
        from docx.text.paragraph import Paragraph
        return Paragraph(e, tpl._parent)
    clone(head, 'Annexe H. Interface du site interactif (captures d\'écran)')
    clone(intro, "Cette annexe présente quatre écrans du site interactif qui accompagne le dossier. Le site, le classeur Excel et ce rapport reposent sur la même "
                 f"source de données. Les captures montrent l'interface en français, en affichage clair ; le site est consultable en ligne à l'adresse {URL} et fonctionne hors connexion après un premier chargement.")
    items = [('1_tableau_de_bord.png', 'Tableau de bord du site interactif'),
             ('2_registre.png', 'Registre des risques (onze risques, filtres par catégorie et par niveau)'),
             ('3_cartographie.png', 'Cartographie P × G et simulateur de cotation'),
             ('4_recommandations.png', 'Recommandations priorisées et simulateur de plan d\'action')]
    for i, (f, label) in enumerate(items, 1):
        clone(cap, f'Figure {nf + i}. {label}')
        e = copy.deepcopy(imgp._p)
        for r in e.findall('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}r'): e.remove(r)
        sect.addprevious(e)
        from docx.text.paragraph import Paragraph
        pp = Paragraph(e, imgp._parent); run = pp.add_run()
        pic = run.add_picture(shot(f), width=DI(6.4))
        dp = run._r.xpath('.//wp:docPr')[0]; dp.set('descr', f"Capture d'écran : {label}"); dp.set('name', f'Interface {i}')
        clone(src, "Source : site interactif du projet (capture d'écran, interface en français).")
    # renvoi dans la section 1.2 (dernier paragraphe de la méthode, avant le tableau 2)
    i12 = idx('1.2 Méthode et périmètre'); target = [p for p in ps[i12 + 1:i12 + 6] if p.text.startswith('La démarche suit')][0]
    last = target.runs[-1]; r = copy.deepcopy(last._r); target._p.append(r)
    r.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t').text = " Les écrans du site interactif qui accompagne ce rapport sont reproduits en annexe H."
    r.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t').set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    d.save(path); print('docx : annexe H ajoutée, figures', nf + 1, 'à', nf + 4)

patch_pptx(PPTX)
patch_docx(DOCX)
