# PayMaroc · Risk Cockpit — résumé du projet

> Fiche de synthèse d'une page. Détail complet : [README.md](README.md) (FR)

## En une phrase
Un site interactif, **sans dépendance à l'exécution**, qui transforme l'analyse des risques d'une fintech **fictive** (PayMaroc, sujet 04 « Maîtrise des risques d'une fintech en phase de croissance ») en un raisonnement que l'on peut manipuler, vérifier et défendre.

**Contexte :** EMSI Tanger · Génie Financier 5GF · Groupe G5 (BENCHRIF Mohamed Youssef, ABERCHAN Youssef) · Prof. Zenab Elmenzhi.

## Fil rouge de l'analyse
6 indices du cas → **11 risques** → **5 lacunes COSO 2013** → **7 recommandations** → 7 indicateurs de suivi.
Résultat : 4 risques élevés sur 11 (R01 et R04 en tête, score 20) ; avec le plan complet simulé, 4 → 1 risque élevé et score moyen 12,8 → 7,1 (R01 reste à 15).

## Principe technique
- **Une seule source de données** (`data/paymaroc.json`) ; toutes les pages du site et tous les livrables en sont dérivés : ils ne peuvent pas se contredire.
- Site statique HTML · CSS · JS · SVG, **17 pages** : tableau de bord, cadrage, registre, cartographie P × G, acteurs, gouvernance et RACI, COSO, incidents, recommandations, transparence, entraînement (73 fiches + jury simulé), Excel, rapport, note, soutenance, grille, contrôle qualité.
- Outillage de fabrication : Python, Node, Playwright, LibreOffice (génération des fichiers et tests de fumée).
- Étiquettes partout : **fait du cas / inférence / hypothèse**.

## Ce qui est livré
| Élément — format |
|---|
| **Site interactif**<br>📄 GitHub Pages |
| **L1 Rapport**<br>📄 Word |
| **L2 Registre des risques**<br>📄 Excel (feuilles liées, formules) |
| **L4 Note de décision**<br>📄 Word + PDF |
| **L5 Présentation**<br>📄 PowerPoint |
| **Diaporamas (8 et 5 diapos)**<br>📄 PowerPoint |
| **Guides visuels (25 et 8 pages)**<br>📄 PDF |

Dépôt unique (sources + site) · Démo : <https://moha-youssef-benchrif.github.io/PAYMAROC/> · boutons de téléchargement sur le tableau de bord (guides) et la page Soutenance (diaporamas).

## Reconstruire
```bash
python3 tools/build.py            # Excel + assets/data.js depuis data/paymaroc.json
python3 tools/build_pages.py      # docs/ (site minifié servi par GitHub Pages)
```
Les guides sont produits par `tools/guide/` ; les captures de l'interface (présentation, rapport) par `tools/capture_interface.js` et `tools/add_interface_shots.py`.

## Périmètre et limites
- **Cas fictif** : aucune donnée réelle ; les chiffres ajoutés sont les **hypothèses H01 à H13**, à valider avec la professeure.
- Dans le périmètre du cours (COSO 2013, cartographie qualitative, gouvernance). **P × G est un classement pédagogique**, pas une probabilité ni une perte attendue ; les simulations sont indicatives.
- Pas d'intégration continue (contrôles exécutés en local).

## Prochaines étapes
Valider H01–H13 · déclarer l'usage d'un assistant IA selon le règlement de l'école · répéter la soutenance avec le jury simulé.

Licence MIT.
