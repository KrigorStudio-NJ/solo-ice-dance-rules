import sys, json, pytesseract
from PIL import Image, ImageOps
name = sys.argv[1]
im = Image.open(name + "_src.png").convert("L"); g = json.load(open(name + "_groups.json"))
out = []
for k, (x, y, w, h) in enumerate(g):
    kind = "text"
    if w <= 14 and h >= 2.2 * w: kind = "dash?" if h > 18 else "text"
    c = im.crop((x - 6, y - 6, x + w + 6, y + h + 6))
    c = ImageOps.expand(c.resize((c.width * 2, c.height * 2), Image.LANCZOS), 30, fill=255)
    t = pytesseract.image_to_string(c, config="--psm 7 -c tessedit_char_whitelist=0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ+-().%/ ").strip()
    out.append([k, t, kind, [x, y, w, h]])
json.dump(out, open(name + "_ocr.json", "w"))
for k, t, kind, b in out: print(k, repr(t), kind if kind != "text" else "", b)
