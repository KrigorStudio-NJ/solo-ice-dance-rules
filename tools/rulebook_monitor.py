#!/usr/bin/env python3
"""Weekly watch for a new edition / correction of the U.S. Figure Skating Rulebook.

Runs on the Krigor VPS from cron (see tools/rulebook_monitor.md). Idempotent: safe to re-run at any time.

What it watches (all public, no login):
  1. The USFS "Rulebook & Bylaws" page: the set of rulebook-related document links on it
     (a new season's rulebook, a new "Summary of Corrections", new test-requirement PDFs).
  2. The rulebook PDF itself and the corrections PDF: CloudFront ETag / Last-Modified / ?v= version.
When the rulebook PDF changes it downloads it, extracts the text and re-runs
build/skating-skills/verify.py against it, so the alert says whether our published
Skating Skills texts still match the book word for word.

Alerts: written to logs/alerts.log and state.json, uploaded as a text file to OneDrive
(rclone remote "onedrive:", folder Krigor-Alerts/) and, if configured in config.json,
sent to Telegram. The first run only records a baseline (no alert).
"""
import datetime as dt
import hashlib
import html
import json
import logging
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE, "lib"))  # pypdf installed with pip --target lib
CONFIG = os.path.join(BASE, "config.json")
STATE = os.path.join(BASE, "state.json")
LOGDIR = os.path.join(BASE, "logs")
CACHE = os.path.join(BASE, "cache")
REPO = os.path.join(BASE, "repo")  # clone of KrigorStudio-NJ/solo-ice-dance-rules (for verify.py)
DEFAULTS = {
    "page_url": "https://usfigureskating.org/sports/2025/8/9/rulebook-bylaws.aspx",
    "season": "2026-27",
    "onedrive_remote": "onedrive:Krigor-Alerts",
    "telegram_bot_token": "",
    "telegram_chat_id": "",
    "timeout": 60,
    "retries": 3,
}
UA = "KrigorStudio-RulebookMonitor/1.0 (+https://www.krigorstudio.com)"

os.makedirs(LOGDIR, exist_ok=True); os.makedirs(CACHE, exist_ok=True)
logging.basicConfig(filename=os.path.join(LOGDIR, "monitor.log"), level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s", encoding="utf-8")
log = logging.getLogger("rulebook")


def load_json(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def save_json(path, data):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2, sort_keys=True)
    os.replace(tmp, path)  # atomic: a crash never leaves a half-written state


def fetch(url, cfg, method="GET", dest=None):
    """GET/HEAD with retries and timeout. Returns (status, headers, body_bytes or None)."""
    last = None
    for attempt in range(1, cfg["retries"] + 1):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=cfg["timeout"]) as r:
                hdr = {k.lower(): v for k, v in r.headers.items()}
                if method == "HEAD":
                    return r.status, hdr, None
                if dest:
                    with open(dest + ".part", "wb") as f:
                        while True:
                            chunk = r.read(1 << 16)
                            if not chunk:
                                break
                            f.write(chunk)
                    os.replace(dest + ".part", dest)
                    return r.status, hdr, None
                return r.status, hdr, r.read()
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                return e.code, {}, None
            last = e
        except Exception as e:  # network error, timeout
            last = e
        log.warning("fetch %s attempt %d failed: %s", url, attempt, last)
        time.sleep(5 * attempt)
    raise RuntimeError("fetch failed: %s (%s)" % (url, last))


def page_documents(page_html):
    """Rulebook-related PDF links on the page, and the CloudFront file URL behind each one."""
    text = html.unescape(page_html.decode("utf-8", "replace"))
    links = set(re.findall(r'href="((?:https://usfigureskating\.org)?/documents/[^"]+?\.pdf)"', text))
    keep = sorted({re.sub(r"^https://usfigureskating\.org", "", u) for u in links
                   if re.search(r"rulebook|correction|test_requirements|requirements", u, re.I)})
    return keep


def real_pdf_url(doc_path, cfg):
    """/documents/… opens an HTML viewer; the file itself lives on CloudFront with a ?v= version."""
    st, _, body = fetch("https://usfigureskating.org" + doc_path, cfg)
    if st != 200 or not body:
        return None, None
    m = re.search(r'(https://[a-z0-9]+\.cloudfront\.net/[^"#\s]+?\.pdf)(?:\?v=(\d+))?', body.decode("utf-8", "replace"))
    return (m.group(1), m.group(2)) if m else (None, None)


def pdf_text(path):
    from pypdf import PdfReader  # lazy: only needed when the rulebook changed
    r = PdfReader(path)
    return "\f".join((p.extract_text() or "") for p in r.pages), len(r.pages)


def run_verify(txt_path, season):
    if not os.path.isdir(REPO):
        return "verify skipped: repo clone missing"
    subprocess.run(["git", "-C", REPO, "pull", "-q", "--ff-only"], timeout=120, check=False)
    vd = os.path.join(REPO, "build", "skating-skills")
    p = subprocess.run([sys.executable, "-I", "verify.py", txt_path, season], cwd=vd,
                       capture_output=True, text=True, timeout=600)
    out = (p.stdout + p.stderr).strip().splitlines()
    head = out[:1] + [l for l in out if l.startswith("FAIL")][:15]
    return ("OK — " if p.returncode == 0 else "MISMATCH — ") + " | ".join(head)


