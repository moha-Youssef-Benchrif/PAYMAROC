<p align="center">
  <img src="assets/banner.png" alt="PayMaroc · Risk Cockpit : maîtrise des risques d'une fintech en phase de croissance" width="100%">
</p>

<p align="center"><sub><b>🇫🇷 Français</b> · <a href="README.en.md">🇬🇧 English</a></sub></p>

<p align="center"><sub>📄 <a href="RESUME.md">Résumé du projet en une page</a> · <a href="RESUME.en.md">English summary</a></sub></p>

<h1 align="center">PayMaroc · Risk Cockpit</h1>

<p align="center">
  <b>Un site interactif qui transforme l'analyse des risques d'une fintech en un raisonnement que l'on peut manipuler, vérifier et défendre.</b>
</p>

<p align="center">
  <a href="https://yussefnegotiumx-stack.github.io/PAYMAROC/"><img alt="Démo" src="https://img.shields.io/badge/d%C3%A9mo-GitHub%20Pages-111111?style=flat-square&labelColor=F4F2EC&color=111111"></a>
  <img alt="Version" src="https://img.shields.io/badge/version-%C3%A0%20d%C3%A9finir-111111?style=flat-square&labelColor=F4F2EC">
  <a href="LICENSE"><img alt="Licence MIT" src="https://img.shields.io/badge/licence-MIT-111111?style=flat-square&labelColor=F4F2EC"></a>
  <img alt="Runtime" src="https://img.shields.io/badge/runtime-0%20d%C3%A9pendance-111111?style=flat-square&labelColor=F4F2EC">
  <img alt="Stack" src="https://img.shields.io/badge/stack-HTML%20%C2%B7%20CSS%20%C2%B7%20JS%20%C2%B7%20SVG-111111?style=flat-square&labelColor=F4F2EC">
  <img alt="Outillage" src="https://img.shields.io/badge/outillage-Python%20%C2%B7%20Node%20%C2%B7%20Playwright-111111?style=flat-square&labelColor=F4F2EC">
  <img alt="Cas" src="https://img.shields.io/badge/cas-fictif-111111?style=flat-square&labelColor=F4F2EC">
</p>

