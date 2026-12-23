#!/usr/bin/env python3
"""Competition calendar collector for krigorstudio.com.

Builds data/calendar/calendar.json + calendar.ics ONLY from official sources:

  * U.S. Figure Skating events calendar (the JSON feed behind usfigureskating.org/calendar)
  * U.S. Figure Skating 2026-27 NQS Competition Central page (NQS events + finals)
  * U.S. Figure Skating 2027 U.S. Championships feature page (championship / juvenile-junior dates)
  * ISU event list on isu-skating.com (structured event data with from/to dates and time zones)

Safety (ideas taken from the owner's calendar package, 23 Dec 2026):
  * every parser has a minimum-count guard; a broken source aborts instead of deleting events
  * the new file is validated (tools/calendar/validate.py) before it replaces the old one
  * removals and large changes are NOT applied automatically: they are written to the report and
    the run exits with code 3 so the workflow opens an issue for a human
  * nothing is invented: an event without an official date is not shown

Usage:
  python3 tools/calendar/collect.py [--repo .] [--report report.md] [--dry-run]
Exit codes: 0 = no change or applied; 2 = a source failed (nothing written); 3 = needs review.
"""
import argparse
import datetime as dt
import hashlib
import html
import json
import logging
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

log = logging.getLogger("calendar")
UA = {"User-Agent": "Mozilla/5.0 (Krigor Studio competition calendar; +https://krigorstudio.com)"}

SEASON = {"id": "2026-27", "label": "2026–27", "from": "2026-07-01", "to": "2027-06-30"}
USFS_FEED = "https://usfigureskating.org/services/responsive-calendar.ashx?type=month&sport=0&location=all&date={m}/1/{y}"
USFS_CAL_PAGE = "https://usfigureskating.org/calendar"
USFS_NQS = "https://usfigureskating.org/sports/2026/5/28/2026-27-national-qualifying-series-competition-central.aspx"
USFS_CHAMPS = "https://usfigureskating.org/feature/2027USChamps"
ISU_EVENTS = "https://isu-skating.com/en/figure-skating/events/"
ISU_EVENT_URL = "https://isu-skating.com/figure-skating/events/eventdetail/{slug}/"
ISU_JGP_2728 = "https://www.isu.org/en/news/isu-figure-skating-junior-grand-prix-calendar-202728-revealed"

# obvious typos on official pages, corrected and listed here so they stay visible
TYPOS = {"Bloomfield Township, Michiganz": "Bloomfield Township, Michigan"}
MAX_AUTO_CHANGES = 12          # more field changes than this in one run -> human review
MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
STATES = {"AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado",
          "CT": "Connecticut", "DE": "Delaware", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho",
          "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana",
          "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota",
          "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada",
          "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York", "NC": "North Carolina",
          "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania",
          "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas",
          "UT": "Utah", "VT": "Vermont", "VA": "Virginia", "WA": "Washington", "WV": "West Virginia",
          "WI": "Wisconsin", "WY": "Wyoming", "DC": "District of Columbia"}
IOC = {"USA": "United States", "CAN": "Canada", "CHN": "China", "JPN": "Japan", "FRA": "France", "FIN": "Finland",
       "GER": "Germany", "ITA": "Italy", "SVK": "Slovakia", "GEO": "Georgia", "SLO": "Slovenia", "POL": "Poland",
       "LAT": "Latvia", "THA": "Thailand", "TUR": "Türkiye", "KAZ": "Kazakhstan", "EST": "Estonia", "HUN": "Hungary",
       "CRO": "Croatia", "AUT": "Austria", "GBR": "Great Britain", "SUI": "Switzerland", "SWE": "Sweden",
       "CZE": "Czech Republic", "NED": "Netherlands", "LUX": "Luxembourg", "BUL": "Bulgaria", "KOR": "Korea"}


class SourceError(Exception):
    pass


# ------------------------------------------------------------------ fetching
def fetch(url, tries=3, timeout=45):
    last = None
    for attempt in range(1, tries + 1):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as exc:  # noqa: BLE001
            last = exc
            log.warning("fetch %s failed (%d/%d): %s", url, attempt, tries, exc)
            time.sleep(3 * attempt)
    raise SourceError(f"cannot fetch {url}: {last}")


def clean(s):
    return re.sub(r"\s+", " ", html.unescape(str(s or "")).replace("\xa0", " ")).strip()


