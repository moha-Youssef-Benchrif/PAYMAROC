<p align="center">
  <img src="assets/banner-en.png" alt="PayMaroc · Risk Cockpit: managing the risks of a growing fintech" width="100%">
</p>

<p align="center"><sub><a href="README.md">🇫🇷 Français</a> · <b>🇬🇧 English</b></sub></p>

<p align="center"><sub>📄 <a href="RESUME.en.md">One-page project summary</a></sub></p>

<h1 align="center">PayMaroc · Risk Cockpit</h1>

<p align="center">
  <b>An interactive website that turns a fintech's risk analysis into reasoning you can manipulate, verify and defend.</b>
</p>

<p align="center">
  <a href="https://moha-youssef-benchrif.github.io/PAYMAROC/en/"><img alt="Demo" src="https://img.shields.io/badge/demo-GitHub%20Pages-636c76?style=flat-square&labelColor=F4F2EC&color=636c76"></a>
  <img alt="Version" src="https://img.shields.io/badge/version-tbd-636c76?style=flat-square&labelColor=F4F2EC">
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-636c76?style=flat-square&labelColor=F4F2EC"></a>
  <img alt="Runtime" src="https://img.shields.io/badge/runtime-0%20dependencies-636c76?style=flat-square&labelColor=F4F2EC">
  <img alt="Stack" src="https://img.shields.io/badge/stack-HTML%20%C2%B7%20CSS%20%C2%B7%20JS%20%C2%B7%20SVG-636c76?style=flat-square&labelColor=F4F2EC">
  <img alt="Tooling" src="https://img.shields.io/badge/tooling-Python%20%C2%B7%20Node%20%C2%B7%20Playwright-636c76?style=flat-square&labelColor=F4F2EC">
  <img alt="Case" src="https://img.shields.io/badge/case-fictional-636c76?style=flat-square&labelColor=F4F2EC">
</p>