> [!NOTE]
> **Pas de badge « build » volontairement.** Le dépôt n'a pas de pipeline d'intégration continue : afficher un badge de build serait trompeur. Les contrôles sont exécutés localement (voir [Qualité](#-qualité-et-tests)). Le badge *version* est à renseigner par l'équipe.

---

## Sommaire

1. [Problématique et solution](#-problématique-et-solution)
2. [Aperçu du produit](#-aperçu-du-produit)
3. [Processus de conception](#-processus-de-conception-design-workflow)
4. [Pipeline de données](#-pipeline-de-données)
5. [Stack technologique et dataviz](#-stack-technologique-et-dataviz)
6. [Tableau récapitulatif des méthodes](#-tableau-récapitulatif-des-méthodes)
7. [Quickstart](#-quickstart)
8. [Qualité et tests](#-qualité-et-tests)
9. [Structure du dépôt](#-structure-du-dépôt)
10. [Limites et feuille de route](#-limites-et-feuille-de-route)

---

## ◼ Problématique et solution

**Le cas.** *PayMaroc* est une fintech de paiement mobile **fictive** en forte croissance (sujet 04, EMSI Tanger, Génie Financier 5GF, groupe G5). Six indices du cas montrent que la croissance dépasse ses contrôles : opérations annulées, dépendance à un prestataire unique, incidents documentés de façon hétérogène, incidents sans criticité, rôles flous, priorité au déploiement rapide.

**Le problème.** Une analyse de risques livrée en documents statiques est difficile à vérifier : on ne voit pas d'où vient un score, qui est responsable de quoi, ni l'effet d'une action. Les chiffres se contredisent dès que l'on modifie un fichier sans mettre à jour les autres.

**La solution.** Un site statique dont **toutes les pages lisent une source de données unique**. On peut y modifier une cotation, simuler un plan d'action, classer un incident, remonter de chaque chiffre à l'indice du cas qui le justifie. Les livrables (Excel, Word, PowerPoint, PDF) sont fabriqués à partir de la même source : ils ne peuvent pas se contredire.

| Sans le projet | Avec le projet |
|---|---|
| Scores figés dans un tableau | Scores recalculés à chaque changement de P ou G |
| Origine des chiffres floue | Traçabilité indice → risque → recom&shy;mandation |
| Documents désynchronisés | Une source, cinq formats |
| Hypothèses mélangées aux faits | Étiquettes **fait du cas / inférence / hypothèse** |

> [!IMPORTANT]
> Le score **P × G** est une règle de classement **pédagogique** et qualitative. Ce n'est ni une probabilité statistique, ni une perte attendue, ni une mesure financière. Le périmètre est celui du cours (COSO 2013, identification, typologie, cartographie qualitative, gouvernance) : ni VaR, ni PD/LGD, ni ALM, ni référentiel AMMC.

---

## ◼ Aperçu du produit

17 pages réparties en quatre familles, reliées par un fil rouge : **6 indices → 11 risques → 5 lacunes COSO → 7 recommandations → 7 indicateurs**.

| Famille | Pages |
|---|---|
| **Pilotage** | Tableau de bord |
| **Analyse** | Cadrage et hypothèses · Registre · Cartographie P × G · Acteurs et conflits · Gouvernance et RACI · Diagnostic COSO · Incidents · Recommandations |
| **Méthode** | Transparence · Entraînement |
| **Livrables** | Classeur Excel · Rapport · Note de décision · Soutenance · Grille de notation · Contrôle qualité |

**Interactions clés**

- [x] Simulateur de cotation : curseurs P et G, recalcul global
- [x] Simulateur de plan d'action : cocher des recommandations, voir l'effet sur les cotations (illustration qualitative)
- [x] Simulateur de classification d'incident : criticité C1 à C4 = maximum de quatre dimensions
- [x] Mode transparence : d'où vient chaque chiffre
- [x] Entraînement : fiches de révision et jury simulé
- [x] Recherche (`Ctrl K`), mode clair / sombre, affichage mobile

---

## ◼ Processus de conception (Design Workflow)

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#F4F2EC','primaryTextColor':'#111111','primaryBorderColor':'#111111','lineColor':'#6e7781','secondaryColor':'#E6E3DA','tertiaryColor':'#FFFFFF'}}}%%
flowchart TB
    A["① Recherche<br/>consigne, grille de notation,<br/>6 indices du cas"] --> B["② Wireframing<br/>structure des pages<br/>et parcours"]
    B --> C["③ Architecture<br/>de l'information<br/>17 pages · 4 familles · fil rouge"]
    C --> D["④ Prototypage<br/>HTML / CSS<br/>thème clair + sombre"]
    D --> E["⑤ Intégration dataviz<br/>SVG natif généré<br/>depuis la source unique"]
    E --> F["⑥ Tests<br/>contrôles de cohérence,<br/>Playwright, mobile"]
    F -. "itération" .-> B
    F --> G(["Publication<br/>GitHub Pages"])

    classDef step fill:#F4F2EC,stroke:#111111,stroke-width:2px,color:#111111;
    classDef strong fill:#111111,stroke:#6e7781,stroke-width:2px,color:#F4F2EC;
    classDef mid fill:#D9D6CC,stroke:#111111,stroke-width:1.5px,color:#111111;
    class A,B,C step;
    class D,E mid;
    class F,G strong;
```

> [!NOTE]
> **Honnêteté méthodologique.** Il n'y a pas eu d'étude utilisateur au sens strict : les « utilisateurs » sont la professeure et le jury, et la « recherche » est l'analyse de la consigne, de la grille de notation et des six indices du cas. Aucun test d'utilisabilité avec des personnes n'a été mené (voir [Limites](#-limites-et-feuille-de-route)).

**Les six étapes, expliquées**

1. **Recherche.** Lire la consigne, extraire ce qui est *donné* (6 indices) de ce qui est *ajouté* (hypothèses H01 à H13), fixer le périmètre autorisé.
2. **Wireframing.** Décider, page par page, quelle question l'utilisateur se pose et quelle réponse il doit voir en premier.
3. **Architecture de l'information.** Ordonner les pages selon le raisonnement du cours : risque → lacune COSO → action → responsable → indicateur. Un bandeau « fil rouge » rappelle la chaîne en permanence.
4. **Prototypage.** Construire directement en HTML/CSS : thème clair et sombre, responsive, transitions sobres, un écran de démarrage immédiat.
5. **Intégration dataviz.** Générer les graphiques en **SVG natif** depuis les données : matrice P × G, radar COSO, diagramme acteurs–risques, schémas de gouvernance.
6. **Tests.** Contrôles de cohérence à la fabrication, scripts Playwright (erreurs de console, captures), vérification de la mise en page mobile.

---

## ◼ Pipeline de données

**1. Fabrication : contrôles puis génération**

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#F4F2EC','primaryTextColor':'#111111','primaryBorderColor':'#111111','lineColor':'#6e7781'}}}%%
flowchart TD
    S[("data/paymaroc.json<br/>source unique de vérité")]:::src
    S --> V{"tools/build.py<br/>contrôles de cohérence"}:::gate
    V -- "règle violée" --> X(["Arrêt de la fabrication"]):::stop
    V -- "OK" --> G["Génération<br/>assets/data.js (window.PM)<br/>Excel · rapport · note<br/>PowerPoint · PDF<br/>openpyxl · python-docx<br/>python-pptx · Playwright"]:::out

    classDef src fill:#111111,stroke:#6e7781,color:#F4F2EC,stroke-width:2px;
    classDef gate fill:#FFFFFF,stroke:#111111,color:#111111,stroke-width:2.5px;
    classDef stop fill:#FFFFFF,stroke:#111111,color:#111111,stroke-dasharray:4 3;
    classDef out fill:#E6E3DA,stroke:#555555,color:#111111;
```

**2. Rendu dans le navigateur**

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#F4F2EC','primaryTextColor':'#111111','primaryBorderColor':'#111111','lineColor':'#6e7781'}}}%%
flowchart TD
    D["assets/data.js<br/>window.PM"]:::step
    D --> R["Rendu côté navigateur<br/>views.js · ui.js · transp.js"]:::step
    R --> C["Matrice P × G<br/>Radar COSO<br/>Carte acteurs–risques<br/><i>SVG natif</i><br/>Barres de levier et de simulation<br/><i>HTML / CSS</i>"]:::viz
    C --> I(["Graphiques interactifs<br/>simulateurs · filtres · transparence"]):::end_

    classDef step fill:#F4F2EC,stroke:#111111,color:#111111,stroke-width:1.5px;
    classDef viz fill:#D9D6CC,stroke:#111111,color:#111111,stroke-width:1.5px;
    classDef end_ fill:#111111,stroke:#6e7781,color:#F4F2EC,stroke-width:2px;
```

**Contrôles exécutés par `tools/build.py` avant toute génération**

- [x] un seul « A » et au moins un « R » par ligne de la matrice RACI
- [x] chaque recommandation vise des risques existants
- [x] chaque risque est couvert par au moins une recommandation
- [x] au moins 8 risques et 5 recommandations

> [!TIP]
> Pour modifier une cotation, un responsable ou une hypothèse, éditez **uniquement** `data/paymaroc.json`, puis relancez `python3 tools/build.py`. Ne modifiez jamais `assets/data.js` à la main : il est généré.

---

## ◼ Stack technologique et dataviz

**Principe directeur : zéro dépendance au runtime.** Le site est un ensemble de fichiers statiques : il s'ouvre dans un navigateur, sans serveur ni installation, et s'héberge tel quel sur GitHub Pages.

| Technologie — statut · rôle · pourquoi ce choix |
|---|
| **SVG natif**<br>✅ Utilisé<br>🧩 Rôle : Matrice P × G, radar COSO, carte acteurs–risques, schémas de gouvernance<br>💡 Pourquoi : Vectoriel net à toute taille, thémable en CSS (clair/sombre), accessible, aucune bibliothèque à charger |
| **HTML / CSS** (variables CSS)<br>✅ Utilisé<br>🧩 Rôle : Interface, thèmes clair et sombre, responsive, barres et tuiles<br>💡 Pourquoi : Léger, lisible, thème piloté par des variables |
| **JavaScript** (sans framework)<br>✅ Utilisé<br>🧩 Rôle : Routage par ancres, calculs de score, simulateurs, filtres<br>💡 Pourquoi : Démarrage rapide ; pas d'étape de build côté client |
| **Mermaid.js**<br>✅ Dans ce README<br>🧩 Rôle : Diagrammes de processus et de flux, rendus nativement par GitHub<br>💡 Pourquoi : Diagrammes versionnés avec le code, sans image externe |
| **Python** (`openpyxl`, `python-docx`, `python-pptx`)<br>✅ Utilisé<br>🧩 Rôle : Fabrication d'Excel (formules, graphiques), Word, PowerPoint<br>💡 Pourquoi : Génération reproductible depuis la source unique |
| **Node + Playwright**<br>✅ Utilisé<br>🧩 Rôle : Captures, export des pages en PDF et Word, tests de fumée<br>💡 Pourquoi : Rendu réel d'un navigateur |
| **esbuild**<br>✅ Utilisé<br>🧩 Rôle : Regroupement et minification des scripts et styles pour la publication<br>💡 Pourquoi : Très rapide, sortie compacte |
| **D3.js**<br>⚪ Non utilisé<br>💡 Pourquoi : Pertinent pour des graphiques sur mesure à grande échelle ; ici le SVG généré directement suffit |
| **ECharts**<br>⚪ Non utilisé<br>💡 Pourquoi : Idéal pour de gros volumes de données ; le jeu de données est petit (11 risques) |
| **Recharts**<br>⚪ Non utilisé<br>💡 Pourquoi : Exige React ; le projet n'en utilise pas |
| **Tailwind CSS**<br>⚪ Non utilisé<br>💡 Pourquoi : Les styles sont écrits en CSS avec variables ; Tailwind est une option si le projet adopte un framework |

> [!NOTE]
> Les quatre dernières lignes (D3, ECharts, Recharts, Tailwind) sont listées comme **options évaluées**, pas comme dépendances : le projet ne les utilise pas. Les afficher comme utilisées serait inexact.

**Performance (publication)**

- scripts du cœur regroupés et minifiés ; styles minifiés et intégrés au HTML
- pages lourdes (rapport, entraînement, aperçu Excel) chargées à la demande
- polices non bloquantes, police système au départ, écran de démarrage immédiat

> [!TIP]
> Temps de chargement mesurés : **à compléter** (aucune mesure n'a été enregistrée).

---

## ◼ Tableau récapitulatif des méthodes

| Étape / Méthode — objectif · outil · résultat |
|---|
| **Analyse de la consigne et des indices**<br>🎯 Comprendre ce que le lecteur doit pouvoir vérifier<br>🛠 Lecture du livret, grille de notation<br>✅ Périmètre, liste de faits et d'hypothèses |
| **Modèle de données unique**<br>🎯 Éviter toute contradiction entre pages et documents<br>🛠 `data/paymaroc.json`<br>✅ Une seule source pour 5 formats |
| **Contrôles de cohérence**<br>🎯 Empêcher qu'une incohérence atteigne l'interface<br>🛠 `tools/build.py`<br>✅ Fabrication stoppée si une règle est violée |
| **Architecture de l'information**<br>🎯 Guider par le raisonnement du cours<br>🛠 17 pages, 4 familles, bandeau fil rouge<br>✅ Parcours clair, sans perte de repère |
| **Matrice de cotation**<br>🎯 Voir où se concentrent les risques<br>🛠 SVG / HTML généré, couleurs sémantiques<br>✅ Lecture immédiate du niveau |
| **Simulateurs**<br>🎯 Rendre l'analyse manipulable devant un jury<br>🛠 JavaScript, recalcul global<br>✅ Réponse instantanée à « et si ? » |
| **Mode transparence**<br>🎯 Rendre la source de chaque chiffre visible<br>🛠 `assets/transp.js`, étiquettes fait / inférence / hypothèse<br>✅ Chiffres sourcés |
| **Thème clair / sombre**<br>🎯 Lisibilité et confort<br>🛠 Variables CSS<br>✅ Contraste maîtrisé dans les deux thèmes |
| **Performance**<br>🎯 Chargement rapide, démarrage immédiat<br>🛠 esbuild, chargement à la demande<br>✅ Site léger |
| **Tests**<br>🎯 Détecter erreurs et régressions<br>🛠 Playwright, contrôle qualité intégré<br>✅ Zéro erreur de console sur les pages testées |
| **Publication**<br>🎯 Partager sans rien installer<br>🛠 `tools/build_pages.py`, GitHub Pages<br>✅ Démo publique, 4 livrables + note PDF |

---

## ◼ Quickstart

**Prérequis.** Un navigateur moderne suffit pour *utiliser* le site. Pour *régénérer* les données et les livrables : Python 3, Node.js, et les paquets ci-dessous.

```bash
# 1) Récupérer le projet
git clone https://github.com/yussefnegotiumx-stack/PAYMAROC.git
cd PAYMAROC

# 2) Utiliser le site (aucun serveur requis)
open index.html            # macOS · Linux : xdg-open index.html · Windows : start index.html

# 3) Ou le servir en local
python3 -m http.server 8080  # puis http://localhost:8080
```

```bash
# Régénérer après modification de data/paymaroc.json
pip install openpyxl python-docx python-pptx
python3 tools/build.py        # contrôles + assets/data.js + classeur Excel

# Préparer la version publiable (scripts minifiés, 4 livrables + note PDF)
# Version anglaise du site (en/) : traduit l'interface et les données, à relancer après toute modification du texte
ACORN=/chemin/vers/acorn node tools/i18n/build_en.js   # npm i acorn
python3 tools/build_pages.py  # télécharge esbuild au besoin (npm) ; inclut docs/en/

# Tests de fumée (nécessite Playwright)
npm i playwright && npx playwright install chromium
node tools/test_features.js
```

> [!WARNING]
> Ce dépôt unique contient tout : sources, outils de fabrication, livrables et site. GitHub Pages sert le dossier `docs/` (version minifiée, avec écran de démarrage), généré par `python3 tools/build_pages.py` ; il faut le régénérer et le commiter après toute modification du site. La racine (`index.html`) reste la version lisible, pour le développement. Le site s'installe en cache au premier chargement (`docs/sw.js`, généré par `build_pages.py`, sans les téléchargements) et fonctionne ensuite sans connexion. Il est aussi installable comme application (manifeste `manifest.webmanifest` en français et `en/manifest.webmanifest` en anglais).

**Livrables et leur régénération**

| Livrable — emplacement · régénération |
|---|
| **L1 Rapport**<br>📍 `#/rapport` · Word dans `downloads/`<br>🔁 `node tools/export_docx.js` puis `python3 tools/make_docx.py` |
| **L2 Classeur Excel**<br>📍 `downloads/Livrable2_…xlsx`<br>🔁 `python3 tools/build.py` |
| **L3 Responsabilités**<br>📍 `#/gouv`, `#/acteurs`<br>🔁 page du site |
| **L4 Note de décision**<br>📍 `#/note` · Word et PDF<br>🔁 `node tools/export_note.js` puis `python3 tools/make_note_docx.py` |
| **L5 Présentation**<br>📍 `#/soutenance` · PowerPoint<br>🔁 `node tools/export_pptx.js` puis `python3 tools/make_pptx.py` |

---

## ◼ Qualité et tests

- [x] **10 vérifications automatiques** affichées dans la page *Contrôle qualité* (calculées sur les données)
- [x] contrôles de cohérence à la fabrication (`tools/build.py`)
- [x] scripts Playwright : ouverture des pages, erreurs de console, captures d'écran
- [x] comparaison site / classeur Excel, résultat par résultat
- [x] correction des débordements sur mobile
- [ ] intégration continue (CI) : **non en place**
- [ ] tests d'utilisabilité avec des utilisateurs : **non réalisés**
- [ ] mesures de performance chiffrées : **à compléter**

---

## ◼ Structure du dépôt

```text
.
├── index.html              # page unique (navigation par ancres #/page)
├── assets/                 # scripts, styles, logos
│   ├── data.js             # GÉNÉRÉ depuis data/paymaroc.json
│   ├── lib.js · views.js · transp.js · ui.js · main.js   # cœur (chargé au démarrage)
│   └── report.js · train.js · excelview.js               # chargés à la demande
├── data/paymaroc.json      # source unique de vérité
├── en/                     # GÉNÉRÉ : version anglaise du site (tools/i18n/build_en.js)
├── downloads/              # livrables (Word, Excel, PowerPoint, PDF)
├── tools/                  # fabrication, export, tests
├── docs/                   # GÉNÉRÉ : site minifié servi par GitHub Pages (tools/build_pages.py)
└── README.md
```

---

## ◼ Limites et feuille de route

> [!CAUTION]
> **Cas fictif.** Aucune donnée réelle de PayMaroc. Les chiffres ajoutés (effectifs, volumes, délais) sont des **hypothèses numérotées H01 à H13**, à valider avec la professeure. Les simulations sont qualitatives, pas des prévisions.

**Limites connues**

- cotation P × G subjective, à débattre ;
- couverture des tests non exhaustive ;
- charte du **site** : thème vert et ambre (accent de marque) ; la charte noir / blanc cassé s'applique à ce README et aux diagrammes.

**Feuille de route (propositions)**

- [ ] valider les hypothèses H01 à H13 avec la professeure
- [ ] ajouter une intégration continue (build + tests de fumée) et un vrai badge de build
- [ ] mesurer et documenter les performances
- [x] licence MIT ajoutée (voir [LICENSE](LICENSE))
- [ ] test d'utilisabilité avec 3 à 5 personnes

---

<p align="center">
  <sub>Licence MIT · Groupe G5 · BENCHRIF Mohamed Youssef · ABERCHAN Youssef<br>
  Génie Financier 5GF · EMSI Tanger · Prof. Zenab Elmenzhi</sub>
</p>
