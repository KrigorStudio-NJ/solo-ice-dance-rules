#!/usr/bin/env python3
"""Validate data/calendar/calendar.json (adapted from the owner's package, tools/validate_calendar.py).
Exit 0 = valid, 1 = problems (printed)."""
import json
import sys
from datetime import date, timedelta
from pathlib import Path


def d(v):
    try:
        return date.fromisoformat(v)
    except Exception:  # noqa: BLE001
        return None


def main(argv):
    path = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parents[2] / "data" / "calendar" / "calendar.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        print(f"INVALID: cannot parse {path}: {exc}")
        return 1
    err, ids, total = [], set(), 0
    if not (data.get("meta") or {}).get("updatedAt"):
        err.append("meta.updatedAt is required")
    for s in data.get("seasons") or []:
        for g in s.get("groups") or []:
            if g.get("status") not in ("confirmed", "pending"):
                err.append(f"group {g.get('id')}: bad status")
            if g.get("status") == "pending" and (g.get("events") or not g.get("pendingNote")):
                err.append(f"group {g.get('id')}: pending groups need a note and no events")
            for e in g.get("events") or []:
                total += 1
                lab = f"{g.get('id')} / {e.get('name')}"
                if not e.get("id") or e["id"] in ids:
                    err.append(f"{lab}: missing or duplicate id")
                ids.add(e.get("id"))
                a, b, x = d(e.get("start")), d(e.get("end")), d(e.get("endExclusive"))
                if not (a and b and x):
                    err.append(f"{lab}: dates must be ISO")
                    continue
                if b < a or (b - a).days > 14:
                    err.append(f"{lab}: implausible date range {a}..{b}")
                if x != b + timedelta(days=1):
                    err.append(f"{lab}: endExclusive must be end + 1 day")
                if not e.get("name") or not e.get("location"):
                    err.append(f"{lab}: name and location are required")
                if not str(e.get("sourceUrl", "")).startswith("https://"):
                    err.append(f"{lab}: every event needs an official https sourceUrl")
                if e.get("url") and not str(e["url"]).startswith(("http://", "https://")):
                    err.append(f"{lab}: bad url")
                if e.get("locationStatus") not in ("confirmed", "tbc"):
                    err.append(f"{lab}: bad locationStatus")
    if total < 40:
        err.append(f"only {total} events — refusing to publish")
    for e in err:
        print("INVALID: " + e)
    if not err:
        print(f"OK: {path} — {total} events")
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
