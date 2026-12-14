#!/usr/bin/env python3
"""ISU Solo Ice Dance hub (/solo-ice-dance-rules) -> dist/hub.html (its one Code Block).

Source: source-live-2026-12-14.html — the hub's Code Block exactly as published on 14 Dec 2026
(taken from the live page, MD5 8703f9aed592bb9b186076efd75e5c1e). The hub was edited by hand before, so this build
starts from that snapshot and applies only the changes below; everything else stays byte for byte.

Change (audit v5, owner rule "all our links lead to the primary source", 14 Dec 2026):
  each chapter card that names its pages ("· pp. 3–5", "p. 24") gets a second link, next to the card, that opens
  the ISU PDF at the first page of that chapter (#page=N). The card itself still opens our page.
  Page numbers printed in both PDFs equal the PDF page index (checked with PyMuPDF on 14 Dec 2026), and every
  chapter's first page was checked against the PDF text: Levels v5.0 — 12 cards, Requirements v4.1 — 7 cards.
Usage: python3 build/isu-hub/build.py
"""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "source-live-2026-12-14.html")
OUT = os.path.join(HERE, "dist")

s = open(SRC, encoding="utf-8").read()
PDF = {
    "req": re.search(r'href="([^"]+Requirements-for-2026-27-International-Solo-Ice-Dance-V4-1[^"]+\.pdf)"', s).group(1),
    "lev": re.search(r'href="([^"]+International-Solo-Ice-Dance-Levels-Version-5[^"]+\.pdf)"', s).group(1),
}
# pages of the General Rules and Requirements v4.1; every other chapter card is Technical Rules and Level Requirements v5.0
REQ = {"competition-requirements", "novice-requirements", "junior-requirements", "senior-requirements",
       "goe-program-components", "deductions-symbols", "pattern-dance-diagrams"}
DOC = {"req": "ISU General Rules and Requirements v4.1", "lev": "ISU Technical Rules and Level Requirements v5.0"}

CSS = ("<style>.ks-rules-hub .ks-rules-card--pdf{position:relative}"
       ".ks-rules-hub .ks-rules-card--pdf>a:first-child{padding-bottom:46px}"
       ".ks-rules-hub .ks-rules-card a.ks-card-pdf{position:absolute;left:18px;bottom:10px;display:inline-block;height:auto;padding:6px 0;"
       "border:0;border-radius:0;background:none;font-size:13px;font-weight:600;color:var(--ks-rules-link);text-decoration:underline;text-underline-offset:2px}"
       ".ks-rules-hub .ks-rules-card a.ks-card-pdf:hover{background:none;border:0;color:var(--ks-rules-navy)}</style>")

n = {"req": 0, "lev": 0}


def card(m):
    href, inner = m.group(1), m.group(2)
    facts = re.search(r'class="ks-rules-card-facts">([^<]*)</span>', inner)
    pg = re.search(r'\bpp?\. (\d+)(?:–(\d+))?\s*$', facts.group(1)) if facts else None
    if not pg:
        return m.group(0)
    doc = "req" if href.rsplit("/", 1)[-1] in REQ else "lev"
    first = int(pg.group(1))
    title = html.unescape(re.search(r'card-title">([^<]*)<', inner).group(1))
    n[doc] += 1
    link = ('<a class="ks-card-pdf" href="%s#page=%d" target="_blank" rel="noopener" aria-label="%s — %s, PDF page %d">ISU PDF, p. %d ↗</a>'
            % (PDF[doc], first, html.escape(title), DOC[doc], first, first))
    return '<li class="ks-rules-card ks-rules-card--pdf"><a href="%s">%s</a>%s</li>' % (href, inner, link)


out = re.sub(r'<li class="ks-rules-card"><a href="([^"]+)">(.*?)</a></li>', card, s, flags=re.S)
assert n == {"req": 7, "lev": 12}, n
out = out.replace('<div class="ks-rules-hub ks-rules-hub--home"', CSS + '<div class="ks-rules-hub ks-rules-hub--home"', 1)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "hub.html"), "w", encoding="utf-8").write(out)
print("hub.html", len(out), "pdf links", n)
