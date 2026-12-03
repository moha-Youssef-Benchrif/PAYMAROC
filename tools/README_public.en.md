<p align="center">
  <img src="assets/banner-en.png" alt="PayMaroc · Risk Cockpit: managing the risks of a growing fintech" width="100%">
</p>

<p align="center"><sub><a href="README.md">🇫🇷 Français</a> · <b>🇬🇧 English</b></sub></p>

<p align="center"><sub>📄 <a href="RESUME.md">One-page project summary</a> (in French)</sub></p>

<h1 align="center">PayMaroc · Risk Cockpit</h1>

<p align="center">
  <b>An interactive website that turns a fintech's risk analysis into reasoning you can manipulate, verify and defend.</b>
</p>

<p align="center">
  <a href="https://yussefnegotiumx-stack.github.io/paymaroc/"><img alt="Demo" src="https://img.shields.io/badge/demo-GitHub%20Pages-111111?style=flat-square&labelColor=F4F2EC&color=111111"></a>
  <img alt="Version" src="https://img.shields.io/badge/version-tbd-111111?style=flat-square&labelColor=F4F2EC">
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-111111?style=flat-square&labelColor=F4F2EC"></a>
  <img alt="Runtime" src="https://img.shields.io/badge/runtime-0%20dependencies-111111?style=flat-square&labelColor=F4F2EC">
  <img alt="Stack" src="https://img.shields.io/badge/stack-HTML%20%C2%B7%20CSS%20%C2%B7%20JS%20%C2%B7%20SVG-111111?style=flat-square&labelColor=F4F2EC">
  <img alt="Tooling" src="https://img.shields.io/badge/tooling-Python%20%C2%B7%20Node%20%C2%B7%20Playwright-111111?style=flat-square&labelColor=F4F2EC">
  <img alt="Case" src="https://img.shields.io/badge/case-fictional-111111?style=flat-square&labelColor=F4F2EC">
</p>

