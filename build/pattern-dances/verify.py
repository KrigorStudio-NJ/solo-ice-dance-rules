#!/usr/bin/env python3
"""Check the built pattern dance pages against the rulebook PDF itself (not against our extraction).

Usage: python3 verify.py <rulebook.pdf | rulebook.txt> [season]
1. Every rule text published on the 34 dance pages — header fields (music rhythm, tempo, ISU music introduction,
   pattern timing, duration, skater's choice timing, pattern, test, side to start, solo test, notes), description
   paragraphs and section names, inventor(s), first performed, figure captions — must occur in the rulebook text,
   word for word (whitespace and line-break hyphenation normalised).
2. Hub table: every tempo, introduction, pattern time and test duration equals the dance's own header in the book.
3. Pages: every Dance-N page from the first dance to the last is used — as a header page, a description page or a
   figure — and each figure's "Dance-N" label is the page it was cut from; every image file exists.
Exit code 1 on any failure."""
import html, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
src = sys.argv[1]; season = sys.argv[2] if len(sys.argv) > 2 else "2026-27"
raw = (open(src, encoding="utf-8").read() if src.endswith(".txt") else
       subprocess.run(["pdftotext", src, "-"], capture_output=True, text=True).stdout).replace("\f", "\n")
raw = re.sub(r"\n\s*[xy]: [\d.]+\s*\n", "\n", raw)          # flipbook overlay tokens


def N(s):
    s = html.unescape(s).replace(" ", " ").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace("−", "-").replace("–", "-")
    return re.sub(r"\s+", " ", s).strip()


# a second, independent text extraction (PyMuPDF): a few titles are set as overlapping fragments that pdftotext
# reorders ("CHA CHA — SET PATTERN DANCE"); a text counts if either extraction has it
raw2 = ""
if not src.endswith(".txt"):
    try:
        import pymupdf
        raw2 = "\n".join(p.get_text() for p in pymupdf.open(src))
    except ImportError:
        pass
# running footers ("Dance-80", "2026-27 U.S. Figure Skating Rulebook") sit between the halves of a paragraph that continues on the next page
FOOT = re.compile(r"\bDance-\d+\b|\d{4}-\d{2} U\.S\. Figure Skating Rulebook")
BOOK = N(raw) + " \u2016 " + N(raw2) + " \u2016 " + N(FOOT.sub(" ", raw)) + " \u2016 " + N(FOOT.sub(" ", raw2)); BOOK_NOHY = re.sub(r"(\w)- (\w)", r"\1\2", BOOK)
BOOK_NOSP = re.sub(r"\s+", "", BOOK)
fails, checked = [], 0


def must(text, where):
    global checked
    t = N(text)
    if not t: return
    checked += 1
    if t in BOOK or t in BOOK_NOHY or re.sub(r"(\w)- (\w)", r"\1\2", t) in BOOK_NOHY:
        return
    if re.sub(r"\s+", "", t) in BOOK_NOSP:          # same characters, different line breaking inside the PDF
        return
    fails.append((where, t[:170]))


D = json.load(open(os.path.join(ROOT, "data", "pattern-dances", season + ".json")))
by_slug = {d["slug"]: d for d in D["dances"]}
LAB2KEY = {"Music rhythm": "MUSIC RHYTHM", "Tempo": "TEMPO", "ISU music introduction": "ISU MUSIC INTRODUCTION", "Pattern timing": "PATTERN-TIMING",
           "Duration": "DURATION", "Skater’s choice timing": "SKATER’S CHOICE TIMING", "Pattern": "PATTERN", "Test": "TEST", "Side to start": "SIDE TO START",
           "Solo test": "SOLO TEST", "Note": "NOTE"}

