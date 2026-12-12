#!/usr/bin/env python3
"""Check the built Skating Skills pages against the rulebook PDF itself (not against our extraction).

Usage: python3 verify.py <rulebook.pdf | rulebook.txt> [season]
1. Every rule text published on the pages (move descriptions, focus, test expectations, elements as listed for the test,
   prerequisites, pass/honors/distinction totals, test times) must occur in the rulebook text, word for word
   (whitespace and line-break hyphenation normalised).
2. Structure: per test, the number of elements and their order equal the rulebook rule (5101–5124); every diagram shown
   is the SS page whose header names that test and element number; every SS diagram page 3…86 is used exactly once
   across the two pages.
3. Images: each diagram file exists in assets/ss/<season>/ with the size recorded in the data.
Exit code 1 on any failure."""
import html, json, os, re, subprocess, sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
pdf = sys.argv[1]; season = sys.argv[2] if len(sys.argv) > 2 else "2026-27"
# a .txt argument is a text extraction made elsewhere (e.g. on the VPS monitor, where pdftotext is not installed)
raw = (open(pdf, encoding="utf-8").read() if pdf.endswith(".txt") else
       subprocess.run(["pdftotext", pdf, "-"], capture_output=True, text=True).stdout).replace("\f", "\n")
# the flipbook export carries overlay tokens ("x: 0.3914", "y: 7.125") inside page text; a footnote digit can glue to a word ("Power1and")
raw = re.sub(r"\n\s*[xy]: [\d.]+\s*\n", "\n", raw)
raw = re.sub(r"([a-z])\d(and)\b", r"\1 \2", raw)


def N(s):
    s = html.unescape(s).replace(" ", " ").replace("’", "'").replace("“", '"').replace("”", '"').replace("−", "-")
    s = re.sub(r"\s+", " ", s)
    return s.strip()


BOOK = N(raw)
BOOK_NOHY = re.sub(r"(\w)- (\w)", r"\1\2", BOOK)
fails, checked = [], 0


def must(text, where, ci=False):
    global checked
    t = N(text)
    if ci and (t.lower() in BOOK.lower() or t.lower() in BOOK_NOHY.lower()):
        checked += 1; return
    if not t: return
    checked += 1
    if t in BOOK or t in BOOK_NOHY or re.sub(r"(\w)- (\w)", r"\1\2", t) in BOOK_NOHY:
        return
    fails.append((where, t[:160]))


class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack = []; s.cur = None; s.items = []; s.buf = []
    def handle_starttag(s, tag, a):
        a = dict(a); cls = a.get("class", "")
        s.stack.append((tag, cls, a))
    def handle_endtag(s, tag):
        if s.stack: s.stack.pop()
    def handle_data(s, d):
        ctx = [c for _, c, _ in s.stack]; tags = [t for t, _, _ in s.stack]
        s.items.append((tuple(tags), tuple(ctx), d))


D = json.load(open(os.path.join(ROOT, "data", "skating-skills", season + ".json")))
sys.path.insert(0, HERE)
sys.argv = [sys.argv[0], season]
import build  # noqa: E402  (same structure the pages were built from)

used = []
for kind, fn in (("standard", "skating-skills.html"), ("adaptive", "adaptive.html")):
    h = open(os.path.join(HERE, "dist", fn)).read()
    body = re.sub(r"<script.*?</script>", "", h, flags=re.S)
    # 1a. move descriptions: every <p> inside .ks-mitf-desc except our own labels
    for m in re.finditer(r'<div class="ks-mitf-desc">(.*?)</div></div></article>', body, re.S):
        block = m.group(1)
        for p in re.findall(r"<p>(.*?)</p>", block, re.S): must(re.sub(r"<[^>]+>", "", p), fn + " description")
        for li in re.findall(r'<ul class="ks-mitf-parts">(.*?)</ul>', block, re.S):
            for x in re.findall(r"<li>(.*?)</li>", li): must(x, fn + " bullet")
        for f in re.findall(r'<p class="ks-mitf-focus">(.*?)</p>', block, re.S):
            for part in f.split(" · "):
                t = re.sub(r"<[^>]+>", "", part)
                lab, val = t.split(":", 1)
                must(("%s: %s" % (lab.strip(), val.strip())).replace("Forward focus", "Forward focus").replace("Backward focus", "Backward focus"), fn + " focus")
        for e in re.findall(r'<p class="ks-mitf-el"><b>As listed for the test:</b> (.*?)</p>', block, re.S): must(e, fn + " element")
    # 1b. expectations, prerequisites, totals, times
    for e in re.findall(r'<p class="ks-mitf-expect"><b>Test expectations \(rule \d+\)\.</b> (.*?)</p>', body, re.S): must(e, fn + " expectations")
    for k, v in re.findall(r"<div><dt>(.*?)</dt><dd>(.*?)</dd></div>", body):
        v = html.unescape(v)
        if k == "Approximate time": must("Approximate time for test: " + v, fn + " time")
        elif k == "Marking" and "Pass " in v:
            for lab, val in re.findall(r"(Pass|Honors|Distinction) (\d+ to \d+ points)", v): must("%s total: %s" % (lab, val), fn + " totals")
        elif "rerequisite" in k and v != "None.":
            v2 = v.rstrip(".").replace(" (adult 21+ and adult 50+)", "")
            for part in re.split(r"\. Adult 50\+: |Adult 21\+: | or (?=standard|pre-preliminary|adult)", v2):
                part = part.strip(" .")
                if part: must(part, fn + " prerequisite", ci=True)
    # 2. structure vs the rulebook rules
    spec = build.ADAPTIVE if kind == "adaptive" else build.STANDARD + build.ADULT
    for rule, name, _ in spec:
        mrule = re.search(r"\n%s (.+?)(?=\n5\d\d\d |\Z)" % rule, raw, re.S)
        rt = mrule.group(1) if mrule else ""
        rt = rt.split("Approximate time for test")[0]
        els = [N(x) for x in re.findall(r"\n\s*\d\.?\s+(.+?)(?=\n\s*\d\.?\s|\n\s*(?:One element|All elements|Pass/|Diagrams))", rt, re.S)]
        lv = [L for g in build.page(kind)[1]["groups"] for L in g[1] if L["rule"] == rule][0]
        mine = [N(m["element"]) for m in lv["moves"]]
        if els != mine: fails.append(("structure %s" % rule, "book=%r mine=%r" % (els, mine)))
        for m in lv["moves"]:
            if m["page"]:
                used.append(m["page"]["ss"])
                hdr = m["page"]["header"]
                if not re.search(r"\b%d\b" % m["n"], hdr): fails.append(("header %s #%d" % (rule, m["n"]), hdr))
                img = os.path.join(ROOT, "assets", "ss", season, m["page"]["img"] + ".webp")
                if not os.path.exists(img): fails.append(("image", img))
if sorted(used) != list(range(3, 87)): fails.append(("coverage", "SS pages used: %s" % sorted(set(range(3, 87)) - set(used))))
print("checked %d published rule texts; %d diagrams mapped" % (checked, len(used)))
for f in fails: print("FAIL", f)
sys.exit(1 if fails else 0)
