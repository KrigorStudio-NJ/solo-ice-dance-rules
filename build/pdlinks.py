"""One map from a dance name in the USFS Skater's Choice timing chart to our pages, shared by the builds of
the timing chart, the music calculator and the pattern dance pages, so the three link to each other the same way.

- test page:  /<slug> from data/pattern-dances/<season>.json (USFS Rulebook 2026-27 pattern dances, Ice Dance tests)
- Solo page:  /usfs-solo-dance/pattern-dances#pd-<slug> from build/usfs-solo-2027/dances.py (Solo Dance Series 2027),
              only where the Solo Handbook has that dance
- chart row:  /timing-chart-for-skaters-choice#sc-<id>; calculator option id = the same <id>

Names are matched on letters only ("TEN FOX" = "Ten-Fox", "WILLOW WALTZ (U.S.)" = "Willow Waltz");
every one of the 34 chart dances must match exactly one test page, or the build stops.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
CHART = "/timing-chart-for-skaters-choice"
CALC = "/skaters-choice-music-calculator"
HUB = "/pattern-dance-descriptions-charts"
SOLO = "/usfs-solo-dance/pattern-dances"


def key(name):
    return re.sub(r"[^a-z]", "", re.sub(r"\(u\.s\.\)", "", name.lower()))


def chart_id(name):
    """Row id in the timing chart without the 'sc-' prefix; also the calculator option value."""
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", name.lower())).strip("-")


def _tests(season):
    d = json.load(open(os.path.join(ROOT, "data", "pattern-dances", season + ".json"), encoding="utf-8"))
    return {key(x["name"]): x for x in d["dances"]}


def _solo():
    sys.path.insert(0, os.path.join(HERE, "usfs-solo-2027"))
    try:
        from dances import D
    finally:
        sys.path.pop(0)
    # base dances only: variations keep the base name before " — ", Shadow/PDE/Novice entries are separate slugs
    out = {}
    for x in D:
        if x["slug"] in ("tango-fiesta-shadow", "foxtrot-shadow", "paso-doble-novice"):
            continue
        out[key(re.split(r" — | \(", x["name"])[0])] = x["slug"]
    return out


def chart_links(chart_names, season="2026-27"):
    """{chart name: {"test": "/slug", "name": test page name, "solo": url or None, "id": chart id}}"""
    tests, solo = _tests(season), _solo()
    out = {}
    for n in chart_names:
        k = key(n)
        if k not in tests:
            raise SystemExit("pdlinks: no test page for chart dance %r" % n)
        out[n] = {"test": "/" + tests[k]["slug"], "name": tests[k]["name"], "id": chart_id(n),
                  "solo": ("%s#pd-%s" % (SOLO, solo[k])) if k in solo else None}
    if len({v["test"] for v in out.values()}) != len(out):
        raise SystemExit("pdlinks: two chart dances map to one test page")
    return out


def test_links(chart_names, season="2026-27"):
    """{test slug: {"row": chart url#row, "calc": calculator url with the dance preselected, "chart_name": n}}"""
    out = {}
    for n, v in chart_links(chart_names, season).items():
        out[v["test"].lstrip("/")] = {"row": "%s#sc-%s" % (CHART, v["id"]),
                                      "calc": "%s?event=test&dance=%s" % (CALC, v["id"]), "chart_name": n}
    return out
