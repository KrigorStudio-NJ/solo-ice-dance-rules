#!/usr/bin/env python3
"""Extract the USFS pattern dances (Rulebook "Pattern Dance Diagrams", pages Dance-1 … Dance-N).

Usage: python3 tools/pd_extract.py <rulebook.pdf> <season>      e.g. 2026-27

Writes
  data/pattern-dances/<season>.json   one record per dance: test level, header fields as printed
                                      (music rhythm, tempo, ISU music introduction, pattern timing,
                                      duration, skater's choice timing, pattern, test, side to start,
                                      solo test …), description paragraphs, inventor(s), first performed,
                                      and the figures (step chart pages, pattern diagrams) with their
                                      Dance-N page numbers
  assets/pd/<season>/<slug>-<kind><n>.webp (+ -800.webp)   figures rendered from the vector PDF

Nothing is retyped: every text comes from the PDF text layer, every figure is a crop of the PDF page.
build/pattern-dances/verify.py checks the published pages against the PDF text independently.
"""
import json, os, re, sys
import pymupdf  # PyMuPDF

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF, SEASON = sys.argv[1], sys.argv[2]
OUT_JSON = os.path.join(ROOT, "data", "pattern-dances", SEASON + ".json")
OUT_IMG = os.path.join(ROOT, "assets", "pd", SEASON)
os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True); os.makedirs(OUT_IMG, exist_ok=True)

# Existing krigorstudio.com page slugs (kept so that URLs and search rankings survive)
SLUG = {"DUTCH WALTZ": "dutch-waltz", "TANGO CANASTA": "canasta-tango", "RHYTHM BLUES": "rhythm-blues",
        "SWING DANCE": "swing-dance", "CHA CHA": "cha-cha", "TANGO FIESTA": "fiesta-tango",
        "HICKORY HOEDOWN": "hickory-hoedown", "WILLOW WALTZ": "willow-waltz", "TEN-FOX": "tenfox",
        "FOURTEENSTEP": "fourteenstep", "EUROPEAN WALTZ": "european-waltz", "FOXTROT": "foxtrot",
        "AMERICAN WALTZ": "american-waltz", "TANGO": "tango", "ROCKER FOXTROT": "rocker-foxtrot",
        "KILIAN": "kilian", "BLUES": "blues", "PASO DOBLE": "paso-doble", "STARLIGHT WALTZ": "starlight-waltz",
        "VIENNESE WALTZ": "viennese-waltz", "WESTMINSTER WALTZ": "westminster-waltz", "QUICKSTEP": "quickstep",
        "ARGENTINE TANGO": "argentine-tango", "AUSTRIAN WALTZ": "austrian-waltz",
        "CHA CHA CONGELADO": "cha-cha-congelado", "FINNSTEP": "finnstep", "GOLDEN WALTZ": "golden-waltz",
        "MIDNIGHT BLUES": "midnight-blues", "RAVENSBURGER WALTZ": "ravensburger-waltz", "RHUMBA": "rhumba",
        "SILVER SAMBA": "silver-samba", "TANGO ROMANTICA": "tango-romantica", "TEA-TIME FOXTROT": "teatime-foxtrot",
        "YANKEE POLKA": "yankee-polka"}
FOOT_Y = 745          # running footer ("Dance-N", "2026-27 U.S. Figure Skating Rulebook") starts below this
DPI = 300

doc = pymupdf.open(PDF)


def clean(s):
    s = s.replace("\t", " ").replace(" ", " ")
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def lines_of(page):
    out = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            txt = "".join(sp["text"] for sp in l["spans"])
            if not txt.strip() or re.fullmatch(r"\s*[xy]: [\d.]+\s*", txt):   # flipbook overlay tokens
                continue
            bold = any("Bold" in sp["font"] for sp in l["spans"] if sp["text"].strip())
            out.append({"x": l["bbox"][0], "y": l["bbox"][1], "y1": l["bbox"][3], "x1": l["bbox"][2], "t": txt, "bold": bold})
    # bullet glyphs are separate text runs set a little above their line: glue each to the line on its right
    bullets = [r for r in out if r["t"].strip() == "•"]
    for b in bullets:
        right = [r for r in out if r is not b and r["x"] > b["x"] and abs(r["y"] - b["y"]) < 5 and r["t"].strip() != "•"]
        if right:
            tgt = min(right, key=lambda r: r["x"]); tgt["t"] = "• " + tgt["t"].lstrip(); tgt["x"] = b["x"]; out.remove(b)
    out.sort(key=lambda r: (round(r["y"]), r["x"]))
    return [r for r in out if r["y"] < FOOT_Y]


