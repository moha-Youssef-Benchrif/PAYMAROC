# PayMaroc · Risk Cockpit — résumé du projet

> Fiche de synthèse d'une page. Détail complet : [README.md](README.md) (FR) · [README.en.md](README.en.md) (EN). English version: [RESUME.en.md](RESUME.en.md).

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
| Élément — formats · FR · EN |
|---|
| **Site interactif**<br>📄 GitHub Pages<br>FR ✔ · EN ✔ (`/en/`) |
| **L1 Rapport**<br>📄 Word<br>FR ✔ · EN ✔ |
| **L2 Registre des risques**<br>📄 Excel (feuilles liées, formules)<br>FR ✔ · EN ✔ |
| **L4 Note de décision**<br>📄 Word + PDF<br>FR ✔ · EN ✔ |
| **L5 Présentation**<br>📄 PowerPoint<br>FR ✔ · EN ✔ |
| **Diaporamas (8 et 5 diapos)**<br>📄 PowerPoint<br>FR ✔ · EN ✔ |
| **Guides visuels (25 et 8 pages)**<br>📄 PDF<br>FR ✔ · EN ✔ |

Dépôt unique (sources + site) · Démo : <https://yussefnegotiumx-stack.github.io/PAYMAROC/> · boutons de téléchargement sur le tableau de bord (guides) et la page Soutenance (diaporamas).

## Reconstruire
```bash
python3 tools/build.py            # Excel + assets/data.js depuis data/paymaroc.json
python3 tools/build_pages.py      # docs/ (site minifié servi par GitHub Pages) et docs/en/
sh tools/i18n/build_all.sh        # version anglaise complète : site, livrables, diaporamas, guides
```
La version anglaise est produite à la compilation par dictionnaire FR→EN (`tools/i18n/`) ; les guides sont dans `tools/guide/`.

## Périmètre et limites
- **Cas fictif** : aucune donnée réelle ; les chiffres ajoutés sont les **hypothèses H01 à H13**, à valider avec la professeure.
- Dans le périmètre du cours (COSO 2013, cartographie qualitative, gouvernance). **P × G est un classement pédagogique**, pas une probabilité ni une perte attendue ; les simulations sont indicatives.
- Traductions anglaises non relues par un humain ; pas d'intégration continue (contrôles exécutés en local).

## Prochaines étapes
Valider H01–H13 · déclarer l'usage d'un assistant IA selon le règlement de l'école · répéter la soutenance avec le jury simulé.

Licence MIT.