> [!NOTE]
> **No "build" badge, on purpose.** The repository has no continuous-integration pipeline, so a build badge would be misleading. Checks run locally (see [Quality and tests](#-quality-and-tests)). The *version* badge is for the team to fill in.

> [!NOTE]
> **Language.** The site and its deliverables are written in French (EMSI Tanger coursework). This README is translated; page names below are given in English with the French label in parentheses where useful.

---

## Contents

1. [Problem and solution](#-problem-and-solution)
2. [Product overview](#-product-overview)
3. [Design workflow](#-design-workflow)
4. [Data pipeline](#-data-pipeline)
5. [Tech stack and dataviz](#-tech-stack-and-dataviz)
6. [Methods at a glance](#-methods-at-a-glance)
7. [Quickstart](#-quickstart)
8. [Quality and tests](#-quality-and-tests)
9. [Repository structure](#-repository-structure)
10. [Limits and roadmap](#-limits-and-roadmap)

---

## ◼ Problem and solution

**The case.** *PayMaroc* is a **fictional** mobile-payment fintech growing fast (subject 04, EMSI Tanger, Financial Engineering 5GF, group G5). Six clues in the case show that growth is outrunning controls: cancelled transactions, dependence on a single provider, inconsistently documented incidents, incidents with no criticality level, blurred roles, and priority given to fast feature releases.

**The problem.** A risk analysis delivered as static documents is hard to verify: you cannot see where a score comes from, who is responsible for what, or what an action would change. Figures drift apart as soon as one file is edited without updating the others.

**The solution.** A static website where **every page reads one single data source**. You can change a rating, simulate an action plan, classify an incident, and trace any figure back to the case clue that justifies it. The deliverables (Excel, Word, PowerPoint, PDF) are built from the same source, so they cannot contradict each other.

| Without the project | With the project |
|---|---|
| Scores frozen in a table | Scores recomputed whenever P or G changes |
| Unclear origin of figures | Traceability: clue → risk → recommendation |
| Documents out of sync | One source, five formats |
| Hypotheses mixed with facts | **Case fact / inference / hypothesis** labels |

> [!IMPORTANT]
> The **P × G** score is a **pedagogical**, qualitative ranking rule. It is not a statistical probability, an expected loss, or a financial measure of risk. The scope is the course's (COSO 2013, identification, typology, qualitative mapping, governance): no VaR, no PD/LGD, no ALM, no AMMC framework.

---

## ◼ Product overview

17 pages in four families, tied together by a common thread: **6 clues → 11 risks → 5 COSO gaps → 7 recommendations → 7 indicators**.

| Family | Pages |
|---|---|
| **Steering** | Dashboard |
| **Analysis** | Framing and hypotheses · Risk register · P × G map · Actors and conflicts · Governance and RACI · COSO diagnosis · Incidents · Recommen&shy;dations |
| **Method** | Transparency · Training |
| **Deliverables** | Excel workbook · Report · Decision note · Defense (soutenance) · Grading grid · Quality check |

**Key interactions**

- [x] Rating simulator: P and G sliders, global recomputation
- [x] Action-plan simulator: tick recommendations and see the effect on ratings (qualitative illustration)
- [x] Incident classification simulator: criticality C1 to C4 = maximum of four dimensions
- [x] Transparency mode: where every figure comes from
- [x] Training: revision cards and a simulated jury
- [x] Search (`Ctrl K`), light / dark mode, mobile layout

---

## ◼ Design workflow

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#F4F2EC','primaryTextColor':'#111111','primaryBorderColor':'#111111','lineColor':'#6e7781','secondaryColor':'#E6E3DA','tertiaryColor':'#FFFFFF'}}}%%
flowchart TB
    A["① Research<br/>brief, grading grid,<br/>6 case clues"] --> B["② Wireframing<br/>page structure<br/>and user journey"]
    B --> C["③ Information<br/>architecture<br/>17 pages · 4 families · common thread"]
    C --> D["④ Prototyping<br/>HTML / CSS<br/>light + dark theme"]
    D --> E["⑤ Dataviz integration<br/>native SVG generated<br/>from the single source"]
    E --> F["⑥ Tests<br/>consistency checks,<br/>Playwright, mobile"]
    F -. "iterate" .-> B
    F --> G(["Release<br/>GitHub Pages"])

    classDef step fill:#F4F2EC,stroke:#111111,stroke-width:2px,color:#111111;
    classDef strong fill:#111111,stroke:#6e7781,stroke-width:2px,color:#F4F2EC;
    classDef mid fill:#D9D6CC,stroke:#111111,stroke-width:1.5px,color:#111111;
    class A,B,C step;
    class D,E mid;
    class F,G strong;
```

> [!NOTE]
> **Methodological honesty.** There was no user study in the strict sense: the "users" are the professor and the jury, and "research" means analysing the brief, the grading grid and the six case clues. No usability test with real people has been run (see [Limits](#-limits-and-roadmap)).

**The six steps, explained**

1. **Research.** Read the brief, separate what is *given* (6 clues) from what is *added* (hypotheses H01 to H13), fix the allowed scope.
2. **Wireframing.** Decide, page by page, which question the user asks and which answer must come first.
3. **Information architecture.** Order the pages following the course's reasoning: risk → COSO gap → action → owner → indicator. A "common thread" banner shows the chain at all times.
4. **Prototyping.** Build directly in HTML/CSS: light and dark theme, responsive, restrained transitions, an instant loading screen.
5. **Dataviz integration.** Generate charts as **native SVG** from the data: P × G matrix, COSO radar, actor–risk diagram, governance schemas.
6. **Tests.** Consistency checks at build time, Playwright scripts (console errors, screenshots), mobile layout verification.

---

## ◼ Data pipeline

**1. Build: checks, then generation**

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#F4F2EC','primaryTextColor':'#111111','primaryBorderColor':'#111111','lineColor':'#6e7781'}}}%%
flowchart TD
    S[("data/paymaroc.json<br/>single source of truth")]:::src
    S --> V{"tools/build.py<br/>consistency checks"}:::gate
    V -- "rule violated" --> X(["Build stops"]):::stop
    V -- "OK" --> G["Generation<br/>assets/data.js (window.PM)<br/>Excel · report · note<br/>PowerPoint · PDF<br/>openpyxl · python-docx<br/>python-pptx · Playwright"]:::out

    classDef src fill:#111111,stroke:#6e7781,color:#F4F2EC,stroke-width:2px;
    classDef gate fill:#FFFFFF,stroke:#111111,color:#111111,stroke-width:2.5px;
    classDef stop fill:#FFFFFF,stroke:#111111,color:#111111,stroke-dasharray:4 3;
    classDef out fill:#E6E3DA,stroke:#555555,color:#111111;
```

**2. Rendering in the browser**

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#F4F2EC','primaryTextColor':'#111111','primaryBorderColor':'#111111','lineColor':'#6e7781'}}}%%
flowchart TD
    D["assets/data.js<br/>window.PM"]:::step
    D --> R["Browser-side rendering<br/>views.js · ui.js · transp.js"]:::step
    R --> C["P × G matrix<br/>COSO radar<br/>Actor–risk map<br/><i>native SVG</i><br/>Leverage and simulation bars<br/><i>HTML / CSS</i>"]:::viz
    C --> I(["Interactive charts<br/>simulators · filters · transparency"]):::end_

    classDef step fill:#F4F2EC,stroke:#111111,color:#111111,stroke-width:1.5px;
    classDef viz fill:#D9D6CC,stroke:#111111,color:#111111,stroke-width:1.5px;
    classDef end_ fill:#111111,stroke:#6e7781,color:#F4F2EC,stroke-width:2px;
```

**Checks run by `tools/build.py` before any generation**

- [x] exactly one "A" and at least one "R" per row of the RACI matrix
- [x] every recommendation targets existing risks
- [x] every risk is covered by at least one recommendation
- [x] at least 8 risks and 5 recommendations

> [!TIP]
> To change a rating, an owner or a hypothesis, edit **only** `data/paymaroc.json`, then rerun `python3 tools/build.py`. Never edit `assets/data.js` by hand: it is generated.

---

## ◼ Tech stack and dataviz

**Guiding principle: zero runtime dependencies.** The site is a set of static files: it opens in a browser with no server or installation, and can be hosted as-is on GitHub Pages.

| Technology — status · role · why this choice |
|---|
| **Native SVG**<br>✅ Used<br>🧩 Role: P × G matrix, COSO radar, actor–risk map, governance schemas<br>💡 Why: Crisp at any size, themeable in CSS (light/dark), accessible, no library to load |
| **HTML / CSS** (CSS variables)<br>✅ Used<br>🧩 Role: Interface, light and dark themes, responsive layout, bars and tiles<br>💡 Why: Light, readable, theme driven by variables |
| **JavaScript** (no framework)<br>✅ Used<br>🧩 Role: Hash routing, score computation, simulators, filters<br>💡 Why: Fast start-up; no client-side build step |
| **Mermaid.js**<br>✅ In this README<br>🧩 Role: Process and flow diagrams, rendered natively by GitHub<br>💡 Why: Diagrams versioned with the code, no external image |
| **Python** (`openpyxl`, `python-docx`, `python-pptx`)<br>✅ Used<br>🧩 Role: Building Excel (formulas, charts), Word, PowerPoint<br>💡 Why: Reproducible generation from the single source |
| **Node + Playwright**<br>✅ Used<br>🧩 Role: Screenshots, page-to-PDF and Word export, smoke tests<br>💡 Why: Real browser rendering |
| **esbuild**<br>✅ Used<br>🧩 Role: Bundling and minifying scripts and styles for release<br>💡 Why: Very fast, compact output |
| **D3.js**<br>⚪ Not used<br>💡 Why: Relevant for large-scale custom charts; here directly generated SVG is enough |
| **ECharts**<br>⚪ Not used<br>💡 Why: Ideal for large data volumes; the dataset is small (11 risks) |
| **Recharts**<br>⚪ Not used<br>💡 Why: Requires React; the project does not use it |
| **Tailwind CSS**<br>⚪ Not used<br>💡 Why: Styles are hand-written CSS with variables; Tailwind is an option if the project adopts a framework |

> [!NOTE]
> The last four rows (D3, ECharts, Recharts, Tailwind) are listed as **options considered**, not dependencies: the project does not use them. Presenting them as used would be inaccurate.

**Performance (release build)**

- core scripts bundled and minified; styles minified and inlined in the HTML
- heavy pages (report, training, Excel preview) loaded on demand
- non-blocking fonts, system font first, instant loading screen

> [!TIP]
> Measured load times: **to be completed** (no measurement has been recorded).

---

## ◼ Methods at a glance

| Step / Method — goal · tool · result |
|---|
| **Brief and clue analysis**<br>🎯 Understand what the reader must be able to verify<br>🛠 Reading the brief, grading grid<br>✅ Scope, list of facts and hypotheses |
| **Single data model**<br>🎯 Avoid any contradiction between pages and documents<br>🛠 `data/paymaroc.json`<br>✅ One source for 5 formats |
| **Consistency checks**<br>🎯 Stop inconsistencies from reaching the interface<br>🛠 `tools/build.py`<br>✅ Build stops if a rule is violated |
| **Information architecture**<br>🎯 Guide the reader through the course's reasoning<br>🛠 17 pages, 4 families, common-thread banner<br>✅ Clear journey, no loss of bearings |
| **Rating matrix**<br>🎯 Show where risks concentrate<br>🛠 Generated SVG / HTML, semantic colours<br>✅ Immediate reading of the level |
| **Simulators**<br>🎯 Make the analysis hands-on in front of a jury<br>🛠 JavaScript, global recomputation<br>✅ Instant answer to "what if?" |
| **Transparency mode**<br>🎯 Make every figure's source visible<br>🛠 `assets/transp.js`, fact / inference / hypothesis labels<br>✅ Sourced figures |
| **Light / dark theme**<br>🎯 Readability and comfort<br>🛠 CSS variables<br>✅ Controlled contrast in both themes |
| **Performance**<br>🎯 Fast loading, instant start-up<br>🛠 esbuild, on-demand loading<br>✅ Lightweight site |
| **Tests**<br>🎯 Catch errors and regressions<br>🛠 Playwright, built-in quality check<br>✅ No console errors on the pages tested |
| **Release**<br>🎯 Share without installing anything<br>🛠 `tools/build_pages.py`, GitHub Pages<br>✅ Public demo, 4 deliverables + PDF note |

---

## ◼ Quickstart

**Prerequisites.** A modern browser is enough to *use* the site. To *regenerate* data and deliverables: Python 3, Node.js and the packages below.

```bash
# 1) Get the project
git clone https://github.com/moha-Youssef-Benchrif/PAYMAROC.git
cd PAYMAROC

# 2) Use the site (no server needed)
open index.html            # macOS · Linux: xdg-open index.html · Windows: start index.html

# 3) Or serve it locally
python3 -m http.server 8080  # then http://localhost:8080
```

```bash
# Regenerate after editing data/paymaroc.json
pip install openpyxl python-docx python-pptx
python3 tools/build.py        # checks + assets/data.js + Excel workbook

# Prepare the release build (minified scripts, 4 deliverables + PDF note)
# English version of the site (en/): translates the interface and the data; re-run after any text change
ACORN=/path/to/acorn node tools/i18n/build_en.js   # npm i acorn
python3 tools/build_pages.py  # downloads esbuild if needed (npm); includes docs/en/

# Smoke tests (requires Playwright)
npm i playwright && npx playwright install chromium
node tools/test_features.js
```

> [!WARNING]
> This single repository holds everything: sources, build tools, deliverables and site. GitHub Pages serves the `docs/` folder (minified build, with a start-up screen), generated by `python3 tools/build_pages.py`; regenerate and commit it after any change to the site. The root (`index.html`) remains the readable version, for development. The site caches itself on first load (`docs/sw.js`, generated by `build_pages.py`, downloads excluded) and then works offline. It is also installable as an app (`manifest.webmanifest` for French and `en/manifest.webmanifest` for English).

**Deliverables and how to regenerate them**

| Deliverable — location · regeneration |
|---|
| **L1 Report**<br>📍 `#/rapport` · Word in `downloads/`<br>🔁 `node tools/export_docx.js` then `python3 tools/make_docx.py` |
| **L2 Excel workbook**<br>📍 `downloads/Livrable2_…xlsx`<br>🔁 `python3 tools/build.py` |
| **L3 Responsibilities**<br>📍 `#/gouv`, `#/acteurs`<br>🔁 site pages |
| **L4 Decision note**<br>📍 `#/note` · Word and PDF<br>🔁 `node tools/export_note.js` then `python3 tools/make_note_docx.py` |
| **L5 Presentation**<br>📍 `#/soutenance` · PowerPoint<br>🔁 `node tools/export_pptx.js` then `python3 tools/make_pptx.py` |

---

## ◼ Quality and tests

- [x] **10 automatic checks** shown in the *Quality check* page (computed on the data)
- [x] build-time consistency checks (`tools/build.py`)
- [x] Playwright scripts: page loading, console errors, screenshots
- [x] site / Excel workbook comparison, result by result
- [x] mobile overflow fixes
- [ ] continuous integration (CI): **not in place**
- [ ] usability tests with real users: **not done**
- [ ] quantified performance measurements: **to be completed**

---

## ◼ Repository structure

```text
.
├── index.html              # single page (hash navigation #/page)
├── assets/                 # scripts, styles, logos
│   ├── data.js             # GENERATED from data/paymaroc.json
│   ├── lib.js · views.js · transp.js · ui.js · main.js   # core (loaded at start-up)
│   └── report.js · train.js · excelview.js               # loaded on demand
├── data/paymaroc.json      # single source of truth
├── en/                     # GENERATED: English version of the site (tools/i18n/build_en.js)
├── downloads/              # deliverables (Word, Excel, PowerPoint, PDF)
├── tools/                  # build, export, tests
├── docs/                   # GENERATED: minified site served by GitHub Pages (tools/build_pages.py)
└── README.md · README.en.md
```

---

## ◼ Limits and roadmap

> [!CAUTION]
> **Fictional case.** No real PayMaroc data. Figures added to the case (headcount, volumes, deadlines) are **numbered hypotheses H01 to H13**, to be validated with the professor. Simulations are qualitative, not forecasts.

**Known limits**

- P × G rating is subjective and open to debate;
- test coverage is not exhaustive;
- **site** palette: green and amber (brand accent); the black / off-white palette applies to this README and its diagrams.

**Roadmap (suggestions)**

- [ ] validate hypotheses H01 to H13 with the professor
- [ ] add continuous integration (build + smoke tests) and a real build badge
- [ ] measure and document performance
- [x] MIT license added (see [LICENSE](LICENSE))
- [ ] usability test with 3 to 5 people

---

<p align="center">
  <sub>MIT License · Group G5 · BENCHRIF Mohamed Youssef · ABERCHAN Youssef<br>
  Financial Engineering 5GF · EMSI Tanger · Prof. Zenab Elmenzhi</sub>
</p>
