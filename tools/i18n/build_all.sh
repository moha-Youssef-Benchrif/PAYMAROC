#!/bin/sh
# Reconstruit toute la version anglaise : site (en/), classeur, livrables Word/PowerPoint/PDF, puis le site publiable.
# Inclut aussi diaporamas et guides visuels (tools/guide/). Prérequis : npm i acorn (variable ACORN), Playwright, LibreOffice, python-docx, python-pptx, openpyxl.
set -e
cd "$(dirname "$0")/../.."
node tools/i18n/build_en.js
python3 tools/i18n/xl_en.py
python3 tools/build_pages.py
python3 tools/i18n/deliver_en.py
python3 tools/build_pages.py
# diaporamas (8 et 5 diapos) et guides visuels en anglais
python3 tools/i18n/xl_en.py make_diaporama_pptx.py
python3 tools/i18n/xl_en.py make_diaporama_court_pptx.py
SITE="file://$PWD/en/index.html" OUT=/tmp/pdf_en/s node tools/guide/capture.js
python3 tools/guide/build_guide_en.py /tmp/pdf_en/s /tmp/pdf_en
node tools/guide/pdf.js /tmp/pdf_en/guide.html downloads/Guide_Visual_Site_PayMaroc_G5_EN.pdf
node tools/guide/pdf.js /tmp/pdf_en/short.html downloads/Guide_Visual_Site_PayMaroc_G5_Short_EN.pdf