> [!NOTE]
> **Public repository = published version.** It contains the optimised site (minified scripts) and the deliverables to download. The readable source code, data and build scripts live in a private project repository. No "build" badge: there is no continuous-integration pipeline; the *version* badge is for the team to fill in.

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
7. [Use the site](#-use-the-site)
8. [Download the deliverables](#-download-the-deliverables)
9. [Quality and tests](#-quality-and-tests)
10. [Repository contents](#-repository-contents)
11. [Limits and roadmap](#-limits-and-roadmap)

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
| **Analysis** | Framing and hypotheses · Risk register · P × G map · Actors and conflicts · Governance and RACI · COSO diagnosis · Incidents · Recommendations |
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
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#F4F2EC','primaryTextColor':'#111111','primaryBorderColor':'#111111','lineColor':'#111111','secondaryColor':'#E6E3DA','tertiaryColor':'#FFFFFF'}}}%%
flowchart LR
    A["① Research<br/>brief, grading grid,<br/>6 case clues"] --> B["② Wireframing<br/>page structure<br/>and user journey"]
    B --> C["③ Information<br/>architecture<br/>17 pages · 4 families · common thread"]
    C --> D["④ Prototyping<br/>HTML / CSS<br/>light + dark theme"]
    D --> E["⑤ Dataviz integration<br/>native SVG generated<br/>from the single source"]
    E --> F["⑥ Tests<br/>consistency checks,<br/>Playwright, mobile"]
    F -. "iterate" .-> B
    F --> G(["Release<br/>GitHub Pages"])

    classDef step fill:#F4F2EC,stroke:#111111,stroke-width:2px,color:#111111;
    classDef strong fill:#111111,stroke:#111111,stroke-width:2px,color:#F4F2EC;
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

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#F4F2EC','primaryTextColor':'#111111','primaryBorderColor':'#111111','lineColor':'#111111'}}}%%
flowchart TD
    S[("data/paymaroc.json<br/>single source of truth")]:::src
    S --> V{"tools/build.py<br/>consistency checks"}:::gate
    V -- "rule violated" --> X(["Build stops"]):::stop
    V -- "OK" --> D["assets/data.js<br/>window.PM"]:::step
    V -- "OK" --> XL["Excel workbook<br/>openpyxl · formulas"]:::out
    D --> R["Browser-side rendering<br/>views.js · ui.js · transp.js"]:::step
    R --> C1["P × G matrix<br/>native SVG"]:::viz
    R --> C2["COSO radar<br/>native SVG"]:::viz
    R --> C3["Actor–risk map<br/>native SVG"]:::viz
    R --> C4["Leverage and simulation bars<br/>HTML / CSS"]:::viz
    C1 & C2 & C3 & C4 --> I(["Interactive charts<br/>simulators · filters · transparency"]):::end_
    S --> DOC["Report, note, PowerPoint, PDF<br/>Playwright · python-docx · python-pptx"]:::out

    classDef src fill:#111111,stroke:#111111,color:#F4F2EC,stroke-width:2px;
    classDef gate fill:#FFFFFF,stroke:#111111,color:#111111,stroke-width:2.5px;
    classDef stop fill:#FFFFFF,stroke:#111111,color:#111111,stroke-dasharray:4 3;
    classDef step fill:#F4F2EC,stroke:#111111,color:#111111,stroke-width:1.5px;
    classDef viz fill:#D9D6CC,stroke:#111111,color:#111111,stroke-width:1.5px;
    classDef out fill:#E6E3DA,stroke:#555555,color:#111111;
    classDef end_ fill:#111111,stroke:#111111,color:#F4F2EC,stroke-width:2px;
```

**Checks run by `tools/build.py` (private repository) before any generation**

- [x] exactly one "A" and at least one "R" per row of the RACI matrix
- [x] every recommendation targets existing risks
- [x] every risk is covered by at least one recommendation
- [x] at least 8 risks and 5 recommendations

> [!NOTE]
> `data/paymaroc.json` and `tools/build.py` live in the private repository. Here, the data is already embedded in the published site (`assets/app.min.js`).

---

## ◼ Tech stack and dataviz

**Guiding principle: zero runtime dependencies.** The site is a set of static files: it opens in a browser with no server or installation, and can be hosted as-is on GitHub Pages.

| Technology | Status in this project | Role | Why this choice |
|---|---|---|---|
| **Native SVG** | ✅ Used | P × G matrix, COSO radar, actor–risk map, governance schemas | Crisp at any size, themeable in CSS (light/dark), accessible, no library to load |
| **HTML / CSS** (CSS variables) | ✅ Used | Interface, light and dark themes, responsive layout, bars and tiles | Light, readable, theme driven by variables |
| **JavaScript** (no framework) | ✅ Used | Hash routing, score computation, simulators, filters | Fast start-up; no client-side build step |
| **Mermaid.js** | ✅ In this README | Process and flow diagrams, rendered natively by GitHub | Diagrams versioned with the code, no external image |
| **Python** (`openpyxl`, `python-docx`, `python-pptx`) | ✅ Used | Building Excel (formulas, charts), Word, PowerPoint | Reproducible generation from the single source |
| **Node + Playwright** | ✅ Used | Screenshots, page-to-PDF and Word export, smoke tests | Real browser rendering |
| **esbuild** | ✅ Used | Bundling and minifying scripts and styles for release | Very fast, compact output |
| **D3.js** | ⚪ Not used | — | Relevant for large-scale custom charts; here directly generated SVG is enough |
| **ECharts** | ⚪ Not used | — | Ideal for large data volumes; the dataset is small (11 risks) |
| **Recharts** | ⚪ Not used | — | Requires React; the project does not use it |
| **Tailwind CSS** | ⚪ Not used | — | Styles are hand-written CSS with variables; Tailwind is an option if the project adopts a framework |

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

| Step / Method | UI/UX goal | Tool / Technology | Expected result |
|---|---|---|---|
| Brief and clue analysis | Understand what the reader must be able to verify | Reading the brief, grading grid | Scope, list of facts and hypotheses |
| Single data model | Avoid any contradiction between pages and documents | `data/paymaroc.json` | One source for 5 formats |
| Consistency checks | Stop inconsistencies from reaching the interface | `tools/build.py` | Build stops if a rule is violated |
| Information architecture | Guide the reader through the course's reasoning | 17 pages, 4 families, common-thread banner | Clear journey, no loss of bearings |
| Rating matrix | Show where risks concentrate | Generated SVG / HTML, semantic colours | Immediate reading of the level |
| Simulators | Make the analysis hands-on in front of a jury | JavaScript, global recomputation | Instant answer to "what if?" |
| Transparency mode | Make every figure's source visible | `assets/transp.js`, fact / inference / hypothesis labels | Sourced figures |
| Light / dark theme | Readability and comfort | CSS variables | Controlled contrast in both themes |
| Performance | Fast loading, instant start-up | esbuild, on-demand loading | Lightweight site |
| Tests | Catch errors and regressions | Playwright, built-in quality check | No console errors on the pages tested |
| Release | Share without installing anything | GitHub Pages | Public demo, 4 deliverables + PDF note |

---

## ◼ Use the site

**Online**: <https://yussefnegotiumx-stack.github.io/paymaroc/> · **English version**: <https://yussefnegotiumx-stack.github.io/paymaroc/en/> (FR / EN button in the menu; the five deliverables are also available in English)

**Locally, no server**: download or clone the repository, then open `index.html` in a modern browser.

```bash
git clone https://github.com/yussefnegotiumx-stack/paymaroc.git
cd paymaroc
open index.html            # macOS · Linux: xdg-open index.html · Windows: start index.html

# or, with a small local server
python3 -m http.server 8080  # then http://localhost:8080
```

**Host your own copy (GitHub Pages)**: *Settings → Pages → Deploy from a branch → `main` → `/ (root)`*. The `.nojekyll` file is already there.

> [!TIP]
> Shortcuts: `Ctrl K` for search, theme button to switch light / dark. In *Recommendations*, try "Toutes" (all) to see the effect of the full plan.

> [!WARNING]
> Scripts are **minified**: the code is intentionally unreadable in this repository. To modify the site, use the source repository (private).

---

## ◼ Download the deliverables

| Deliverable | File | Also in the site |
|---|---|---|
| L1 Report | [`Livrable1_Rapport_PayMaroc_G5.docx`](downloads/Livrable1_Rapport_PayMaroc_G5.docx) | `#/rapport` |
| L2 Excel workbook | [`Livrable2_Registre_Risques_PayMaroc_G5.xlsx`](downloads/Livrable2_Registre_Risques_PayMaroc_G5.xlsx) | `#/excel` |
| L3 Responsibilities | site pages | `#/gouv`, `#/acteurs` |
| L4 Decision note | [`.docx`](downloads/Livrable4_Note_de_decision_PayMaroc_G5.docx) · [`.pdf`](downloads/Livrable4_Note_de_decision_PayMaroc_G5.pdf) | `#/note` |
| L5 Presentation | [`Livrable5_Presentation_PayMaroc_G5.pptx`](downloads/Livrable5_Presentation_PayMaroc_G5.pptx) | `#/soutenance` |
| Slideshow (8 / 5 slides) | [`FR 8`](downloads/Diaporama_PayMaroc_G5.pptx) · [`FR 5`](downloads/Diaporama_PayMaroc_G5_Court.pptx) · [`EN 8`](downloads/Slideshow_PayMaroc_G5_EN.pptx) · [`EN 5`](downloads/Slideshow_PayMaroc_G5_Short_EN.pptx) | — |
| Visual guide (25 / 8 pp.) | [`FR 25`](downloads/Guide_Visuel_Site_PayMaroc_G5.pdf) · [`FR 8`](downloads/Guide_Visuel_Site_PayMaroc_G5_Court.pdf) · [`EN 25`](downloads/Guide_Visual_Site_PayMaroc_G5_EN.pdf) · [`EN 8`](downloads/Guide_Visual_Site_PayMaroc_G5_Short_EN.pdf) | — |

> [!NOTE]
> The deliverables are written in French.

---

## ◼ Quality and tests

Checks are run in the source repository before release:

- [x] **10 automatic checks** visible in the site's *Quality check* page
- [x] data consistency checks (RACI, recommendations, risk coverage)
- [x] Playwright scripts: console errors and screenshots
- [x] site / Excel workbook comparison
- [ ] continuous integration: **not in place**
- [ ] usability tests with real users: **not done**
- [ ] quantified performance measurements: **to be completed**

---

## ◼ Repository contents

```text
.
├── index.html          # single page (hash navigation #/page), inlined styles
├── assets/
│   ├── app.min.js      # site core (minified): data, calculations, pages
│   ├── extra.min.js    # on-demand pages (report, training, Excel preview)
│   ├── excel.js        # workbook data, loaded on demand
│   └── logo*, banner*  # visual identity
├── downloads/          # deliverables to download
├── .nojekyll
└── README.md · README.en.md
```

---

## ◼ Limits and roadmap

> [!CAUTION]
> **Fictional case.** No real PayMaroc data. Figures added to the case (headcount, volumes, deadlines) are **numbered hypotheses H01 to H13**, to be validated with the professor. Simulations are qualitative, not forecasts.

**Known limits**

- P × G rating is subjective and open to debate;
- test coverage is not exhaustive;
- **site** palette: green and amber (brand accent); the black / off-white palette applies to this README and its diagrams;
- readable source code is only available in the private repository.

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
