#!/usr/bin/env python3
"""Redraw an ISU pattern-dance diagram 1:1 as SVG.

Geometry (pattern lines, rink, axes, arrows) = potrace of the official PDF raster with all
labels removed; labels = real <text> placed on the original glyph boxes, width fixed with
textLength so position and size match the original whatever font the viewer has.
Input: <name>_src.png (8x render of the PDF image bbox), <name>_labels.json (verified text).
"""
import json, re, subprocess, sys, html
import cv2, numpy as np
from PIL import Image

name = sys.argv[1]
src = np.array(Image.open(name + "_src.png").convert("L"))
H, W = src.shape
bw = (src < 150).astype(np.uint8)
geo_bw = (src < 205).astype(np.uint8)  # grey axes (~180) are geometry too
n, lab, st, _ = cv2.connectedComponentsWithStats(bw, 8)
spec = json.load(open(name + "_labels.json"))

def comps_in(box, pad=3):
    x0, y0, x1, y1 = box[0] - pad, box[1] - pad, box[0] + box[2] + pad, box[1] + box[3] + pad
    out = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if x >= x0 and y >= y0 and x + w <= x1 and y + h <= y1 and h <= 75 and w <= 90:
            out.append(i)
    return out

mask = np.zeros_like(bw)
texts = []
for L in spec["labels"]:
    box = L["box"]
    cs = comps_in(box)
    for i in cs:
        mask[lab == i] = 1
    if L.get("manual"):
        # glyphs fused with other ink (e.g. underlined): explicit runs [[text, x0, x1], ...]
        for run in L["manual"]:
            t_, a_, b_ = run[:3]
            fs_ = (run[3] if len(run) > 3 else L["cap"]) / 0.70
            texts.append((dict(L, text=t_), "manual", (a_, b_, fs_)))
        x, y, w, h = L["box"]; mask[y:y + h, x:x + w] = 1
        continue
    if not cs:
        print("WARN no glyphs for", L["text"]); continue
    xs = sorted(cs, key=lambda i: st[i][0])
    if L.get("rotate"):
        texts.append((L, None, xs)); continue
    t = L["text"]
    parts = t.split(" ", 1) if (" " in t and re.match(r"^\d+[ab]? ", t) and not L.get("plain")) else [t]
    # split glyphs at the widest horizontal gap when there are two parts (number + code)
    groups = [xs]
    if len(parts) == 2:
        k = len(parts[0])  # one glyph per character of the step number ("22", "21a")
        groups = [xs[:k], xs[k:]]
        if L.get("codex"):
            groups = [[i for i in xs if st[i][0] < L["codex"]], [i for i in xs if st[i][0] >= L["codex"]]]
    if L.get("erase"):  # glyph touches a pattern line: clear the tight label box
        x, y, w, h = box
        mask[y:y + h, x:x + w] = 1
    texts.append((L, list(zip(parts, groups)), xs))

beat_caps = []
for L, runs, xs in texts:
    if runs and runs != "manual" and re.fullmatch(r"[0-9+]+", L["text"]) and len(L["text"]) <= 3:
        beat_caps.append(max(st[i][3] for i in runs[0][1]))