def notify(cfg, subject, body):
    stamp = dt.datetime.now().strftime("%Y-%m-%d_%H%M")
    text = "%s\n%s\n\n%s\n" % (subject, "=" * len(subject), body)
    with open(os.path.join(LOGDIR, "alerts.log"), "a", encoding="utf-8") as f:
        f.write("\n[%s] %s" % (stamp, text))
    fn = os.path.join(CACHE, "RULEBOOK-ALERT_%s.txt" % stamp)
    with open(fn, "w", encoding="utf-8") as f:
        f.write(text)
    if cfg.get("onedrive_remote"):
        r = subprocess.run(["rclone", "copy", fn, cfg["onedrive_remote"]], capture_output=True, text=True, timeout=300)
        log.info("onedrive upload rc=%s %s", r.returncode, r.stderr.strip()[:300])
    if cfg.get("telegram_bot_token") and cfg.get("telegram_chat_id"):
        try:
            data = json.dumps({"chat_id": cfg["telegram_chat_id"], "text": text[:3900]}).encode()
            req = urllib.request.Request("https://api.telegram.org/bot%s/sendMessage" % cfg["telegram_bot_token"],
                                         data=data, headers={"Content-Type": "application/json"})
            urllib.request.urlopen(req, timeout=cfg["timeout"]).read()
            log.info("telegram sent")
        except Exception as e:
            log.error("telegram failed: %s", e)  # token never logged
    log.warning("ALERT: %s", subject)


def main():
    cfg = dict(DEFAULTS); cfg.update(load_json(CONFIG, {}))
    state = load_json(STATE, {})
    first = not state.get("documents")
    changes = []

    st, _, body = fetch(cfg["page_url"], cfg)
    if st != 200 or not body:
        notify(cfg, "USFS rulebook page unreachable (HTTP %s)" % st,
               "%s\nThe page may have moved for a new season. Find the new Rulebook & Bylaws page and set page_url in %s."
               % (cfg["page_url"], CONFIG))
        return 1
    docs = page_documents(body)
    if not docs:
        notify(cfg, "USFS rulebook page: no rulebook links found", "Layout changed? Check %s" % cfg["page_url"])
        return 1
    old_docs = state.get("documents", [])
    added = [d for d in docs if d not in old_docs]; removed = [d for d in old_docs if d not in docs]
    if not first and (added or removed):
        changes.append("Documents on the Rulebook & Bylaws page changed.\n  added: %s\n  removed: %s"
                       % (", ".join(added) or "—", ", ".join(removed) or "—"))

    files = state.get("files", {})
    rulebook_changed = None
    for d in docs:
        if not re.search(r"rulebook", d, re.I):
            continue  # track the rulebook and the corrections summary in depth; the rest by link only
        url, ver = real_pdf_url(d, cfg)
        if not url:
            log.warning("no file URL behind %s", d); continue
        hst, hdr, _ = fetch(url, cfg, method="HEAD")
        sig = {"url": url, "v": ver, "etag": hdr.get("etag", ""), "last_modified": hdr.get("last-modified", ""),
               "length": hdr.get("content-length", "")}
        prev = files.get(d)
        if prev and any(prev.get(k) != sig[k] for k in ("url", "etag", "last_modified", "length")):
            changes.append("%s changed: Last-Modified %s → %s" % (d, prev.get("last_modified") or "?", sig["last_modified"] or "?"))
            if re.search(r"_rulebook\.pdf$", d, re.I):
                rulebook_changed = (d, url)
        files[d] = sig

    # Season roll-over: a rulebook for a season other than ours is on the page.
    seasons = sorted({m for d in docs for m in re.findall(r"(\d{4}-\d{2})_Rulebook", d, re.I)})
    if seasons and cfg["season"] not in seasons and not state.get("season_alerted") == seasons:
        changes.append("A rulebook for season(s) %s is on the page; our pages are built from %s. "
                       "Time to re-run tools/ss_extract.py + build + verify for the new edition." % (", ".join(seasons), cfg["season"]))
        state["season_alerted"] = seasons

    verify_note = ""
    if rulebook_changed:
        d, url = rulebook_changed
        pdf = os.path.join(CACHE, "rulebook_latest.pdf")
        fetch(url, cfg, dest=pdf)
        sha = hashlib.sha256(open(pdf, "rb").read()).hexdigest()
        txt, n = pdf_text(pdf)
        tp = os.path.join(CACHE, "rulebook_latest.txt")
        with open(tp, "w", encoding="utf-8") as f:
            f.write(txt)
        verify_note = "Rulebook PDF: %d pages, sha256 %s.\nSkating Skills pages vs the new PDF: %s" % (n, sha[:16], run_verify(tp, cfg["season"]))
        state["rulebook_sha256"] = sha

    state["failures"] = 0
    state.update({"documents": docs, "files": files, "last_run": dt.datetime.now().isoformat(timespec="seconds")})
    if first:
        log.info("baseline recorded: %d documents", len(docs))
    elif changes:
        notify(cfg, "USFS Rulebook changed — check krigorstudio.com rules pages",
               "\n\n".join(changes) + ("\n\n" + verify_note if verify_note else "") +
               "\n\nSource: %s\nPages that may need an update: /moves-in-the-field-diagrams, /adaptive-skating-moves-in-the-field, "
               "the USFS Solo Dance Rules 2027 page and the pattern dance pages." % cfg["page_url"])
    else:
        log.info("no change (%d documents)", len(docs))
    save_json(STATE, state)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        log.exception("monitor failed: %s", e)
        # tell a human only when it fails two weeks running (one network blip is not news)
        st = load_json(STATE, {}); st["failures"] = st.get("failures", 0) + 1; save_json(STATE, st)
        if st["failures"] >= 2:
            cfg = dict(DEFAULTS); cfg.update(load_json(CONFIG, {}))
            try:
                notify(cfg, "Rulebook monitor failing (%d runs)" % st["failures"], "Last error: %s\nSee %s" % (e, os.path.join(LOGDIR, "monitor.log")))
            except Exception:
                log.exception("notify failed")
        sys.exit(2)
