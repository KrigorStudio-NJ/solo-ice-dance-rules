#!/usr/bin/env python3
"""USFS Solo Dance Series Handbook monitor.

Two checks, each independent (one failing never hides the other):
1. file   — downloads the Handbook PDF we link to (USFS CDN, CloudFront) and compares its sha256 with the
            last known state. Catches a corrected file published under the same URL.
2. page   — fetches the USFS "Ice Dance & Solo Dance rules & resources" page and lists links to documents
            whose file name mentions Solo Dance. Catches a new version under a new URL (V2, 2028 Handbook…).
            usfigureskating.org sometimes answers bots with a challenge page; that is logged, not reported.

State: data/monitor/usfs-docs.json. When something changed, a Markdown report is written to --report
(the GitHub Action turns it into an issue labelled usfs-update). Standard library only.
"""
import argparse, hashlib, html, json, logging, os, re, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone

PDF = "https://dxbhsrqyrr690.cloudfront.net/sidearm.nextgen.sites/usafs.sidearmsports.com/documents/2026/11/10/2027_Solo_Dance_Series_Handbook.pdf"
PAGE = "https://usfigureskating.org/sports/2025/9/10/icedance-solodance-rules-resources.aspx"
UA = "Mozilla/5.0 (compatible; KrigorStudio-RulesMonitor/1.0; +https://www.krigorstudio.com/usfs-solo-dance)"
TIMEOUT, RETRIES, MAX_BYTES = 60, 3, 60 * 1024 * 1024
log = logging.getLogger("usfs-monitor")


def fetch(url, accept="*/*"):
    last = None
    for attempt in range(1, RETRIES + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                body = r.read(MAX_BYTES + 1)
                if len(body) > MAX_BYTES:
                    raise RuntimeError("response larger than %d bytes" % MAX_BYTES)
                return body, r.headers
        except Exception as e:  # network errors, HTTP errors, timeouts
            last = e
            log.warning("fetch %s failed (attempt %d/%d): %s", url, attempt, RETRIES, e)
            time.sleep(5 * attempt)
    raise RuntimeError("could not fetch %s: %s" % (url, last))


DOC_RE = re.compile(r'(?:https?://[a-z0-9.-]+)?/(?:sidearm\.nextgen\.sites/[^"\'<>\s]+/)?documents/\d{4}/\d{1,2}/\d{1,2}/[^"\'<>\s?#]+\.pdf', re.I)


def solo_links(page_html):
    out = {}
    for u in DOC_RE.findall(html.unescape(page_html)):
        name = urllib.parse.unquote(u.rsplit("/", 1)[-1])
        if not re.search(r"solo", name, re.I):
            continue
        url = urllib.parse.urljoin(PAGE, u)
        out[url] = {"file": name[:200]}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--state", default="data/monitor/usfs-docs.json")
    ap.add_argument("--report", default="")
    a = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    try:
        with open(a.state, encoding="utf-8") as f:
            state = json.load(f)
    except FileNotFoundError:
        state = {}
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    new, report, ok = {"checked_at": now}, [], 0

    # 1. the Handbook file itself
    old = state.get("file", {})
    try:
        body, hdr = fetch(PDF, "application/pdf")
        if not body.startswith(b"%PDF"):
            raise RuntimeError("not a PDF (content-type %s)" % hdr.get("Content-Type"))
        sha = hashlib.sha256(body).hexdigest()
        new["file"] = {"url": PDF, "sha256": sha, "bytes": len(body), "last_modified": hdr.get("Last-Modified", "")}
        ok += 1
        if old.get("sha256") and old["sha256"] != sha:
            report.append("### The Handbook file changed\n%s\n\n- sha256 was `%s`, now `%s`\n- size %s → %d bytes · Last-Modified: %s\n"
                          % (PDF, old["sha256"][:16], sha[:16], old.get("bytes"), len(body), hdr.get("Last-Modified", "?")))
        log.info("file: sha256 %s, %d bytes", sha[:16], len(body))
    except Exception as e:
        log.error("file: %s", e)
        new["file"] = dict(old, error=str(e)[:300])
        if "error" not in old:  # report the first failure only: the URL may have been retired for a new version
            report.append("### The Handbook file could not be downloaded\n%s\n\n- %s\n" % (PDF, str(e)[:300]))

    # 2. the USFS documents page
    old = state.get("page", {})
    try:
        body, _ = fetch(PAGE, "text/html,*/*")
        links = solo_links(body.decode("utf-8", "replace"))
        if not links:
            raise RuntimeError("no Solo Dance document links on the page (bot challenge or new layout)")
        new["page"] = {"url": PAGE, "links": links}
        ok += 1
        before = old.get("links")
        if before is not None:
            added = [u for u in links if u not in before]
            removed = [u for u in before if u not in links]
            if added or removed:
                report.append("### The USFS Solo Dance documents list changed\n%s\n" % PAGE)
                report += ["- **new:** [%s](%s)" % (links[u]["file"], u) for u in added]
                report += ["- removed: %s" % before[u]["file"] for u in removed]
                report.append("")
        log.info("page: %d Solo Dance links", len(links))
    except Exception as e:
        log.warning("page: %s", e)  # not reported: the page often blocks bots
        new["page"] = dict(old, error=str(e)[:300])

    os.makedirs(os.path.dirname(a.state) or ".", exist_ok=True)
    with open(a.state, "w", encoding="utf-8") as f:
        json.dump(new, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    if report and a.report:
        with open(a.report, "w", encoding="utf-8") as f:
            f.write("U.S. Figure Skating Solo Dance documents changed (checked %s).\n\n" % now)
            f.write("\n".join(report))
            f.write("\n\nNext steps: download the new Handbook, compare it with V1 (underlined / struck-through / red text), "
                    "update `build/usfs-solo-2027/content.py`, `DOC` (version, date, pdf URL) and `sources.json`, rebuild and republish the /usfs-solo-dance pages.\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
