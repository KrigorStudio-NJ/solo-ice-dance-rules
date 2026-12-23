#!/usr/bin/env python3
"""USFS Solo Dance Handbook V2 pattern diagram -> SVG (run in usfs/: python3 ../build_usfs.py <name> "<title>").
Three traced layers from the 3x upscale of the official raster: rink (grey), white (axes, beat circles),
ink (lines, labels, © ISU). Text is kept as traced shapes so every label is exactly where the Handbook has it;
the step names are given as real text in the page's step table and in <desc>."""
import sys, re, subprocess, html, json, cv2, numpy as np
from PIL import Image
name, title = sys.argv[1], sys.argv[2]
desc = sys.argv[3] if len(sys.argv) > 3 else ""
g = np.array(Image.open(name + "_src.png").convert("L")); H, W = g.shape
grey = ((g > 195) & (g < 238)).astype(np.uint8)
rink = cv2.morphologyEx(grey, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
ff = rink.copy(); m = np.zeros((H + 2, W + 2), np.uint8); cv2.floodFill(ff, m, (0, 0), 1)
rink = rink | (1 - ff)                       # fill holes
n, lab, st, _ = cv2.connectedComponentsWithStats(rink, 8)
big = [i for i in range(1, n) if st[i][4] > 2000]
rink = np.isin(lab, big).astype(np.uint8)
white = ((g > 240) & (cv2.erode(rink, np.ones((5, 5), np.uint8)) == 1)).astype(np.uint8)
rgb = np.array(Image.open(name + "_v2.png").convert("RGB").resize((W, H), Image.LANCZOS)).astype(int)
red = ((rgb[..., 0] > 150) & (rgb[..., 1] < 110) & (rgb[..., 2] < 110)).astype(np.uint8)   # red highlights (e.g. p. 59)
ink = ((g < 128) & (red == 0)).astype(np.uint8)
def trace(mask, fill, tag, alpha="1.0"):
    Image.fromarray(255 - mask * 255).convert("1").save("/tmp/%s_%s.pbm" % (name, tag))
    subprocess.run(["potrace", "/tmp/%s_%s.pbm" % (name, tag), "-s", "-o", "/tmp/%s_%s.svg" % (name, tag), "--turdsize", "4", "--alphamax", alpha, "--opttolerance", "0.25"], check=True)
    s = open("/tmp/%s_%s.svg" % (name, tag)).read()
    return re.sub(r'fill="#000000"', 'fill="%s"' % fill, s[s.index("<g "):s.rindex("</g>") + 4])
if grey.mean() < 0.05:   # white-background diagram (no grey rink): one ink layer + thin grey axis/dash lines
    S_ = int(__import__("os").environ.get("S", "3"))
    m = ((g < 185) & (red == 0)).astype(np.uint8)      # low-res small labels are light: use a lighter threshold
    n2, lab2, st2, _ = cv2.connectedComponentsWithStats(m, 8)
    sums = np.bincount(lab2.ravel(), weights=g.ravel().astype(float), minlength=n2); mean = sums / np.maximum(st2[:, 4], 1)
    axis_ids = [k for k in range(1, n2) if max(st2[k][2], st2[k][3]) >= 8 * S_ and min(st2[k][2], st2[k][3]) <= 3 * S_ and mean[k] > 115]
    axes = np.isin(lab2, axis_ids).astype(np.uint8)
    ink = (m & (1 - axes)).astype(np.uint8)
    body = trace(axes, "#8C8C8C", "axes", "1.0") + trace(ink, "#231F20", "ink", "1.0") + (trace(red, "#E3262F", "red", "1.0") if red.sum() > 50 else "")
else:
  body = trace(rink, "#DEDEDE", "rink", "1.2") + trace(white, "#FFFFFF", "white", "0.8") + trace(ink, "#231F20", "ink", "1.0") + (trace(red, "#E3262F", "red", "1.0") if red.sum() > 50 else "")
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-labelledby="t d">'
       '<title id="t">%s</title><desc id="d">%s</desc><rect width="100%%" height="100%%" fill="#fff"/>%s</svg>'
       % (W, H, W // int(__import__("os").environ.get("S", "3")), H // int(__import__("os").environ.get("S", "3")), html.escape(title), html.escape(desc), body))
svg = re.sub(r"(\d+\.\d)\d+", r"\1", svg).replace('pt"', '"')
open(name + ".svg", "w").write(svg)
print(name + ".svg", len(svg) // 1024, "KB")
