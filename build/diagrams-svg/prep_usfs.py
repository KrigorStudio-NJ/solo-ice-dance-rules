#!/usr/bin/env python3
"""USFS Solo Dance Handbook V2 diagrams (raster ~900 px, grey rink, white axes):
3x Lanczos upscale -> <name>_src.png, then label groups + overview + contact sheet as prep.py.
Run in build/diagrams-svg/usfs: python3 ../prep_usfs.py <name>"""
import sys, json, cv2, numpy as np
from PIL import Image, ImageDraw
import os
name = sys.argv[1]; S = int(os.environ.get("S", "3"))
im = Image.open(name + "_v2.png").convert("L"); im = im.resize((im.width * S, im.height * S), Image.LANCZOS); im.save(name + "_src.png")
g = np.array(im); bw = (g < 150).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(bw, 8)
boxes = [list(map(int, st[i][:4])) for i in range(1, n) if 10 <= st[i][3] <= 48 and st[i][2] <= 60 and st[i][4] >= 12]
groups = []
for b in sorted(boxes, key=lambda b: b[0]):
    for gr in groups:
        X, Y, W, H = gr
        if b[0] - (X + W) < 20 and b[0] >= X - 5 and min(Y + H, b[1] + b[3]) - max(Y, b[1]) > min(H, b[3]) * 0.4:
            nx, ny = min(X, b[0]), min(Y, b[1]); gr[:] = [nx, ny, max(X + W, b[0] + b[2]) - nx, max(Y + H, b[1] + b[3]) - ny]; break
    else:
        groups.append(list(b))
groups.sort(key=lambda b: (b[1], b[0]))
json.dump(groups, open(name + "_groups.json", "w"))
ov = im.convert("RGB"); d = ImageDraw.Draw(ov)
for k, (x, y, w, h) in enumerate(groups):
    d.rectangle([x - 3, y - 3, x + w + 3, y + h + 3], outline=(220, 0, 0), width=2); d.text((x + w + 5, y - 10), str(k), fill=(0, 0, 255))
ov.resize((ov.width * 2 // 3, ov.height * 2 // 3)).save("/tmp/%s_groups.png" % name)
print(name, im.size, "groups", len(groups))