BEAT = float(np.median(beat_caps)) if beat_caps else None
out = []
for L, runs, xs in texts:
    if runs == "manual" and L.get("rotate"):
        a_, b_, fs_ = xs  # a_ = bottom y, b_ = top y (text reads upwards), baseline at L["base"] (x)
        out.append('<g transform="translate(%.1f %.1f) rotate(-90)"><text x="0" y="0" font-size="%.1f" textLength="%.1f" lengthAdjust="spacingAndGlyphs">%s</text></g>'
                   % (L["base"], a_, fs_, a_ - b_, html.escape(L["text"])))
        continue
    if runs == "manual":
        a_, b_, fs_ = xs
        wt_ = ' font-weight="700"' if spec.get("numbold") and re.fullmatch(r"\d+[ab]?", L["text"]) else ""
        out.append('<text x="%.1f" y="%.1f" font-size="%.1f" textLength="%.1f" lengthAdjust="spacingAndGlyphs"%s%s>%s</text>'
                   % (a_, L["base"], fs_, b_ - a_, wt_, ' text-decoration="underline"' if L.get("underline") else "", html.escape(L["text"])))
        continue
    if runs is None:  # vertical text (JUDGES STAND), rotated -90, reads bottom -> top; one <text> per word
        words = L["text"].split()
        if L.get("rotate") == 90:
            ys = sorted(xs, key=lambda i: st[i][1])
            gaps = sorted(((st[ys[k + 1]][1] - (st[ys[k]][1] + st[ys[k]][3]), k) for k in range(len(ys) - 1)), reverse=True)[:len(words) - 1]
            cuts = sorted(k for _, k in gaps); chunks, a = [], 0
            for c in cuts: chunks.append(ys[a:c + 1]); a = c + 1
            chunks.append(ys[a:])
            x0r = min(st[i][0] for i in xs); cap = max(st[i][0] + st[i][2] for i in xs) - x0r; fs = cap / 0.70
            for word, ch in zip(words, chunks):
                yt = min(st[i][1] for i in ch); yb = max(st[i][1] + st[i][3] for i in ch)
                out.append('<g transform="translate(%.1f %.1f) rotate(90)"><text x="0" y="0" font-size="%.1f" textLength="%.1f" lengthAdjust="spacingAndGlyphs">%s</text></g>'
                           % (x0r, yt, fs, yb - yt, html.escape(word)))
            continue
        ys = sorted(xs, key=lambda i: -(st[i][1] + st[i][3]))
        gaps = sorted(((st[ys[k]][1] - (st[ys[k + 1]][1] + st[ys[k + 1]][3]), k) for k in range(len(ys) - 1)), reverse=True)[:len(words) - 1]
        cuts = sorted(k for _, k in gaps)
        chunks, a = [], 0
        for c in cuts: chunks.append(ys[a:c + 1]); a = c + 1
        chunks.append(ys[a:])
        x1 = max(st[i][0] + st[i][2] for i in xs); cap = x1 - min(st[i][0] for i in xs); fs = cap / 0.70
        for word, ch in zip(words, chunks):
            yb = max(st[i][1] + st[i][3] for i in ch); yt = min(st[i][1] for i in ch)
            out.append('<g transform="translate(%.1f %.1f) rotate(-90)"><text x="0" y="0" font-size="%.1f" textLength="%.1f" lengthAdjust="spacingAndGlyphs">%s</text></g>'
                       % (x1, yb, fs, yb - yt, html.escape(word)))
        continue
    for ri, (part, g) in enumerate(runs):
        x0 = min(st[i][0] for i in g); x1 = max(st[i][0] + st[i][2] for i in g)
        if ri == 1 and L.get("codex"): x0 = L["codex"]
        if ri == len(runs) - 1 and L.get("x1"): x1 = L["x1"]
        tops = [st[i][1] for i in g]; bots = [st[i][1] + st[i][3] for i in g]
        base = float(np.median(bots)) if len(g) > 2 else max(bots)
        hs = [st[i][3] for i in g]
        if re.fullmatch(r"[0-9]+[ab]?", part):
            cap = max(hs)
        else:  # letters: ignore brackets/descenders (taller) and dots/hyphens (shorter)
            big = sorted(h_ for h_ in hs if h_ >= 0.6 * max(hs)); cap = big[len(big) // 2]
        if BEAT and re.fullmatch(r"[0-9+]+", L["text"]) and len(L["text"]) <= 3:
            cap = BEAT
        if L.get("lower"): cap = cap / 0.72 * 0.70  # x-height-heavy words like "start"
        fs = cap / 0.70 * L.get("scale", 1)
        if L.get("base"): base = L["base"]
        if L.get("cap"): fs = L["cap"] / 0.70
        wt = ' font-weight="700"' if (spec.get("numbold") and ri == 0 and len(runs) == 2) or L.get("bold") else ""
        out.append('<text x="%.1f" y="%.1f" font-size="%.1f" textLength="%.1f" lengthAdjust="spacingAndGlyphs"%s%s>%s</text>'
                   % (x0, base, fs, x1 - x0, wt, ' text-decoration="underline"' if L.get("underline") else "", html.escape(part)))

# geometry: remove every small component (glyphs, glyph fragments) that touches a label box
gn, glab, gst, _ = cv2.connectedComponentsWithStats(geo_bw, 8)
def touches(i, pad=6):
    """small component that lies mostly (>50% of its bbox) inside a padded label box = glyph or glyph fragment"""
    x, y, w, h, _ = gst[i]
    for L in spec["labels"]:
        bx, by, bw_, bh = L["box"]
        ix = min(x + w, bx + bw_ + pad) - max(x, bx - pad); iy = min(y + h, by + bh + pad) - max(y, by - pad)
        if ix > 0 and iy > 0 and ix * iy > 0.5 * w * h:
            return True
    return False
def inside(i, pad=8):
    x, y, w, h, _ = gst[i]
    return any(x >= L["box"][0] - pad and y >= L["box"][1] - pad and x + w <= L["box"][0] + L["box"][2] + pad and y + h <= L["box"][1] + L["box"][3] + pad for L in spec["labels"])
small = [i for i in range(1, gn) if (gst[i][3] <= 50 and gst[i][2] <= 64 and touches(i)) or inside(i)]
drop = np.isin(glab, small).astype(np.uint8) | mask
for L in spec["labels"]:
    if L.get("erase"):
        x, y, w, h = L.get("erasebox") or L["box"]; drop[y - 2:y + h + 2, x - 2:x + w] = 1
keep = geo_bw & (1 - drop)
# black layer = components that contain dark pixels; grey layer = light-only components (axes)
kn, klab, kst, _ = cv2.connectedComponentsWithStats(keep, 8)
dark_ids = np.unique(klab[(keep == 1) & (src < 150)])
dark = np.isin(klab, dark_ids[dark_ids > 0]) & (src < 160)
grey = (keep == 1) & ~np.isin(klab, dark_ids[dark_ids > 0])
geo = dark.astype(np.uint8) * 255
Image.fromarray((255 - grey.astype(np.uint8) * 255)).convert("1").save(name + "_grey.pbm")
subprocess.run(["potrace", name + "_grey.pbm", "-s", "-o", name + "_grey.svg", "--turdsize", "6", "--alphamax", "1.0", "--opttolerance", "0.3"], check=True)
Image.fromarray(255 - geo).convert("1").save(name + "_geo.pbm")
subprocess.run(["potrace", name + "_geo.pbm", "-s", "-o", name + "_geo.svg", "--turdsize", "6", "--alphamax", "1.1", "--opttolerance", "0.3"], check=True)
g = open(name + "_geo.svg").read()
body = g[g.index("<g "):g.rindex("</g>") + 4]
body = re.sub(r'fill="#000000"', 'fill="currentColor"', body)
gg = open(name + "_grey.svg").read()
greybody = re.sub(r'fill="#000000"', 'fill="#B3B3B3"', gg[gg.index("<g "):gg.rindex("</g>") + 4])
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-labelledby="t">'
       '<title id="t">%s</title><desc>%s</desc>'
       '<rect width="100%%" height="100%%" fill="#fff"/>'
       '%s<g color="#231F20">%s</g>'
       '<g fill="#231F20" font-family="\'Myriad Pro\', \'Segoe UI\', \'Helvetica Neue\', Arial, sans-serif">%s</g></svg>'
       % (W, H, W // 2, H // 2, html.escape(spec["title"]), html.escape(spec["desc"]), greybody, body.replace('pt"', '"'), "".join(out)))
svg = re.sub(r"(\d+\.\d)\d+", r"\1", svg)
open(name + ".svg", "w").write(svg)
print(name + ".svg", len(svg), "bytes,", len(out), "text runs")
