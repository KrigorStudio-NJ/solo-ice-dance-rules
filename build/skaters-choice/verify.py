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
        foot = min([w[1] for w in words if w[4].startswith("v2.0")] or [10 ** 6])
        names = {}
        for w in words:  # dance names: left column, between the header and the footer line "v2.0, October 30, 2026"
            if w[0] < 190 and 120 < w[1] < foot and re.fullmatch(r"[A-Z(][A-Z\-\.\(\)]*", w[4]):
                names.setdefault(round(w[1]), []).append(w)
        heads = sorted((y, " ".join(x[4] for x in sorted(ws))) for y, ws in names.items())
        # each line of the table starts with a number of sequences (x 200-240); a dance owns 1-3 consecutive lines and
        # its name is printed at their vertical centre -> take, in order, the count of lines whose mean y is nearest
        lines = sorted({round(w[1]) for w in words if 200 < w[0] < 240 and 115 < w[1] < foot and re.fullmatch(r"\d", w[4])})
        k = 0
        for y, nm in heads:
            best = min((c for c in (1, 2, 3) if k + c <= len(lines)),
                       key=lambda c: abs(sum(lines[k:k + c]) / c - y))
            own, k = lines[k:k + best], k + best
            cells = sorted([w for w in words if w[0] >= 190 and own[0] - 3 <= w[1] <= own[-1] + 3
                            and re.fullmatch(r"[\d:.]+", w[4])], key=lambda w: (round(w[1]), w[0]))
            rows[nm] = {"main": [w[4] for w in cells], "extra": []}
        if k != len(lines):
            print("FAIL unassigned table lines on page", page.number + 1, lines[k:])
    return rows


def page_rows():
    """Every value cell (<td>) of the chart rows; the name comes from data-name. Row headers hold notes, not values."""
    s = open(BODY, encoding="utf-8").read()
    s = s[s.find('<tbody id="sc-rows">'):s.find("</tbody>", s.find('<tbody id="sc-rows">'))]
    out = {}
    for m in re.finditer(r'<tr id="sc-[^"]+" data-name="([^"]+)"[^>]*>(.*?)</tr>', s):
        cells = re.findall(r"<td\b[^>]*>(.*?)</td>", m.group(2))
        txt = html.unescape(" ".join(re.sub(r"<[^>]+>", " ", c) for c in cells))
        # data-* attributes feed sorting and the CSV download: they must hold the same verified values
        attrs = dict(re.findall(r'data-(seq|bpm|beats|measures|min|max-seq|max)="([^"]*)"', m.group(0)[:m.group(0).find(">") + 1]))
        txt += " " + " ".join(attrs.values())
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
