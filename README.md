# PayMaroc — Maîtrise des risques d'une fintech en phase de croissance

Site interactif et tableau de bord (Sujet 04, Groupe G5, 5GF, EMSI Tanger). Cas fictif.

## Utilisation
Ouvrir `index.html` dans un navigateur (aucun serveur ni dépendance). Pages : tableau de bord, cadrage, registre, cartographie P × G (simulateur de notes), acteurs–risques, gouvernance et RACI, COSO, incidents (simulateur de criticité + tableau de suivi), recommandations, rapport (L1, imprimable en PDF), note de décision (L4, 1 page A4), soutenance (L5, 12 diapositives + chrono 12 min), contrôle qualité.

## Livrables
- L1 Rapport : page `#/rapport` → Imprimer / PDF
- L2 Classeur Excel : `downloads/Livrable2_Registre_Risques_PayMaroc_G5.xlsx`
- L3 Matrice des responsabilités : page `#/gouv` (RACI, schémas actuel/cible), `#/acteurs` (carte acteurs–risques)
- L4 Note de décision : `#/note`
- L5 Présentation : `#/soutenance`

## Source unique
`data/paymaroc.json` alimente tout. Après modification : `python3 tools/build.py` (régénère `assets/data.js` et le classeur Excel, et vérifie la cohérence).