def slug(*parts):
    s = "-".join(clean(p).lower() for p in parts if p)
    s = s.replace("&", "and").replace("'", "").replace("’", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def iso(d):
    return d.isoformat()


def plus1(s):
    return iso(dt.date.fromisoformat(s) + dt.timedelta(days=1))


# ------------------------------------------------------------------ U.S. Figure Skating — events feed
def usfs_feed():
    """Every event of the season from the official calendar feed (one request per month).
    Multi-day events appear on every day they run, so end = last day seen."""
    start = dt.date.fromisoformat(SEASON["from"])
    seen = {}
    y, m = start.year, start.month
    for _ in range(12):
        data = json.loads(fetch(USFS_FEED.format(m=m, y=y)))
        for day in data:
            d = day["date"][:10]
            for e in day.get("events") or []:
                sp = e.get("sport") or {}
                if clean(sp.get("title")).lower().startswith("watch"):
                    continue  # TV schedule duplicates
                sport = clean(sp.get("short_display"))  # "" for U.S. Figure Skating's own events
                rec = seen.setdefault(e["id"], {"id": e["id"], "name": clean(e["opponent"]["title"]), "sport": sport,
                                                 "location": clean(e.get("location")), "days": set()})
                rec["days"].add(d)
        m += 1
        if m == 13:
            m, y = 1, y + 1
    out = []
    for r in seen.values():
        days = sorted(r["days"])
        out.append({"name": r["name"], "start": days[0], "end": days[-1], "location": r["location"], "sport": r["sport"],
                    "feedId": r["id"]})
    if len(out) < 30:
        raise SourceError(f"USFS feed looks broken: only {len(out)} events")
    return out


# ------------------------------------------------------------------ U.S. Figure Skating — NQS Competition Central
NQS_DATE = re.compile(r"^([A-Za-z]+)\.?\s+(\d{1,2})\s*[-–]\s*(?:([A-Za-z]+)\.?\s+)?(\d{1,2})$")


def nqs_dates(text, year=2026):
    m = NQS_DATE.match(clean(text))
    if not m:
        return None
    m1, d1, m2, d2 = m.groups()
    a, b = MONTHS.get(m1[:3].lower()), MONTHS.get((m2 or m1)[:3].lower())
    if not a or not b:
        return None
    s, e = dt.date(year, a, int(d1)), dt.date(year, b, int(d2))
    return (iso(s), iso(e)) if e >= s else None


def usfs_nqs():
    """Parser adapted from the owner's package (tools/monitor.py, parse_usfs_nqs)."""
    from bs4 import BeautifulSoup  # installed in the workflow
    soup = BeautifulSoup(fetch(USFS_NQS), "html.parser")
    out = []
    for p in soup.find_all("p"):
        spans = p.find_all("span", class_="text-big")
        if len(spans) < 2 or "|" not in spans[1].get_text():
            continue
        parts = [clean(x) for x in spans[1].get_text().split("|")]
        if len(parts) != 3:
            continue
        rng = nqs_dates(parts[1])
        if not rng:
            continue
        url = None
        for a in p.find_all("a", href=True):
            h = a["href"].strip()
            if "ijs.usfigureskating.org" in h or h.startswith("#") or "sb_output" in h:
                continue
            url = h
            break
        out.append({"name": clean(spans[0].get_text()), "discipline": parts[0].replace(", ", " · "),
                    "start": rng[0], "end": rng[1], "location": parts[2], "url": url})
    if len(out) < 15:
        raise SourceError(f"NQS page looks broken: only {len(out)} events")
    return out


# ------------------------------------------------------------------ U.S. Championships feature page
def usfs_champs():
    raw = fetch(USFS_CHAMPS).replace("\\n", " ").replace('\\"', '"')  # the page embeds HTML in JSON strings
    t = clean(re.sub(r"<[^>]+>", " ", raw))
    out = []
    for label, name, disc, loc in (
            ("Championship Level", "2027 U.S. Figure Skating Championships", "Nationals · Championship level", "West Valley City, Utah"),
            ("Juvenile - Junior Levels", "2027 U.S. Championships — Juvenile to Junior", "Nationals · Juvenile–Junior", "Salt Lake City, Utah")):
        m = re.search(re.escape(label) + r"\s+January\s+(\d{1,2})\s*[-–]\s*(\d{1,2}),\s*(\d{4})", t)
        if not m:
            raise SourceError(f"U.S. Championships page: '{label}' dates not found")
        y = int(m.group(3))
        out.append({"name": name, "discipline": disc, "start": iso(dt.date(y, 1, int(m.group(1)))),
                    "end": iso(dt.date(y, 1, int(m.group(2)))), "location": loc, "url": USFS_CHAMPS})
    return out


# ------------------------------------------------------------------ ISU events
def isu_events():
    """isu-skating.com embeds its event list as JSON (Next.js). from_date/to_date are local wall-clock
    times, sometimes entered an hour off (e.g. 23:00 the evening before); round to the nearest day."""
    s = fetch(ISU_EVENTS).replace('\\"', '"')
    out = {}
    for m in re.finditer(r'"slug":"(isu-[a-z0-9-]+)"', s):
        seg = s[max(0, m.start() - 4000): m.start() + 50]

        def g(k):
            r = re.findall(r'"%s":"([^"]*)"' % k, seg)
            return clean(r[-1]) if r else None
        f, t = g("from_date"), g("to_date")
        if not f or not t or g("season") is None:
            continue
        start = (dt.datetime.fromisoformat(f.replace("Z", "+00:00")) + dt.timedelta(hours=3)).date()
        end = dt.datetime.fromisoformat(t.replace("Z", "+00:00")).date()
        city = re.sub(r",\s*(BC|WA)$", "", g("city") or "").title().replace("Xi'An", "Xi'an")
        country = IOC.get(g("country_code") or "", g("country_name") or "")
        out[m.group(1)] = {"slug": m.group(1), "name": g("name"), "start": iso(start), "end": iso(end),
                           "location": f"{city}, {country}" if city else country, "season": g("season"),
                           "url": ISU_EVENT_URL.format(slug=m.group(1))}
    ev = [e for e in out.values() if e["name"]]
    if len(ev) < 12:
        raise SourceError(f"ISU event list looks broken: only {len(ev)} events")
    return ev


# ------------------------------------------------------------------ build
ISU_GROUP_RULES = [  # (regex on name, group, discipline label)
    (r"junior grand prix.*final|grand prix of figure skating final", None, None),  # handled below
    (r"junior grand prix|jgp", "isu-junior", "Junior Grand Prix"),
    (r"world junior|junior world", "isu-junior", "Junior Worlds"),
    (r"grand prix", "isu-senior", "Grand Prix"),
    (r"european", "isu-senior", "Europeans"),
    (r"four continents", "isu-senior", "Four Continents"),
    (r"world .*team trophy|team trophy", "isu-senior", "World Team Trophy"),
    (r"world .*championships", "isu-senior", "Worlds"),
]


def isu_name(e):
    n = e["name"].replace("ISU Figure Skating ", "ISU ").replace("ISU Grand Prix of Figure Skating", "ISU Grand Prix")
    return n


def build(feed, nqs, champs, isu):
    events = {}

    def add(group, ev, source, source_url):
        ev = dict(ev)
        ev.setdefault("discipline", "")
        ev["id"] = slug(ev["name"], ev["start"][:4])
        ev["endExclusive"] = plus1(ev["end"])
        ev["locationStatus"] = "tbc" if not ev.get("location") or ev["location"].upper() in ("TBD", "TBC") else "confirmed"
        if ev["locationStatus"] == "tbc":
            ev["location"] = "TBD"
        ev["source"], ev["sourceUrl"], ev["group"] = source, source_url, group
        ev.setdefault("url", None)
        events[ev["id"]] = ev

    # ISU (primary for every ISU event)
    for e in isu:
        n = e["name"].lower()
        if "final" in n and "grand prix" in n:
            add("isu-senior", {"name": "ISU Grand Prix & Junior Grand Prix Final", "discipline": "Grand Prix Final",
                               "start": e["start"], "end": e["end"], "location": e["location"], "url": e["url"]},
                "isu", ISU_EVENTS)
            continue
        for rx, grp, disc in ISU_GROUP_RULES[1:]:
            if re.search(rx, n):
                name = isu_name(e)
                if grp == "isu-junior" and "junior grand prix" in n:
                    city = e["location"].split(",")[0]
                    name = f"ISU Junior Grand Prix — {city}"
                add(grp, {"name": name, "discipline": disc, "start": e["start"], "end": e["end"],
                          "location": e["location"], "url": e["url"]}, "isu", ISU_EVENTS)
                break
        else:
            log.info("ISU event not grouped: %s", e["name"])

    # NQS + finals (NQS page)
    for e in nqs:
        grp = "us-finals" if re.search(r"final", e["name"], re.I) else "nqs"
        e = dict(e, location=TYPOS.get(e["location"], e["location"]))
        add(grp, e, "usfs-nqs", USFS_NQS)
    # U.S. Championships
    for e in champs:
        add("us-champs", e, "usfs-champs", USFS_CHAMPS)

    # USFS feed: U.S. events (no sport label) + international events where Team USA competes,
    # skipping anything already covered by ISU or the NQS page.
    isu_spans = [(e["start"], e["end"]) for e in events.values() if e["source"] == "isu"]
    nqs_names = {slug(e["name"]) for e in nqs}
    for e in feed:
        n = e["name"]
        low = n.lower()
        if any(s <= e["start"] <= t or s <= e["end"] <= t for s, t in isu_spans) and (
                low.startswith("isu") or "grand prix" in low or re.search(
                    r"skate (canada|america)|cup of china|finlandia|nhk trophy|grand prix de france", low)):
            continue
        if slug(re.sub(r"^\d{4}\s+", "", n)) in nqs_names or re.search(r"sectional singles|pairs final|dance final", low):
            continue
        loc = e["location"]
        m = re.match(r"^(.*),\s*([A-Z]{2})$", loc or "")
        if m and m.group(2) in STATES:
            loc = f"{m.group(1)}, {STATES[m.group(2)]}"
        m = re.match(r"^(.*),\s*([A-Z]{3})$", loc or "")
        if m:
            loc = f"{m.group(1).strip()}, {IOC.get(m.group(2), m.group(2))}"
        if not e["sport"] or re.search(r"u\.s\. (adult figure skating|synchronized skating) championships", low):
            grp, disc = "us-champs", ("Synchro" if "synchron" in low else "Adult" if "adult" in low else "U.S.")
        elif e["sport"].lower().startswith("synchron"):
            grp, disc = "synchro", ("ISU Championship" if low.startswith("isu") or "isu " in low else
                                    "Challenger Series" if re.search(r"\bCS\b", n) else "International")
        else:
            grp = "international"
            disc = "Challenger Series" if re.search(r"\bCS\b", n) else "International"
        add(grp, {"name": clean(n), "discipline": disc, "start": e["start"], "end": e["end"], "location": loc},
            "usfs-calendar", USFS_CAL_PAGE)
    return events


GROUPS = [
    ("nqs", "U.S. National Qualifying Series", "NQS"),
    ("us-finals", "NQS Sectional & U.S. Finals", "Finals"),
    ("us-champs", "U.S. Championships, synchro & adult", "U.S. Champs"),
    ("isu-senior", "ISU Championships & Grand Prix — Senior", "ISU Senior"),
    ("isu-junior", "ISU Junior Grand Prix & Junior Worlds", "ISU Junior"),
    ("international", "International competitions on the U.S. Figure Skating calendar", "International"),
    ("synchro", "Synchronized skating — international", "Synchro"),
]


def to_calendar(events, today):
    groups = []
    for gid, title, pill in GROUPS:
        evs = sorted(({k: v for k, v in e.items() if k != "group"} for e in events.values() if e["group"] == gid),
                     key=lambda e: (e["start"], e["name"]))
        groups.append({"id": gid, "title": title, "pill": pill, "status": "confirmed", "events": evs})
    return {
        "version": 4,
        "meta": {
            "title": "Competition Calendar",
            "updatedAt": today,
            "description": "Generated daily from official U.S. Figure Skating and ISU sources by tools/calendar/collect.py.",
            "sources": [
                {"name": "U.S. Figure Skating — Events calendar", "url": USFS_CAL_PAGE},
                {"name": "U.S. Figure Skating — 2026-27 NQS Competition Central", "url": USFS_NQS},
                {"name": "U.S. Figure Skating — 2027 U.S. Championships", "url": USFS_CHAMPS},
                {"name": "ISU — Figure Skating events", "url": ISU_EVENTS},
            ],
        },
        "seasons": [{"id": SEASON["id"], "label": SEASON["label"], "status": "current", "groups": groups}],
    }


# ------------------------------------------------------------------ ICS
def ics_escape(s):
    return str(s).replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def fold(line):
    b = line.encode("utf-8")
    if len(b) <= 75:
        return line
    out, cur = [], ""
    for ch in line:
        if len((cur + ch).encode("utf-8")) > 74:
            out.append(cur)
            cur = " " + ch
        else:
            cur += ch
    out.append(cur)
    return "\r\n".join(out)


def to_ics(cal):
    stamp = cal["meta"]["updatedAt"].replace("-", "") + "T000000Z"
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Krigor Studio//Competition Calendar//EN", "CALSCALE:GREGORIAN",
             "METHOD:PUBLISH", "X-WR-CALNAME:Figure skating competitions (Krigor Studio)",
             "X-WR-CALDESC:Official U.S. Figure Skating and ISU dates. Always confirm with the organizer.",
             "REFRESH-INTERVAL;VALUE=DURATION:P1D", "X-PUBLISHED-TTL:P1D"]
    for s in cal["seasons"]:
        for g in s["groups"]:
            for e in g["events"]:
                lines += ["BEGIN:VEVENT", f"UID:{e['id']}@krigorstudio.com", f"DTSTAMP:{stamp}",
                          f"DTSTART;VALUE=DATE:{e['start'].replace('-', '')}",
                          f"DTEND;VALUE=DATE:{e['endExclusive'].replace('-', '')}",
                          "SUMMARY:" + ics_escape(e["name"]), "LOCATION:" + ics_escape(e["location"]),
                          "DESCRIPTION:" + ics_escape(f"{g['title']}. Official source: {e['sourceUrl']}. Via krigorstudio.com"),
                          "URL:" + (e.get("url") or e["sourceUrl"]), "END:VEVENT"]
    lines.append("END:VCALENDAR")
    return "\r\n".join(fold(x) for x in lines) + "\r\n"