def dance_no(page):
    m = re.search(r"\bDance-(\d+)\b", page.get_text())
    return int(m.group(1)) if m else None


# ---- 1. find the section and the table of contents (test level of each dance)
first = next(i for i in range(len(doc)) if re.match(r"\s*Dance-1\s", doc[i].get_text()) and "Table of Contents for Pattern Dance Diagrams" in doc[i].get_text())
level_of, cur = {}, None
for i in (first, first + 1):
    for r in lines_of(doc[i]):
        t = clean(r["t"])
        m = re.match(r"^(.+?) Pattern Dances?$", t)
        if m and "Dance-" not in t:
            cur = m.group(1); continue
        m = re.match(r"^(.+?)\.{3,}\s*Dance-(\d+)$", t)
        if m and cur and not t.startswith("DD ") and not t.startswith("Timing"):
            level_of[clean(m.group(1)).upper()] = cur

LABELS = ["MUSIC RHYTHM", "TEMPO", "ISU MUSIC INTRODUCTION", "PATTERN-TIMING", "DURATION", "SKATER’S CHOICE TIMING",
          "PATTERN", "TEST", "SIDE TO START", "SOLO TEST", "NOTE"]


def parse_header(page):
    L = lines_of(page)
    title = clean(next(r["t"] for r in L if r["bold"] and r["y"] < 70))
    # odd pages: labels end ≤ x 110, values start at x 149; even pages: labels ≤ 80, values at x 131
    VAL_X = 115   # label x0 ≤ 107, value x0 ≥ 122 (a value may start with a tab at 122)
    fields, order, pending, cur, i, last_y, notes = {}, [], "", None, 0, 0, 0
    body_start = len(L)
    for i, r in enumerate(L):
        if r["y"] < 70:
            continue
        raw = r["t"]
        lab_m = re.match(r"^\s*([A-Z][A-Z’'\- ]+?):\s*(.*)$", raw.replace("\t", " ")) if r["x"] < VAL_X else None
        if r["x"] < VAL_X and re.fullmatch(r"\s*(ISU MUSIC|SKATER’S)\s*", raw):
            pending = clean(raw) + " "; continue
        if lab_m and (pending + clean(lab_m.group(1))) in LABELS:
            cur = pending + clean(lab_m.group(1)); pending = ""
            fields[cur] = clean(lab_m.group(2)); order.append(cur); last_y = r["y"]; continue
        if r["x"] >= VAL_X and cur:
            if r["y"] - last_y > 15:          # a value block printed without its own label (e.g. a note under PATTERN)
                notes += 1; cur = "NOTE" if notes == 1 else "NOTE %d" % notes
                fields[cur] = ""; order.append(cur)
            fields[cur] = clean(fields[cur] + " " + raw); last_y = r["y"]; continue
        body_start = i; break
    return title, [(k, fields[k]) for k in order], L[body_start:]


def paragraphs(lines):
    """Join text lines into paragraphs (blank-line gap = new paragraph). A line set entirely in bold
    (section names such as "Opening Section") becomes its own paragraph, marked with a leading "§ "."""
    paras, buf, last = [], [], None
    for r in lines:
        if r["bold"] and len(clean(r["t"])) < 80:
            if buf: paras.append(clean(" ".join(buf))); buf = []
            paras.append("§ " + clean(r["t"])); last = r["y"]; continue
        if (last is not None and r["y"] - last > 17 or r["t"].lstrip().startswith("•")) and buf:
            paras.append(clean(" ".join(buf))); buf = []
        buf.append(r["t"]); last = r["y"]
    if buf:
        paras.append(clean(" ".join(buf)))
    return [p for p in paras if p]


def figure_top(page, L):
    """Top of the figure on a page (chart title line, else the first drawing); None if the page is text only."""
    # ignore the title frame of header pages (rules at y 36–72) and page-size rectangles
    dr = [d["rect"] for d in page.get_drawings() if 75 < d["rect"].y0 < FOOT_Y and d["rect"].height < 700]
    if len(dr) < 5:
        return None
    t = [r["y"] for r in L if re.search(r"(STEP CHART|PATTERN DANCE|JUDGES STAND)\s*$", clean(r["t"])) or clean(r["t"]) == "Hold"]
    top = min([min(d.y0 for d in dr)] + t)
    return top


