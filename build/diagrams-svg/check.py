import sys, subprocess, numpy as np
from PIL import Image, ImageDraw
name = sys.argv[1]
a = Image.open(name + "_src.png").convert("RGB"); W, H = a.size
subprocess.run(["python3", "shot.py", "/home/claude/svg/%s.svg" % name, "/tmp/%s_chrome.png" % name, str(W // 4), str(H // 4), "4"], check=True)
b = Image.open("/tmp/%s_chrome.png" % name).convert("RGB").resize((W, H))
A = np.array(a.convert("L")) < 150; B = np.array(b.convert("L")) < 150
o = np.full(A.shape + (3,), 255, np.uint8); o[A & B] = (40, 40, 40); o[A & ~B] = (230, 40, 40); o[B & ~A] = (40, 90, 230)
Image.fromarray(o).resize((W // 2, H // 2)).save("/tmp/%s_overlay.png" % name)
print(name, "overlap of original ink: %.1f%%" % ((A & B).sum() / A.sum() * 100))
s = Image.new("RGB", (W + 30, H // 2 + 60), "white"); s.paste(a.resize((W // 2, H // 2)), (0, 60)); s.paste(b.resize((W // 2, H // 2)), (W // 2 + 30, 60))
d = ImageDraw.Draw(s); d.text((10, 20), "Official ISU PDF (v4.1) - raster", fill=(0, 0, 0)); d.text((W // 2 + 40, 20), "Krigor Studio SVG - redrawn 1:1", fill=(0, 0, 0))
s.save(name + "_compare.png")
