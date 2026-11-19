# PayMaroc — Maîtrise des risques d'une fintech en phase de croissance

Site interactif et tableau de bord (Sujet 04, Groupe G5, 5GF, EMSI Tanger). Cas fictif.

## Utilisation
Ouvrir `index.html` dans un navigateur (aucun serveur ni dépendance). Pages : tableau de bord, cadrage, registre, cartographie P × G (simulateur de notes), acteurs–risques, gouvernance et RACI, COSO, incidents (simulateur de criticité + tableau de suivi), recommandations, rapport (L1, imprimable en PDF), note de décision (L4, 1 page A4), soutenance (L5, 12 diapositives + chrono 12 min), contrôle qualité.

## Livrables
- L1 Rapport : page `#/rapport` → Imprimer / PDF, ou Word : `downloads/Livrable1_Rapport_PayMaroc_G5.docx` (régénéré par `node tools/export_docx.js /tmp/docx_build && python3 tools/make_docx.py /tmp/docx_build`, nécessite Playwright et python-docx)
- L2 Classeur Excel : `downloads/Livrable2_Registre_Risques_PayMaroc_G5.xlsx`
- L3 Matrice des responsabilités : page `#/gouv` (RACI, schémas actuel/cible), `#/acteurs` (carte acteurs–risques)
- L4 Note de décision : `#/note` ou Word : `downloads/Livrable4_Note_de_decision_PayMaroc_G5.docx` (régénéré par `node tools/export_note.js /tmp/note_build && python3 tools/make_note_docx.py /tmp/note_build`)
- L5 Présentation : `#/soutenance` ou PowerPoint : `downloads/Livrable5_Presentation_PayMaroc_G5.pptx` (régénéré par `node tools/export_pptx.js /tmp/pptx_build && python3 tools/make_pptx.py /tmp/pptx_build`, nécessite python-pptx)

## Source unique
`data/paymaroc.json` alimente tout. Après modification : `python3 tools/build.py` (régénère `assets/data.js` et le classeur Excel, et vérifie la cohérence).

## Publication (GitHub Pages)
Le site est statique : racine du dépôt, branche `main`. Dans Settings → Pages, choisir « Deploy from a branch », branche `main`, dossier `/ (root)`. Adresse : `https://<compte>.github.io/<nom-du-dépôt>/`. Un dépôt privé exige une offre GitHub payante ; sinon le dépôt doit être public.
