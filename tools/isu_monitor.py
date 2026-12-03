#!/usr/bin/env python3
"""ISU Solo Ice Dance document monitor.

Fetches the ISU pages that list Solo Ice Dance documents, extracts PDF links and compares
them with the last known state (data/monitor/isu-docs.json).
Writes the new state and, when something changed, a Markdown report to the file given by
--report (the GitHub Action turns it into an issue). Exit code is always 0 unless every
source failed, so one broken page never hides changes on another.

Standard library only (runs on GitHub Actions and on shared hosting via cron).
"""
import argparse, hashlib, html, json, logging, os, re, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone

SOURCES = [
    # ISU fan site, Solo Ice Dance page: "Documents" block (server-rendered Next.js, links are in the HTML)
    {"id": "isu-skating-solo-ice-dance", "url": "https://isu-skating.com/en/figure-skating/events/solo-ice-dance/", "filter": r"solo"},
    # isu.org, Figure Skating Rules → Handbooks Ice Dance (Judges & Referees, Technical Panel, Q&A, Sports Rules)
    {"id": "isu-handbooks-ice-dance", "url": "https://www.isu.org/en/isu-sports-rules/figure-skating-rule/handbooks-ice-dance", "filter": None},
]
UA = "Mozilla/5.0 (compatible; KrigorStudio-RulesMonitor/1.0; +https://www.krigorstudio.com/solo-ice-dance-rules)"
TIMEOUT, RETRIES = 30, 3
log = logging.getLogger("isu-monitor")


def fetch(url):
    last = None
    for attempt in range(1, RETRIES + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return r.read().decode(r.headers.get_content_charset() or "utf-8", "replace")
        except Exception as e:  # network errors, HTTP errors, timeouts
            last = e
            log.warning("fetch %s failed (attempt %d/%d): %s", url, attempt, RETRIES, e)
            time.sleep(5 * attempt)
    raise RuntimeError("could not fetch %s: %s" % (url, last))


PDF_RE = re.compile(r'https://[a-z0-9.-]+/isudamcontainer/[^"\'<>\\\s]+?\.pdf', re.I)


def pdf_links(page_html, base, flt):
    """Every ISU document URL on the page (anchors and embedded page data), optionally filtered by file name."""
    out = {}
    for url in PDF_RE.findall(html.unescape(page_html)):
        name = urllib.parse.unquote(url.rsplit("/", 1)[-1])
        if flt and not re.search(flt, name, re.I):
            continue
        # human title: ISU file names are "Title-Words-<upload id>-<n>.pdf"
        title = re.sub(r"-\d{6,}-\d+\.pdf$|\.pdf$", "", name, flags=re.I).replace("-", " ")
        out[url] = {"text": title[:200], "file": name[:200]}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state", default="data/monitor/isu-docs.json")
    ap.add_argument("--report", default="")
    a = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

    try:
        with open(a.state, encoding="utf-8") as f:
            state = json.load(f)
    except FileNotFoundError:
        state = {}
    first_run = not state.get("sources")
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    new_state = {"checked_at": now, "sources": {}}
    report, ok = [], 0

    for src in SOURCES:
        old = (state.get("sources") or {}).get(src["id"], {})
        try:
            links = pdf_links(fetch(src["url"]), src["url"], src["filter"])
        except Exception as e:
            log.error("%s: %s", src["id"], e)
            new_state["sources"][src["id"]] = dict(old, error=str(e)[:300])  # keep last good list
            continue
        ok += 1
        if not links:
            log.warning("%s: no PDF links found (page layout changed?)", src["id"])
        new_state["sources"][src["id"]] = {"url": src["url"], "links": links,
                                           "hash": hashlib.sha256(json.dumps(sorted(links)).encode()).hexdigest()[:16]}
        before = old.get("links", {})
        added = [u for u in links if u not in before]
        removed = [u for u in before if u not in links]
        if (added or removed) and not first_run and "links" in old:  # a newly added source only saves its baseline
            report.append("### %s\n%s\n" % (src["id"], src["url"]))
            for u in added:
                report.append("- **new:** [%s](%s)" % (links[u]["text"] or links[u]["file"], u))
            for u in removed:
                report.append("- removed: %s" % (before[u].get("text") or before[u].get("file") or u))
            report.append("")
        log.info("%s: %d PDF links, +%d -%d", src["id"], len(links), len(added), len(removed))

    os.makedirs(os.path.dirname(a.state) or ".", exist_ok=True)
    with open(a.state, "w", encoding="utf-8") as f:
        json.dump(new_state, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    if report and a.report:
        with open(a.report, "w", encoding="utf-8") as f:
            f.write("The ISU document lists (Solo Ice Dance / Ice Dance handbooks) changed (checked %s).\n\n" % now)
            f.write("\n".join(report))
            f.write("\n\nCheck whether the Rules Hub or the Ice Dance Handbooks section needs an update: compare versions, rebuild, update translations.\n")
    if first_run:
        log.info("first run: baseline saved, no report")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
