# skills (anthropics)

**What it does:** Anthropic's document skills to create, read, edit and convert Word, Excel, PowerPoint and PDF files (tracked changes/comments, formulas and recalculation, slide editing/thumbnails, PDF forms, merge/split, OCR).

| | |
|---|---|
| Source | https://github.com/anthropics/skills |
| Commit | `c82f95bc9d46711013adb11f692bcd915f559ce0` (2026-12-04) |
| License | Apache-2.0 (per-skill LICENSE.txt; relicensed from source-available on 2026-11-06) |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `docx`
- `xlsx`
- `pptx`
- `pdf`

## Notes
LICENSE.txt in docx/xlsx/pptx/pdf is now the standard Apache License 2.0 text (commit 'Move Office skills to the Apache 2.0 license (#2146)', 2026-11-06) - the earlier source-available terms no longer apply at this commit; THIRD_PARTY_NOTICES.md at repo root. Prereq: Python (python-docx/openpyxl/python-pptx/pypdf/pdfplumber etc.), LibreOffice (soffice) for conversion/recalc, Node for some docx/pptx flows, poppler/tesseract optional. scripts/office/soffice.py compiles a local LD_PRELOAD AF_UNIX socket shim with gcc for sandboxes (reviewed; local only).