# ------------------------------------------------------------------ diff
def flat(cal):
    return {e["id"]: e for s in cal.get("seasons", []) for g in s["groups"] for e in g["events"]}


def diff(old, new):
    a, b = flat(old), flat(new)
    added = [b[k] for k in b if k not in a]
    removed = [a[k] for k in a if k not in b]
    changed = []
    for k in a.keys() & b.keys():
        ch = {f: [a[k].get(f), b[k].get(f)] for f in ("start", "end", "location", "url", "discipline") if a[k].get(f) != b[k].get(f)}
        if ch:
            changed.append((b[k], ch))
    return added, removed, changed


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(Path(__file__).resolve().parents[2]))
    ap.add_argument("--report", default="calendar-report.md")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true", help="apply even removals / large changes (human run)")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    repo = Path(args.repo)
    out_dir = repo / "data" / "calendar"
    out_dir.mkdir(parents=True, exist_ok=True)
    today = dt.date.today().isoformat()
    report = [f"# Competition calendar — run {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC", ""]
    try:
        feed, nqs, champs, isu = usfs_feed(), usfs_nqs(), usfs_champs(), isu_events()
    except SourceError as exc:
        report += ["## A source failed — nothing was changed", "", f"- {exc}"]
        Path(args.report).write_text("\n".join(report) + "\n", encoding="utf-8")
        log.error("%s", exc)
        return 2
    new = to_calendar(build(feed, nqs, champs, isu), today)
    path = out_dir / "calendar.json"
    old = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"seasons": []}
    added, removed, changed = diff(old, new)
    total = sum(len(g["events"]) for s in new["seasons"] for g in s["groups"])
    report += [f"Sources OK. {total} events: " + ", ".join(f"{g['pill']} {len(g['events'])}" for g in new["seasons"][0]["groups"]), ""]
    for e in added:
        report.append(f"- **Added**: {e['name']} — {e['start']} → {e['end']}, {e['location']} ([source]({e['sourceUrl']}))")
    for e, ch in changed:
        report.append(f"- **Changed**: {e['name']} — " + "; ".join(f"{k}: {v[0]} → {v[1]}" for k, v in ch.items())
                      + f" ([source]({e['sourceUrl']}))")
    for e in removed:
        report.append(f"- **Removed**: {e['name']} — {e['start']} → {e['end']} (no longer in the official source)")
    needs_review = bool(old.get("seasons")) and (removed or len(changed) > MAX_AUTO_CHANGES) and not args.force
    if not (added or removed or changed):
        report.append("No changes against the published calendar.")
        if not old.get("seasons"):
            needs_review = False
    if needs_review:
        report += ["", "**Not published automatically**: removals or many changes need a human check. "
                       "Verify on the official pages, then run the workflow with `force`."]
    Path(args.report).write_text("\n".join(report) + "\n", encoding="utf-8")
    print("\n".join(report))
    if args.dry_run or needs_review or not (added or removed or changed):
        if args.dry_run:
            (out_dir / "calendar.preview.json").write_text(json.dumps(new, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        return 3 if needs_review else 0
    tmp = out_dir / "calendar.new.json"
    tmp.write_text(json.dumps(new, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    chk = subprocess.run([sys.executable, str(Path(__file__).with_name("validate.py")), str(tmp)], capture_output=True, text=True)
    if chk.returncode != 0:
        tmp.unlink()
        Path(args.report).write_text("\n".join(report + ["", "## Validation failed — nothing published", "", chk.stdout]) + "\n", encoding="utf-8")
        return 2
    tmp.replace(path)
    (out_dir / "calendar.ics").write_text(to_ics(new), encoding="utf-8", newline="")
    log.info("published %d events (sha %s)", total, hashlib.sha256(path.read_bytes()).hexdigest()[:12])
    return 0


if __name__ == "__main__":
    sys.exit(main())
