#!/usr/bin/env python3
"""Place le logo dans le masque des diapositives du PowerPoint (au lieu d'une image par diapositive). Idempotent."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'tools/make_pptx.py')
s = open(p, encoding='utf-8').read()

if 'add_master_logo' not in s:
    helper = '''
from lxml import etree
def add_master_logo(prs, path, x, y, w, h):
    """Insère une image dans le masque des diapositives : elle apparaît sur toutes les mises en page et reste déplaçable depuis Affichage > Masque des diapositives."""
    master = prs.slide_master
    _, rid = master.part.get_or_add_image_part(path)
    tree = master.shapes._spTree
    ids = [int(e.get('id')) for e in tree.iter() if e.tag.endswith('}cNvPr') and (e.get('id') or '').isdigit()]
    nid = max(ids or [1]) + 1
    ns = 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
    xml = (f'<p:pic {ns}><p:nvPicPr><p:cNvPr id="{nid}" name="Logo PayMaroc" descr="Logo PayMaroc"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr userDrawn="1"/></p:nvPicPr>'
           f'<p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
           f'<p:spPr><a:xfrm><a:off x="{int(Inches(x))}" y="{int(Inches(y))}"/><a:ext cx="{int(Inches(w))}" cy="{int(Inches(h))}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')
    tree.append(etree.fromstring(xml))
'''
    s = s.replace("blank = prs.slide_layouts[6]\n", "blank = prs.slide_layouts[6]\n" + helper + "add_master_logo(prs, os.path.join(ASSETS, 'logo-192.png'), 12.35, 0.32, 0.5, 0.5)\n", 1)
    # plus d'image par diapositive : le logo vient du masque
    s = s.replace("    s.shapes.add_picture(os.path.join(ASSETS, 'logo-192.png'), Inches(12.35), Inches(0.32), Inches(0.5), Inches(0.5))\n", "", 1)
    # la diapositive de titre a son grand logo : elle n'affiche pas les objets du masque
    s = s.replace("s = prs.slides.add_slide(blank); sl = I['slides'][0]\n", "s = prs.slides.add_slide(blank); sl = I['slides'][0]\ns._element.set('showMasterSp', '0')\n", 1)
    assert 'add_master_logo(prs' in s and "showMasterSp" in s and "Inches(12.35), Inches(0.32)" not in s
    open(p, 'w', encoding='utf-8').write(s)
print('ok')
