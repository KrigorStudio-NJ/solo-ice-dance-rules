#!/usr/bin/env python3
"""Prepare a diagram for 1:1 SVG redraw: 8x render of the PDF image bbox (page text removed),
label groups, an overview with group numbers and a contact sheet of label crops for manual checking."""
import sys, json
import pymupdf as fitz, cv2, numpy as np
from PIL import Image, ImageDraw
BB = {26: [164,107,433,511], 27: [176,11,449,464], 28: [148,105,448,498], 29: [154,73,443,433],
      30: [54,62,523,426], 31: [144,98,453,503], 32: [173,63,424,364], 33: [150,63,446,458]}
p = int(sys.argv[1]); name = "p%d" % p
doc = fitz.open("/home/claude/req/src/req-v4.1.pdf"); pg = doc[p - 1]; r = fitz.Rect(*BB[p])
pg.add_redact_annot(r); pg.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
pix = pg.get_pixmap(matrix=fitz.Matrix(8, 8), clip=r, alpha=False)
im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples).convert("L")
# trim white margins (keep 40px)
a = np.array(im); ys, xs = np.where(a < 200)
box = (max(0, xs.min() - 40), max(0, ys.min() - 40), min(a.shape[1], xs.max() + 40), min(a.shape[0], ys.max() + 40))
im = im.crop(box); im.save(name + "_src.png")
g = np.array(im); bw = (g < 150).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(bw, 8)
boxes = [list(map(int, st[i][:4])) for i in range(1, n) if 10 <= st[i][3] <= 48 and st[i][2] <= 60 and st[i][4] >= 12]
groups = []
for b in sorted(boxes, key=lambda b: b[0]):
    for gr in groups:
        X, Y, W, H = gr
        if b[0] - (X + W) < 24 and b[0] >= X - 5 and min(Y + H, b[1] + b[3]) - max(Y, b[1]) > min(H, b[3]) * 0.4:
            nx, ny = min(X, b[0]), min(Y, b[1]); gr[:] = [nx, ny, max(X + W, b[0] + b[2]) - nx, max(Y + H, b[1] + b[3]) - ny]; break
    else:
        groups.append(list(b))
groups.sort(key=lambda b: (b[1], b[0]))
json.dump(groups, open(name + "_groups.json", "w"))
ov = im.convert("RGB"); d = ImageDraw.Draw(ov)
for k, (x, y, w, h) in enumerate(groups):
    d.rectangle([x - 3, y - 3, x + w + 3, y + h + 3], outline=(220, 0, 0), width=3); d.text((x + w + 6, y - 12), str(k), fill=(0, 0, 255))
ov.resize((ov.width // 2, ov.height // 2)).save("/tmp/%s_groups.png" % name)
tiles = []
rgb = im.convert("RGB")
for k, (x, y, w, h) in enumerate(groups):
    c = rgb.crop((x - 40, y - 12, x + w + 40, y + h + 12)); s = 56 / c.height; c = c.resize((max(1, int(c.width * s)), 56))
    t = Image.new("RGB", (c.width + 34, 60), "white"); t.paste(c, (34, 2)); ImageDraw.Draw(t).text((2, 22), str(k), fill=(220, 0, 0)); tiles.append(t)
W = 1500; x = y = 0; sheet = Image.new("RGB", (W, 4000), "#ddd")
for t in tiles:
    if x + t.width > W: x = 0; y += 62
    sheet.paste(t, (x, y)); x += t.width + 6
sheet.crop((0, 0, W, y + 62)).save("/tmp/%s_sheet.png" % name)
print(name, im.size, "groups", len(groups))
