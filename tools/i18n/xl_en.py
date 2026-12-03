#!/usr/bin/env python3
"""Version anglaise du classeur Excel (Livrable 2) : exécute tools/build.py puis tools/build_excel_view.py
avec les chaînes traduites (même dictionnaire que le site) et les données anglaises (en/assets/data.js).
Sorties : downloads/Livrable2_Risk_Register_PayMaroc_G5_EN.xlsx et en/assets/excel.js. Prérequis : build_en.js déjà exécuté, LibreOffice."""
import ast, json, os, re, sys, glob
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(H))
EN_FILE = 'Livrable2_Risk_Register_PayMaroc_G5_EN.xlsx'

def load_pairs(frfile, pattern):
    fr = json.load(open(f'{H}/{frfile}', encoding='utf8')); d = {}
    for f in sorted(glob.glob(f'{H}/tsv/{pattern}')):
        for ln in open(f, encoding='utf8'):
            m = re.match(r'^(\d+) \|\|\| (.*)$', ln.rstrip('\n'))
            if m: d[fr[int(m.group(1))]] = m.group(2)
    return d
DICT = {}
for f in ('en_ui.json', 'en_extra.json'): DICT.update(json.load(open(f'{H}/{f}', encoding='utf8')))
DICT.update(load_pairs('fr_json.json', '05.txt')); DICT.update(load_pairs('fr_xlsx.json', 'xl.txt')); DICT.update(load_pairs('fr_dl.json', 'xl_dl.txt')); DICT.update(load_pairs('fr_ds.json', 'xl_ds.txt'))
SHEETS = {'Lisez-moi': 'Read me', 'Synthèse': 'Summary', 'Registre': 'Register', 'Cartographie': 'Mapping', 'Justificatifs': 'Justifications', 'Cible': 'Target', 'Plan': 'Plan',
          'Recommandations': 'Recommendations', 'COSO': 'COSO', 'Acteurs-Risques': 'Actors-Risks', 'RACI': 'RACI', 'Suivi incidents': 'Incident tracking', 'Hypothèses': 'Hypotheses', 'Traçabilité': 'Traceability', 'Contrôles': 'Controls'}
DICT.update(SHEETS)
QUOTED = {'Élevé': 'High', 'Modéré': 'Moderate', 'Faible': 'Low', 'Opérationnel': 'Operational', 'Financier': 'Financial', 'Conformité': 'Compliance', 'Interne': 'Internal',
          'Fait du cas': 'Case fact', 'Inférence': 'Inference', 'Clôturé': 'Closed', 'Ouvert,En cours,Escaladé,Clôturé': 'Open,In progress,Escalated,Closed'}
PATHS = {'Diaporama_PayMaroc_G5_Court.pptx': 'Slideshow_PayMaroc_G5_Short_EN.pptx', 'Diaporama_PayMaroc_G5.pptx': 'Slideshow_PayMaroc_G5_EN.pptx', 'Livrable2_Registre_Risques_PayMaroc_G5.xlsx': EN_FILE, 'assets/excel.js': 'en/assets/excel.js', 'assets/data.js': '../../../tmp/_en_unused_data.js', 'data/paymaroc.json': '../../../tmp/_paymaroc_en.json'}
MISSING = {}

def tr(s):
    k = s.strip()
    if k in DICT:
        i = s.index(k) if k else 0; return s[:i] + DICT[k] + s[i + len(k):]
    o = s
    for fr, en in SHEETS.items():
        o = re.sub(r"(?<![\w'])" + re.escape(fr) + r"!", en + '!', o); o = o.replace(f"'{fr}'!", f"'{en}'!")
    for fr, en in QUOTED.items(): o = o.replace(f'"{fr}"', f'"{en}"').replace(f'"<>{fr}"', f'"<>{en}"')
    for fr, en in PATHS.items(): o = o.replace(fr, en)
    if o == s and re.search(r'[A-Za-zÀ-ÿ]{3,}', s) and (re.search(r'[À-ÿ]', s) or ' ' in k): MISSING[k] = 1
    return o

class T(ast.NodeTransformer):
    def visit_Constant(self, n):
        if isinstance(n.value, str) and not re.fullmatch(r'[a-z][a-z_0-9]*', n.value): n.value = tr(n.value)   # les clés de données (minuscules) restent intactes
        return n

def run(script, extra_globals=None):
    path = f'{ROOT}/tools/{script}'; tree = ast.parse(open(path, encoding='utf8').read())
    # les docstrings et les messages console ne sont pas traduits ; le reste l'est
    tree = ast.fix_missing_locations(T().visit(tree))
    g = {'__file__': path, '__name__': '__main__'}; exec(compile(tree, path, 'exec'), g)

if __name__ == '__main__':
    src = open(f'{ROOT}/en/assets/data.js', encoding='utf8').read()
    D = json.loads(re.sub(r'^[\s\S]*?window\.PM = ', '', src).rstrip().rstrip(';'))
    json.dump(D, open('/tmp/_paymaroc_en.json', 'w', encoding='utf8'), ensure_ascii=False)
    which = sys.argv[1:] or ['build.py', 'build_excel_view.py']
    for s in which:
        run(s)
    for k in MISSING: print('NON TRADUIT:', repr(k)[:140])
