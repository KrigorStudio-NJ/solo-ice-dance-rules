#!/usr/bin/env python3
"""Acuity → data/classes/classes.json for the site block «Upcoming classes» (ks-classes v1).

Owner rule (24.12.2026): the block shows only bookable classes. This collector lists
public class sessions with a future start and free spots. Credentials come only from the
environment (GitHub secrets ACUITY_USER_ID / ACUITY_API_KEY) and are never printed.

Exit codes: 0 ok (file written or unchanged), 2 API/auth error (file untouched).
"""
import base64, datetime as dt, html, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

API = "https://acuityscheduling.com/api/v1/"
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "data", "classes", "classes.json")
BOOK = "https://krigorstudio.as.me/schedule.php?appointmentType={id}"
MONTHS_AHEAD = 3            # current month + 2 next
GENERIC_CAL = re.compile(r"^krigor\s*studio(\s*coaches)?\s*\d*$", re.I)   # service calendars, not coach names
REFRESH_HOURS = 12          # rewrite an unchanged list at most every 12 h (widget hides data older than 48 h)


def clean(v):
    """Acuity stores some text HTML-escaped (e.g. '&amp;'); return plain text."""
    return html.unescape(str(v or "")).strip()


def desc_field(desc, label):
    """Value of a 'Label: ...' line in the appointment type description (owner-written), else None."""
    m = re.search(r"(?im)^\s*" + label + r"\s*:\s*(.+?)\s*$", clean(desc))
    return m.group(1) if m else None


def log(*a):
    print(*a, file=sys.stderr)


def get(path, params=None, tries=3):
    uid, key = os.environ.get("ACUITY_USER_ID", "").strip(), os.environ.get("ACUITY_API_KEY", "").strip()
    if not uid or not key:
        raise SystemExit(log("ACUITY_USER_ID / ACUITY_API_KEY are not set") or 2)
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    auth = base64.b64encode(f"{uid}:{key}".encode()).decode()
    req = urllib.request.Request(url, headers={"Authorization": "Basic " + auth, "Accept": "application/json",
                                               "User-Agent": "KrigorStudio-site-classes/1"})
    for i in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                raise SystemExit(log(f"Acuity auth error {e.code} on {path}") or 2)
            if e.code >= 500 or e.code == 429:
                time.sleep(5 * (i + 1)); continue
            raise SystemExit(log(f"Acuity HTTP {e.code} on {path}") or 2)
        except (urllib.error.URLError, TimeoutError) as e:
            log(f"network error on {path}: {e}"); time.sleep(5 * (i + 1))
    raise SystemExit(log(f"Acuity unreachable: {path}") or 2)


def months(n):
    d = dt.date.today().replace(day=1)
    for _ in range(n):
        yield d.strftime("%Y-%m")
        d = (d + dt.timedelta(days=32)).replace(day=1)


def main():
    types = {t["id"]: t for t in get("appointment-types") if isinstance(t, dict)}
    cals = {c["id"]: c for c in get("calendars") if isinstance(c, dict)}
    now = dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=30)
    out, seen = [], set()
    for m in months(MONTHS_AHEAD):
        for c in get("availability/classes", {"month": m, "includeUnavailable": "false"}):
            t = types.get(c.get("appointmentTypeID"), {})
            if t.get("private") or t.get("active") is False:            # hidden / inactive types never shown
                continue
            try:
                start = dt.datetime.fromisoformat(c["time"])
            except Exception:
                continue
            left = c.get("slotsAvailable")
            if start <= now or (isinstance(left, int) and left <= 0):
                continue
            k = (c.get("id"), c["time"])
            if k in seen:
                continue
            seen.add(k)
            cal = cals.get(c.get("calendarID"), {})
            price = c.get("price") or t.get("price")
            try:
                price = float(price); price = int(price) if price.is_integer() else round(price, 2)
            except (TypeError, ValueError):
                price = None
            out.append({
                "name": clean(c.get("name") or t.get("name")),
                "coach": desc_field(t.get("description"), "Coaches?") or
                         (lambda n: None if GENERIC_CAL.match(n) else (n or None))(clean(c.get("calendar") or cal.get("name"))),
                "start": start.astimezone(dt.timezone.utc).isoformat().replace("+00:00", "Z"),
                "duration": c.get("duration") or t.get("duration"),
                "place": (cal.get("location") or "").strip() or None,
                "price": price or None,
                "priceLabel": desc_field(t.get("description"), "Price"),
                "spotsLeft": left if isinstance(left, int) else None,
                "category": t.get("category") or None,
                "url": BOOK.format(id=c.get("appointmentTypeID")),
            })
    out.sort(key=lambda x: x["start"])
    old = {}
    try:
        old = json.load(open(OUT))
    except Exception:
        pass
    fresh = old.get("updated") and (dt.datetime.now(dt.timezone.utc) -
             dt.datetime.fromisoformat(old["updated"].replace("Z", "+00:00"))) < dt.timedelta(hours=REFRESH_HOURS)
    if old.get("classes") == out and fresh:
        log(f"unchanged: {len(out)} classes"); return 0
    data = {"updated": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
            "source": "Acuity Scheduling (krigorstudio.as.me)", "classes": out}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")
    log(f"written: {len(out)} classes ({len(types)} appointment types, {len(cals)} calendars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
