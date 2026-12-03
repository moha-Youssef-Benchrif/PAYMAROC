#!/bin/sh
# Reconstruit toute la version anglaise : site (en/), classeur, livrables Word/PowerPoint/PDF, puis le site publiable.
# Prérequis : npm i acorn (variable ACORN), Playwright, LibreOffice, python-docx, python-pptx, openpyxl.
set -e
cd "$(dirname "$0")/../.."
node tools/i18n/build_en.js
python3 tools/i18n/xl_en.py
python3 tools/build_pages.py
python3 tools/i18n/deliver_en.py
python3 tools/build_pages.py
