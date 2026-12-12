#!/usr/bin/env python3
"""Skating Skills (formerly Moves in the Field) — extract diagrams + texts from the official U.S. Figure Skating rulebook PDF.

Usage:  python3 tools/ss_extract.py <rulebook.pdf> <season e.g. 2026-27> [--first-ss-pdf-page N]
Writes: data/skating-skills/<season>.json      (every SS diagram page: level header, title, paragraphs, focus, SS page, PDF page)
        assets/ss/<season>/ssNN.webp + ssNN-640.webp  (diagram crops: full ~1380 px wide and 640 px)
Needs:  poppler-utils (pdftotext, pdftoppm), Pillow, numpy.
How it finds things: the "Table of Contents for Skating Skills Diagrams" gives SS-1; diagram pages follow (SS-3…).
Each diagram page = header box ("Standard Bronze 3 and Skate United Bronze 3"), title, description, "Focus: …" line(s),
then the rink drawing — a light-grey rounded field (#DCDDDF) that the crop is cut to (pages with two rinks are kept whole).
Element lists per test (incl. moves with no diagram) come from rules 5101–5124 — see the build step, not this file."""
import json, os, re, subprocess, sys
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def page_text(pdf, p, layout=False):
    a = ["pdftotext"] + (["-layout"] if layout else []) + ["-f", str(p), "-l", str(p), pdf, "-"]
    return subprocess.run(a, capture_output=True, text=True).stdout


def find_ss1(pdf, npages):
    for p in range(1, npages + 1):
        t = page_text(pdf, p)
        if "Table of Contents for Skating Skills Diagrams" in t:
            return p  # this page is SS-1
    raise SystemExit("SS table of contents not found")


def parse_page(t):
    L = [l.strip() for l in t.split("\n") if l.strip()]
    L = [l for l in L if not re.match(r"^(SS-\d+|\d{4}-\d{2} U\.S\. Figure Skating Rulebook|x: [\d.]+|[A-Z]+ [\d.]+)$", l)]
    hdr, title = L[0], L[1]
    paras, foci, i, prev = [[]], [], 2, 99
    while i < len(L):
        l = L[i]
        m = re.match(r"^(?:(Forward|Backward) )?[Ff]ocus:\s*(.*)$", l)
        if m:
            val = m.group(2).strip()
            if not val and i + 1 < len(L):
                i += 1; val = re.sub(r"\d", "", L[i]).strip()
            val = re.sub(r"([a-z])and ", r"\1 and ", val)
            foci.append(((m.group(1) + ": ") if m.group(1) else "") + val); i += 1; continue
        if foci: break
        if l == "OR": paras += [["OR"], []]; prev = 99; i += 1; continue
        if l.startswith("•"): paras += [[l], []]; prev = 99; i += 1; continue
        if len(l) >= 55 or (prev >= 55 and (l.endswith(".") or l.endswith(")"))):
            paras[-1].append(l); prev = len(l); i += 1; continue
        break
    return hdr, title, [" ".join(x) for x in paras if x], foci


def crop_rinks(png):
    im = Image.open(png).convert("RGB"); a = np.asarray(im).astype(np.int16); h, w, _ = a.shape
    g = (abs(a[:, :, 0] - 220) < 8) & (abs(a[:, :, 1] - 221) < 8) & (abs(a[:, :, 2] - 223) < 8); g[int(h * .95):] = False
    rows = np.where(g.sum(1) > w * .1)[0]; y0, y1 = rows.min(), rows.max()
    cols = np.where(g[y0:y1 + 1].sum(0) > (y1 - y0) * .1)[0]; x0, x1 = cols.min(), cols.max()
    pad = 10
    return im.crop((max(0, x0 - pad), max(0, y0 - pad), min(w, x1 + pad + 1), min(h, y1 + pad + 1)))


def main():
    pdf, season = sys.argv[1], sys.argv[2]
    npages = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    ss1 = find_ss1(pdf, npages)
    first_page_text = page_text(pdf, 1)
    out, img_dir = [], os.path.join(ROOT, "assets", "ss", season)
    os.makedirs(img_dir, exist_ok=True)
    tmp = "/tmp/ss_extract"; os.makedirs(tmp, exist_ok=True)
    ss = 3
    while True:
        p = ss1 + ss - 1
        if p > npages: break
        t = page_text(pdf, p)
        if not re.search(r"\bSS-%d\b" % ss, t): break
        hdr, title, paras, foci = parse_page(t)
        subprocess.run(["pdftoppm", "-r", "400", "-png", "-singlefile", "-f", str(p), "-l", str(p), pdf, f"{tmp}/p"], check=True)
        c = crop_rinks(f"{tmp}/p.png")
        name = "ss%02d" % ss
        c.save(os.path.join(img_dir, name + ".webp"), "WEBP", quality=82, method=6)
        c.resize((640, round(c.height * 640 / c.width)), Image.LANCZOS).save(os.path.join(img_dir, name + "-640.webp"), "WEBP", quality=80, method=6)
        out.append({"ss": ss, "pdfPage": p, "header": hdr, "title": title, "paras": paras, "focus": foci,
                    "img": name, "w": c.width, "h": c.height})
        print(ss, hdr, "|", title)
        ss += 1
    meta = {"season": season, "source": "The %s Official U.S. Figure Skating Rulebook" % season,
            "publishedLine": next((l.strip() for l in first_page_text.split("\n") if l.strip().startswith("Published")), ""),
            "ss1PdfPage": ss1, "pages": out}
    with open(os.path.join(ROOT, "data", "skating-skills", season + ".json"), "w") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
