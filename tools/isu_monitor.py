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
    # page with the "Related Documents" list for Solo Ice Dance
    {"id": "isu-solo-ice-dance", "url": "https://www.isu.org/figure-skating/events/solo-ice-dance", "filter": None},
    # ISU Communications: keep only Ice Dance / Solo entries
    {"id": "isu-communications", "url": "https://www.isu.org/isu-communications/", "filter": r"solo|ice dance|pattern dance"},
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


A_RE = re.compile(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', re.I | re.S)
TAG_RE = re.compile(r"<[^>]+>")


def pdf_links(page_html, base, flt):
    out = {}
    for href, inner in A_RE.findall(page_html):
        href = html.unescape(href).strip()
        if ".pdf" not in href.lower():
            continue
        url = urllib.parse.urljoin(base, href)
        if not url.startswith("https://"):
            continue
        text = re.sub(r"\s+", " ", html.unescape(TAG_RE.sub(" ", inner))).strip()
        name = urllib.parse.unquote(url.rsplit("/", 1)[-1])
        if flt and not re.search(flt, text + " " + name, re.I):
            continue
        out[url] = {"text": text[:200], "file": name[:200]}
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
        if (added or removed) and not first_run:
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
            f.write("The ISU document lists for Solo Ice Dance changed (checked %s).\n\n" % now)
            f.write("\n".join(report))
            f.write("\n\nCheck whether the Rules Hub needs an update: compare versions, rebuild, update translations.\n")
    if first_run:
        log.info("first run: baseline saved, no report")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
