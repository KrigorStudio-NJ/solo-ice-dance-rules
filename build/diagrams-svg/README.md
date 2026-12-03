# Pattern-dance diagrams redrawn 1:1 as SVG

Source: official ISU PDF (Requirements v4.1), image bbox rendered at 8x (`<name>_src.png`).

1. Labels: glyphs separated from lines by connected components; every label's text is
   verified by hand against the PDF and stored in `<name>_labels.json` (text + box in 8x px;
   options: `erase`/`erasebox` when a glyph touches a line, `codex`/`x1` to fix the code run).
2. `python3 build_svg.py <name>` — geometry = potrace of the image without labels
   (black lines + grey axes as separate layers), labels = real `<text>` placed on the
   original glyph boxes with `textLength`, so size and position match in any font.
3. Check in a browser engine (librsvg ignores textLength):
   `python3 shot.py $PWD/<name>.svg out.png <w/4> <h/4> 4` and overlay with the source.

Status (3 Dec 2026): all 8 diagrams of Requirements v4.1 Appendix A redrawn and checked
(p26 Willow Waltz, p27 Tango Fiesta, p28 Foxtrot, p29 American Waltz, p30 Paso Doble A+B,
p31 Blues, p32 Westminster Waltz, p33 Golden Waltz). Output: assets/diagrams/pNN.svg.
Per diagram: `python3 prep.py NN` (render + groups + sheets), `python3 ocr_groups.py pNN`,
write spec_pNN.py (verified text; KEEP/MERGE/EXTRA), `python3 mk.py pNN`, `python3 build_svg.py pNN`,
`python3 check.py pNN` (Chromium overlay). Thin beat marks that cannot be told from line
ticks stay in the traced geometry (identical look).
