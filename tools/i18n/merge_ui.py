"""Fusionne tsv/01–04 (fragments d'interface FR → EN) en en_ui.json. Les tsv ≥ 05 concernent les données (fr_json.json)."""
import json, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
fr = json.load(open('fr_fragments.json')); d = {}
for f in sorted(glob.glob('tsv/0[1-4].txt')):
    for ln in open(f, encoding='utf8'):
        ln = ln.rstrip('\n')
        if ln: i, t = ln.split(' ||| ', 1); d[int(i)] = t
assert len(d) == len(fr), (len(d), len(fr))
json.dump({fr[i]: d[i] for i in d}, open('en_ui.json', 'w'), ensure_ascii=False, indent=0)
print('en_ui.json', len(d))
