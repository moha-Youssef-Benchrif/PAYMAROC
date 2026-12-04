# PayMaroc · Risk Cockpit — project summary

> One-page summary. Full details: [README.md](README.md) (FR) · [README.en.md](README.en.md) (EN). French version: [RESUME.md](RESUME.md).

## In one sentence
An interactive site with **no runtime dependencies** that turns the risk analysis of a **fictional** fintech (PayMaroc, topic 04 "Risk management of a fintech in its growth phase") into reasoning you can manipulate, check and defend.

**Context:** EMSI Tanger · Financial Engineering 5GF · Group G5 (BENCHRIF Mohamed Youssef, ABERCHAN Youssef) · Prof. Zenab Elmenzhi.

## The analytical thread
6 case clues → **11 risks** → **5 COSO 2013 gaps** → **7 recommendations** → 7 monitoring indicators.
Result: 4 high risks out of 11 (R01 and R04 on top, score 20); with the full plan simulated, high risks go from 4 to 1 and the average score from 12.8 to 7.1 (R01 stays at 15).

## Technical principle
- **A single data source** (`data/paymaroc.json`); every page of the site and every deliverable is derived from it, so they cannot contradict each other.
- Static HTML · CSS · JS · SVG site, **17 pages**: dashboard, framing, register, P × G map, stakeholders, governance and RACI, COSO, incidents, recommendations, transparency, practice (73 cards + simulated jury), Excel, report, memo, defense, grid, quality control.
- Build tooling: Python, Node, Playwright, LibreOffice (file generation and smoke tests).
- Labels everywhere: **case fact / inference / assumption**.

## What is delivered
| Item — formats · FR · EN |
|---|
| **Interactive site**<br>📄 GitHub Pages<br>FR ✔ · EN ✔ (`/en/`) |
| **L1 Report**<br>📄 Word<br>FR ✔ · EN ✔ |
| **L2 Risk register**<br>📄 Excel (linked sheets, formulas)<br>FR ✔ · EN ✔ |
| **L4 Decision memo**<br>📄 Word + PDF<br>FR ✔ · EN ✔ |
| **L5 Presentation**<br>📄 PowerPoint<br>FR ✔ · EN ✔ |
| **Slideshows (8 and 5 slides)**<br>📄 PowerPoint<br>FR ✔ · EN ✔ |
| **Visual guides (25 and 8 pages)**<br>📄 PDF<br>FR ✔ · EN ✔ |

Single repository (sources + site) · Demo: <https://moha-youssef-benchrif.github.io/PAYMAROC/en/> · download buttons on the dashboard (guides) and the Defense page (slideshows).

## Rebuild
```bash
python3 tools/build.py            # Excel + assets/data.js from data/paymaroc.json
python3 tools/build_pages.py      # docs/ (minified site served by GitHub Pages) and docs/en/
sh tools/i18n/build_all.sh        # full English version: site, deliverables, slideshows, guides
```
The English version is produced at build time with a FR→EN dictionary (`tools/i18n/`); the guides are in `tools/guide/`.

## Scope and limits
- **Fictional case**: no real data; the added figures are **assumptions H01 to H13**, to be validated with the professor.
- Within the course scope (COSO 2013, qualitative mapping, governance). **P × G is a pedagogical ranking**, not a probability or an expected loss; simulations are indicative.
- English translations not reviewed by a human; no continuous integration (checks are run locally).

## Next steps
Validate H01–H13 · declare AI-assistant use according to the school's rules · rehearse the defense with the simulated jury.

MIT License.
