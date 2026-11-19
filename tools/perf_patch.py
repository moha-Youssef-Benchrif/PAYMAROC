#!/usr/bin/env python3
"""Chargement paresseux du classeur (excel.js, ~100 Ko) : il n'est téléchargé que pour les pages qui l'utilisent. Idempotent."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'assets/main.js')
s = open(p, encoding='utf-8').read()
if 'ensureXL' not in s:
    a = "function render() {\n"
    assert a in s
    b = """/* Chargement paresseux du classeur : seules ces pages utilisent PM_XL */
const NEEDS_XL = ['excel', 'rapport', 'note', 'soutenance'];
let _xlP = null;
function ensureXL() {
  if (window.PM_XL) return Promise.resolve();
  return _xlP = _xlP || new Promise((ok, ko) => { const el = document.createElement('script'); el.src = 'assets/excel.js'; el.onload = ok; el.onerror = () => { _xlP = null; ko(); }; document.head.appendChild(el); });
}
function render() {
  if (NEEDS_XL.includes(cur) && !window.PM_XL) {
    $('#view').innerHTML = '<div class="card"><p class="muted" style="margin:0">Chargement du classeur…</p></div>';
    const page = cur; ensureXL().then(() => { if (cur === page) render(); }, () => { $('#view').innerHTML = '<div class="card"><p>Le classeur n\\'a pas pu être chargé. Rechargez la page.</p></div>'; });
    return;
  }
"""
    s = s.replace(a, b, 1)
    open(p, 'w', encoding='utf-8').write(s)
print('ok')
