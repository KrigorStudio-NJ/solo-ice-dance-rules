import sys, numpy as np
from PIL import Image
g = np.array(Image.open(sys.argv[1] + "_src.png").convert("L"))
def runs(x0, y0, x1, y1, gap=6):
    m = g[y0:y1, x0:x1] < 150; cols = m.any(0); out = []; s = None; last = -99
    for i, c in enumerate(cols):
        if c:
            if s is None: s = i
            last = i
        elif s is not None and i - last > gap:
            out.append((s, last + 1)); s = None
    if s is not None: out.append((s, last + 1))
    res = []
    for a, b in out:
        ys = np.where(m[:, a:b].any(1))[0]; res.append((a + x0, b + x0, ys.min() + y0, ys.max() + y0 + 1))
    return res
for spec in sys.argv[2:]:
    x0, y0, x1, y1 = map(int, spec.split(","))
    print(spec, runs(x0, y0, x1, y1))
