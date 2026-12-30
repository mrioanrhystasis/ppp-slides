# Planets, Pulls & Power · slide deck source

Teacher slide decks for the Grade 5 Science unit (TASIS Portugal). The published decks are Lesson-N.html in the repository root; this folder holds what builds them.

- frame2.py: slide framework (layout, CSS themes, interactive helpers, keyboard, timers, auto-fit)
- diagrams.py: hand-built SVG diagrams and icons
- L1v2.py, L2v2.py: lesson content; run `python3 L1v2.py` to rebuild out/…html
- L1.txt, L2.txt: booklet text used for verbatim readings
- *.png: booklet images used by Lesson 1
- audit.py, shot.py, grid.py, ftest.py, dprev.py: QA scripts (need Playwright + Pillow)

Rebuild: put these files in one folder with src/ (the .txt files) and media/word/media/ (the .png files), then `python3 L1v2.py`.
