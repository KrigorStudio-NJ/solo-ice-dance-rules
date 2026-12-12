"""Check the built page against the official PDF, independently of the JSON.

For every table row of dist/body.html the script takes the dance name and all numbers it shows and checks them
against that dance's row in the PDF (read with PyMuPDF word coordinates: one row = words on the same line, and the
extra "fewer sequences" rows are paired by their y position).
Usage: python3 verify.py <chart.pdf> [body.html]
"""
import html
import os
import re
import sys

import pymupdf

PDF = sys.argv[1]
BODY = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), "dist", "body.html")


def pdf_rows():
    rows = {}
    for page in pymupdf.open(PDF):
        words = page.get_text("words")
        names = {}
        for w in words:  # dance names: capitals left of x=190, below the header
            if w[0] < 190 and w[1] > 120 and re.fullmatch(r"[A-Z][A-Z\-\.\(\)]*", w[4]):
                names.setdefault(round(w[1]), []).append(w)
        heads = sorted((y, " ".join(x[4] for x in sorted(ws))) for y, ws in names.items())
        for i, (y, nm) in enumerate(heads):
            y_next = heads[i + 1][0] if i + 1 < len(heads) else 10 ** 6
            cells = [w for w in words if w[0] >= 190 and y - 8 <= w[1] < y_next - 8 and w[1] < 560]
            first = sorted([w for w in cells if abs(w[1] - y) <= 8], key=lambda w: w[0])
            extra = sorted([w for w in cells if w[1] - y > 8], key=lambda w: (w[1], w[0]))
            rows[nm] = {"main": [w[4] for w in first], "extra": [w[4] for w in extra]}
    return rows


def page_rows():
    s = open(BODY, encoding="utf-8").read()
    s = s[s.find('id="sc-chart-b1"'):s.find("</table>", s.find('id="sc-chart-b1"'))]
    out = {}
    for m in re.finditer(r'<tr id="sc-[^"]+"><th scope="row">(.*?)</th>(.*?)</tr>', s):
        txt = html.unescape(re.sub(r"<[^>]+>", " ", m.group(2)))
        out[html.unescape(m.group(1)).upper()] = re.findall(r"\d+:\d\d(?:\.\d)?|\d+", txt)
    return out


def norm(v):
    return v[1:] if re.fullmatch(r"0:\d\d\.\d", v) else v  # 0:24.0 -> :24.0 (PDF prints ":24.0")


P, H = pdf_rows(), page_rows()
fails = 0
for dance, nums in H.items():
    row = P.get(dance)
    if not row:
        print("FAIL", dance, "not in PDF"); fails += 1; continue
    pdf_vals = row["main"] + row["extra"]
    # page order: sequences (1..n), beats, bpm, measures, beats/measure, min, max, then overall times (with seq counts)
    want = [norm(n) for n in nums]
    missing = [v for v in want if v not in pdf_vals]
    if missing:
        print("FAIL", dance, "page shows", missing, "| PDF row", pdf_vals); fails += 1
    elif sorted(set(pdf_vals)) != sorted(set(want)):
        print("FAIL", dance, "PDF has values the page lacks:", sorted(set(pdf_vals) - set(want))); fails += 1
print("dances on page %d, in PDF %d, FAIL %d" % (len(H), len(P), fails))
if set(P) - set(H):
    print("FAIL in PDF but not on page:", sorted(set(P) - set(H))); fails += 1
sys.exit(1 if fails else 0)
