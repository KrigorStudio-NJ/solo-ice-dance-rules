#!/usr/bin/env python3
"""Audit: published pages (as served by krigorstudio.com) vs the official PDFs of their own discipline.

Usage: python3 tools/audit_site_vs_pdf.py --label ISU-SOLO --pdf <url|path> [--pdf ...] --page /path [--page ...]
       (or --pages-from-sitemap '^/solo-ice-dance-rules')
Independent of our build data: it reads the live HTML, drops our own furniture (breadcrumbs, badges, bridges,
studio notes, FAQ, disclaimers, CTA, search, translation switch) and compares with the PDF text:
  1. numbers — every number token on the page (12, 0.5, 3:30, 90%, 2:50) must occur in the PDFs;
  2. words — words on the page that never occur in the PDFs (typos, inventions, other-discipline vocabulary).
Prints a per-page report. Network: retries + timeouts, 2 s pause between site requests (Squarespace rate limit).
"""
import argparse, hashlib, html, os, re, sys, time, urllib.request
from html.parser import HTMLParser
from collections import Counter

sys.path.insert(0, "/opt/rulebook-monitor/lib")
UA = "Mozilla/5.0 (KrigorStudio audit)"
CACHE = os.environ.get("AUDIT_CACHE", "/opt/rulebook-monitor/cache/audit")
os.makedirs(CACHE, exist_ok=True)
SKIP_CLASS = re.compile(r"ks-rules-crumbs|ks-src|ks-bridge|note--studio|ks-note-studio|ks-studio|ks-rules-disclaimer|ks-mitf-faq|ks-faq|faq|"
                        r"ks-rules-search|ks-search|ks-lang|ks-i18n|ks-headmeta|ks-rules-cta|coaching|ks-xlink|ks-rules-pager|ks-pager|"
                        r"ks-stamp|ks-verified|ks-rules-foot|ks-report|sqs-block-button|ks-rules-toc|ks-toc")


def get(url, binary=False, tries=4):
    last = None
    for a in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=90) as r:
                b = r.read(); return b if binary else b.decode("utf-8", "replace")
        except Exception as e:
            last = e; time.sleep(5 * (a + 1))
    raise RuntimeError("%s: %s" % (url, last))


class Text(HTMLParser):
    def __init__(self):
        super().__init__(); self.out = []; self.stack = []; self.skip = 0; self.inmain = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs); cls = a.get("class") or ""
        if tag in ("br", "img", "hr", "meta", "link", "input"): return
        sk = tag in ("script", "style", "noscript", "nav", "button", "details", "summary") or bool(SKIP_CLASS.search(cls))
        self.stack.append((tag, sk));
        if sk: self.skip += 1
        if "Main-content" in cls: self.inmain += 1
    def handle_endtag(self, tag):
        while self.stack:
            t, sk = self.stack.pop()
            if sk: self.skip -= 1
            if t == tag: break
    def handle_data(self, d):
        if not self.skip: self.out.append(d)


def page_text(path):
    h = get("https://www.krigorstudio.com" + path)
    i = h.find('class="Main-content'); j = h.find("<footer", i)
    if j < 0: j = h.find('class="Footer', i)
    body = h[i:j] if i >= 0 and j > i else h
    body = re.sub(r'(?s)<div[^>]*class="[^"]*sqs-block-html[^"]*"[^>]*>\s*<div[^>]*>\s*<div[^>]*>\s*<p[^>]*>\s*Our sponsor.*?</div>', " ", body)
    p = Text(); p.feed(body)
    return re.sub(r"\s+", " ", html.unescape(" ".join(p.out)))


def N(s):
    s = s.replace(" ", " ").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace("–", "-").replace("—", "-").replace("−", "-")
    return s


NUM = re.compile(r"(?<![\w.])(\d+(?:[.,:]\d+)*%?)(?![\w])")
WORD = re.compile(r"[a-z][a-z'-]{2,}")


def pdf_text(src):
    if src.startswith("http"):
        fn = os.path.join(CACHE, hashlib.sha1(src.encode()).hexdigest()[:12] + ".pdf")
        if not os.path.exists(fn):
            open(fn, "wb").write(get(src, binary=True))
        src = fn
    import pymupdf
    out = []
    for i, pg in enumerate(pymupdf.open(src)):
        t = pg.get_text()
        if os.environ.get("AUDIT_OCR") and len(t.strip()) < 600 and pg.get_images():
            # tables and diagrams set as pictures: read them with OCR (cached per page)
            cf = src + ".ocr%d.txt" % (i + 1)
            if not os.path.exists(cf):
                sys.path.insert(0, "/opt/rulebook-monitor/lib-ocr")
                from rapidocr_onnxruntime import RapidOCR
                global _OCR
                _OCR = globals().get("_OCR") or RapidOCR()
                png = pg.get_pixmap(dpi=300).tobytes("png")
                res, _ = _OCR(png)
                open(cf, "w").write("\n".join(r[1] for r in (res or [])))
            t += "\n" + open(cf).read()
        out.append(t)
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--label"); ap.add_argument("--pdf", action="append", default=[])
    ap.add_argument("--page", action="append", default=[]); ap.add_argument("--pages-from-sitemap")
    a = ap.parse_args()
    book = N("\n".join(pdf_text(p) for p in a.pdf))
    bnums = set(x.rstrip("%").lstrip("0") or "0" for x in NUM.findall(book))
    bnums |= set(NUM.findall(book))
    bwords = set(WORD.findall(book.lower()))
    pages = list(a.page)
    if a.pages_from_sitemap:
        sm = get("https://www.krigorstudio.com/sitemap.xml")
        pages += [re.sub(r"^https?://[^/]+", "", u) for u in re.findall(r"<loc>([^<]+)</loc>", sm) if re.search(a.pages_from_sitemap, re.sub(r"^https?://[^/]+", "", u))]
    tot = Counter()
    print("== %s: %d PDF(s), %d pages" % (a.label, len(a.pdf), len(pages)))
    for path in pages:
        time.sleep(2)
        try: t = N(page_text(path))
        except Exception as e: print("ERR", path, e); continue
        nums = [(m.group(1), t[max(0, m.start() - 45):m.end() + 25]) for m in NUM.finditer(t)]
        bad = [(n, c) for n, c in nums if n not in bnums and (n.rstrip("%").lstrip("0") or "0") not in bnums]
        words = Counter(WORD.findall(t.lower()))
        extra = {w: c for w, c in words.items() if w not in bwords}
        tot["pages"] += 1; tot["nums"] += len(nums); tot["badnums"] += len(bad)
        print("\n-- %s | %d numbers, %d not in PDF | %d words not in PDF" % (path, len(nums), len(bad), len(extra)))
        seen = set()
        for n, c in bad:
            if (n, c[:30]) in seen: continue
            seen.add((n, c[:30])); print("   NUM %-8s …%s…" % (n, c.replace("\n", " ")))
        if extra: print("   WORDS:", ", ".join("%s×%d" % kv for kv in sorted(extra.items(), key=lambda x: -x[1])[:40]))
    print("\nTOTAL", dict(tot))


if __name__ == "__main__":
    main()