def render(page, top, name):
    L = lines_of(page)
    # figure pages open with a framed title (rules at y≈36 and y≈72); the title goes into the HTML caption,
    # so the crop starts below the frame
    if top < 74 and any(abs(d["rect"].y0 - 72) < 3 and d["rect"].width > 400 for d in page.get_drawings()):
        top = 76
    dr = [d["rect"] for d in page.get_drawings() if d["rect"].y0 >= top - 2 and d["rect"].y1 < FOOT_Y]
    boxes = dr + [pymupdf.Rect(r["x"], r["y"], r["x1"], r["y1"]) for r in L if r["y"] >= top - 2]
    clip = pymupdf.Rect(min(b.x0 for b in boxes), min(b.y0 for b in boxes), max(b.x1 for b in boxes), max(b.y1 for b in boxes))
    clip = (clip + (-6, -6, 6, 6)) & page.rect
    pix = page.get_pixmap(dpi=DPI, clip=clip)
    from PIL import Image
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    w = min(1800, im.width); full = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) if im.width > w else im
    full.save(os.path.join(OUT_IMG, name + ".webp"), "WEBP", quality=86, method=6)
    sm = im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS)
    sm.save(os.path.join(OUT_IMG, name + "-800.webp"), "WEBP", quality=82, method=6)
    return full.width, full.height


# ---- 2. walk the dance pages
dances, cur = [], None
last = first
while last + 1 < len(doc) and re.search(r"\bDance-\d+\b", doc[last + 1].get_text()[:40] + doc[last + 1].get_text()[-80:]):
    last += 1
for i in range(first, last + 1):
    page = doc[i]; n = dance_no(page); L = lines_of(page)
    txt = page.get_text()
    if "MUSIC RHYTHM" in txt and any(r["bold"] and r["y"] < 70 for r in L):
        title, fields, rest = parse_header(page)
        cur = {"name": title.title().replace("Ten-Fox", "Ten-Fox").replace("Tea-Time", "Tea-Time"), "key": title,
               "slug": SLUG[title], "level": level_of.get(title, ""), "page": n, "pdfPage": i + 1,
               "fields": fields, "paras": [], "figures": []}
        dances.append(cur)
        cur["paras"] += paragraphs(rest)      # header pages carry no figures
        continue
    if not cur:
        continue
    top = figure_top(page, L)
    body = [r for r in L if top is None or r["y"] < top - 2]
    new = paragraphs(body)
    # a paragraph broken by the page end continues on this page
    if new and cur["paras"] and not re.search(r"[.!?:”\"]$", cur["paras"][-1]) and not new[0].startswith("§"):
        cur["paras"][-1] = cur["paras"][-1] + " " + new.pop(0)
    cur["paras"] += new
    if top is not None:
        head = " ".join(clean(r["t"]) for r in L if r["y"] >= top - 2 and r["y"] < top + 40)
        if "STEP CHART" in head or clean(next((r["t"] for r in L if r["y"] >= top - 2), "")) == "Hold" or "Hold" in head.split()[:2]:
            kind = "chart"
        else:
            kind = "diagram"
        who = "lead" if re.search(r"-LEAD\b", head) else "follow" if re.search(r"-FOLLOW\b", head) else ""
        k = sum(1 for f in cur["figures"] if f["kind"] == kind) + 1
        name = "%s-%s%d" % (cur["slug"], kind, k)
        w, h = render(page, top, name)
        cap = next((clean(r["t"]) for r in L if r["y"] >= top - 2 and re.search(r"(STEP CHART|PATTERN DANCE)\s*$", clean(r["t"]))), "")
        cur["figures"].append({"kind": kind, "who": who, "page": n, "pdfPage": i + 1, "img": name, "w": w, "h": h, "caption": cap})

# inventors / first performed out of the paragraphs
for d in dances:
    keep = []
    for p in d["paras"]:
        m = re.match(r"^(INVENTORS?|FIRST PERFORMED):\s*(.+)$", p)
        if m:
            if m.group(1).startswith("INVENTOR"):
                d["inventors"] = m.group(2); d["inventorLabel"] = m.group(1).title()     # as printed: "Inventor" or "Inventors"
            else:
                d["firstPerformed"] = m.group(2)
        else:
            keep.append(p)
    d["paras"] = keep

data = {"season": SEASON, "source": "%s U.S. Figure Skating Rulebook — Pattern Dance Diagrams" % SEASON,
        "firstPdfPage": first + 1, "lastPdfPage": last + 1, "dances": dances}
json.dump(data, open(OUT_JSON, "w"), ensure_ascii=False, indent=1)
print("dances:", len(dances), "| figures:", sum(len(d["figures"]) for d in dances), "| pages Dance-1..Dance-%s" % dance_no(doc[last]))
for d in dances:
    print("%-20s %-16s Dance-%-3s fields=%d paras=%d figs=%s" % (d["name"], d["level"], d["page"], len(d["fields"]), len(d["paras"]),
          ",".join(f["kind"][0] + (f["who"][:1] or "") + str(f["page"]) for f in d["figures"])))