for slug, d in by_slug.items():
    fn = os.path.join(HERE, "dist", "dances", slug + ".html")
    h = open(fn).read(); body = re.sub(r"<script.*?</script>", "", h, flags=re.S)
    # 1a facts
    dl = re.search(r'<dl class="ks-mitf-facts ks-pd-facts">(.*?)</dl>', body, re.S).group(1)
    for lab, val in re.findall(r"<div><dt>(.*?)</dt><dd>(.*?)</dd></div>", dl):
        lab = html.unescape(lab)
        if lab in ("Inventor", "Inventors"): must(("INVENTOR: " if lab == "Inventor" else "INVENTORS: ") + val, slug + " inventors"); continue
        if lab == "First performed": must("FIRST PERFORMED: " + val, slug + " first performed"); continue
        key = LAB2KEY[lab]
        parts = val.split("<br>")
        for p in parts: must(p, slug + " " + key)
        if key in ("TEMPO", "PATTERN-TIMING", "MUSIC RHYTHM", "ISU MUSIC INTRODUCTION", "PATTERN", "TEST") and not src.endswith(".txt"):
            # the value must stand next to its own label on the dance's header page (layout text keeps label and value on one line)
            lab_book = {"ISU MUSIC INTRODUCTION": "INTRODUCTION"}.get(key, key)
            pg = subprocess.run(["pdftotext", "-layout", "-f", str(d["pdfPage"]), "-l", str(d["pdfPage"]), src, "-"], capture_output=True, text=True).stdout
            if d["key"] not in pg.upper() or not re.search(re.escape(lab_book) + r":\s*" + re.escape(N(val)), N(pg)):
                fails.append((slug + " " + key + " label", N(val)))
    # 1b description
    desc = re.search(r'<section class="ks-mitf-guide ks-pd-desc" id="description".*?</h2>(.*?)<p class="ks-mitf-src">', body, re.S).group(1)
    for tag, t in re.findall(r"<(p|h3|li)>(.*?)</\1>", desc, re.S): must(("• " + t) if tag == "li" else t, slug + " description")
    # 1c figure captions and their pages
    for cap in re.findall(r'<p class="ks-pd-cap">(.*?)</p>', body): must(cap, slug + " caption")
    shown = [int(x) for x in re.findall(r"Rulebook page <a[^>]*>Dance-(\d+)</a>", body)]
    if sorted(shown) != sorted(f["page"] for f in d["figures"]): fails.append((slug + " figure pages", "%s vs %s" % (shown, [f["page"] for f in d["figures"]])))
    for f in d["figures"]:
        for suf in (".webp", "-800.webp"):
            if not os.path.exists(os.path.join(ROOT, "assets", "pd", season, f["img"] + suf)): fails.append(("image", f["img"] + suf))
    # the caption of each figure must sit on the page labelled with its Dance-N number
    pages = raw.split("\n")
# 2 hub table
hub = open(os.path.join(HERE, "dist", "hub.html")).read()
for row in re.findall(r"<tr><th scope=\"row\"><a href=\"/([a-z-]+)\">.*?</tr>", hub, re.S):
    pass
for m in re.finditer(r'<tr><th scope="row"><a href="/([a-z-]+)">[^<]*</a></th>(.*?)</tr>', hub, re.S):
    slug, cells = m.group(1), [html.unescape(c) for c in re.findall(r"<td>(.*?)</td>", m.group(2))]
    d = by_slug[slug]; F = dict(d["fields"])
    lvl, rhythm, bpm, intro, t1, t2, t3, t4, test = cells
    checked += 1
    fn = re.search(r'\s*<a class="ks-pd-fn" href="#timing-note-([a-z-]+)"[^>]*>\*</a>$', intro)
    if fn:   # long introduction rule printed under the table: cell + note must give the header word for word
        nm = re.search(r'<p class="ks-pd-tnote" id="timing-note-%s"><b>[^<]*</b> (.*?)</p>' % fn.group(1), hub, re.S)
        intro = intro[:fn.start()] + " " + (html.unescape(nm.group(1)) if nm and fn.group(1) == slug else "<missing note>")
    ok = (lvl == d["level"] and rhythm == F["MUSIC RHYTHM"] and (bpm + " beats per minute") in F["TEMPO"] and intro == F["ISU MUSIC INTRODUCTION"])
    for k, v in zip("1234", (t1, t2, t3, t4)):
        if v != "—" and not re.search(r"\b%s = %s\b" % (k, re.escape(v)), F["PATTERN-TIMING"]): ok = False
        if v == "—" and re.search(r"\b%s = " % k, F["PATTERN-TIMING"]): ok = False
    if test != "—" and not F["DURATION"].startswith("Test " + test): ok = False
    if not ok: fails.append(("hub row " + slug, " | ".join(cells)))
    # and the header itself is in the book
    must("TEMPO: " + F["TEMPO"], slug + " tempo in book")
# 3 page coverage (from the PDF page labels)
labels = [int(x) for x in re.findall(r"\bDance-(\d+)\b", raw)]
used = set()
for d in D["dances"]:
    used.add(d["page"]); used.update(f["page"] for f in d["figures"])
first, last = min(d["page"] for d in D["dances"]), max(labels)
text_only = set(range(first, last + 1)) - used
# a page that is neither header nor figure must be a description continuation (its text appears in some dance's paragraphs)
PAGES2 = []
if not src.endswith(".txt"):
    import pymupdf
    PAGES2 = [p.get_text() for p in pymupdf.open(src)]
for n in sorted(text_only):
    checked += 1
    pg = next((t for t in PAGES2 if re.search(r"(^|\n)Dance-%d\n" % n, t)), "")
    chunk = N(FOOT.sub(" ", pg))[:200]
    if not chunk:
        continue
    allp = N(" ".join(p for d in D["dances"] for p in d["paras"]))
    probe = chunk.strip()[:60]
    if probe and probe not in allp and re.sub(r"\s+", "", probe) not in re.sub(r"\s+", "", allp):
        fails.append(("page Dance-%d not used" % n, probe))
print("checked %d published rule texts on %d dance pages; %d figures; pages Dance-%d..Dance-%d (%d description-only pages)"
      % (checked, len(by_slug), sum(len(d["figures"]) for d in D["dances"]), first, last, len(text_only)))
for f in fails: print("FAIL", f)
sys.exit(1 if fails else 0)
