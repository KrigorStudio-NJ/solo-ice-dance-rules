"""Page index for the /resources search: every page of the Resources section, labelled with its rule system and
discipline, built from the same data the pages are built from (so titles and addresses cannot drift):

  ISU · Solo Ice Dance            build/isu-hub/dist/hub.html (hub cards: 5 categories, 7 Requirements v4.1 chapters, 12 Levels v5.0 chapters)
  USFS · Solo Dance Series 2027   build/usfs-solo-2027/content.py ALL_PAGES
  ISU · Ice Dance                 build/handbooks-2026-27/content.py PAGES
  USFS · Ice Dance tests          data/pattern-dances/<season>.json (34 dances) + the hub
  General                         tools and references listed on /resources

Synonyms (KEYWORDS) are written here by hand: the words people type for a page that its title does not contain
("moves in the field" and "MITF" for Skating Skills, "BPM" for the calculators). English only (owner decision).
"""
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))

ISU_SOLO, USFS_SOLO = ("isu", "ISU · Solo Ice Dance"), ("usfs", "USFS · Solo Dance Series 2027")
ISU_ICE, USFS_ICE, GEN = ("isu", "ISU · Ice Dance"), ("usfs", "USFS · Ice Dance tests"), ("gen", "General")

KEYWORDS = {
    "/official-documents": "pdf documents library handbook rulebook official files download version",
    "/moves-in-the-field-diagrams": "moves in the field mitf mif skating skills tests patterns diagrams pre-preliminary preliminary pre-juvenile juvenile intermediate novice junior senior adult",
    "/adaptive-skating-moves-in-the-field": "adaptive moves in the field adaptive mitf adaptive skating skills special",
    "/timing-chart-for-skaters-choice": "skater's choice skaters choice timing chart tempo bpm beats sequence time maximum overall time music",
    "/skaters-choice-music-calculator": "music tempo calculator bpm tap tempo beats per minute skater's choice music check ice dance competition pattern dance test",
    "/usfs-solo-dance/music-calculator": "music tempo calculator bpm tap tempo solo dance series skater's choice shadow dance pde",
    "https://finder.krigorstudio.com/": "test session finder test sessions near me virtual in person usfs tests",
    "/introduction-to-figure-skating": "introduction beginner learn to skate disciplines freestyle singles pairs synchro showcase ice dance tests levels",
    "/pattern-dance-descriptions-charts": "pattern dances pattern dance diagrams test dances usfs tests tempo timing all dances",
    "/usfs-solo-dance": "usfs solo dance series sds 2027 handbook levels national solo dance final",
    "/solo-ice-dance-rules": "isu solo ice dance international rules requirements levels sov scale of values",
    "/ice-dance-handbooks": "isu ice dance handbooks judges referees technical panel officials",
}


# the page's own H1 where the label on /resources is shorter (build/skating-skills/dist)
TITLE = {
    "/moves-in-the-field-diagrams": "USFS Skating Skills Diagrams 2026–27 (formerly Moves in the Field)",
    "/adaptive-skating-moves-in-the-field": "Adaptive Skating Skills Diagrams 2026–27 (formerly Adaptive Moves in the Field)",
}
# small lift for the main page of a topic when several pages share the words (e.g. "moves in the field", "bpm")
BOOST = {"/moves-in-the-field-diagrams": 4, "/timing-chart-for-skaters-choice": 2, "/skaters-choice-music-calculator": 2}


def _key(s):
    return html.unescape(s).replace("’", "'")


def _isu_solo():
    s = open(os.path.join(ROOT, "build", "isu-hub", "dist", "hub.html"), encoding="utf-8").read()
    out = []
    for href, inner in re.findall(r'<li class="ks-rules-card[^"]*"><a href="([^"]+)">(.*?)</a>', s, re.S):
        t = re.search(r'card-title">([^<]*)<', inner)
        f = re.search(r'card-facts">([^<]*)<', inner)
        out.append((_key(t.group(1)), href, ISU_SOLO, _key(f.group(1)) if f else ""))
    return out


def _module(path, name):
    sys.path.insert(0, path)
    try:
        sys.modules.pop(name, None)
        return __import__(name)
    finally:
        sys.path.pop(0)
        sys.modules.pop(name, None)


def _usfs_solo():
    c = _module(os.path.join(ROOT, "build", "usfs-solo-2027"), "content")
    return [(p["title"], "/usfs-solo-dance/" + p["slug"], USFS_SOLO, re.sub(r"<[^>]+>", "", p.get("lead") or "")) for p in c.ALL_PAGES]


def _handbooks():
    c = _module(os.path.join(ROOT, "build", "handbooks-2026-27"), "content")
    return [(p["title"], "/ice-dance-handbooks/" + p["slug"], ISU_ICE, p["short"] + " " + re.sub(r"<[^>]+>", "", p.get("lead") or "")) for p in c.PAGES]


def _dances(season):
    d = json.load(open(os.path.join(ROOT, "data", "pattern-dances", season + ".json"), encoding="utf-8"))
    out = []
    for x in d["dances"]:
        rhythm = next((v for k, v in x["fields"] if k == "MUSIC RHYTHM"), "")
        lvl = x["level"]
        sub = "%s pattern dance · %s" % ("International" if lvl == "International" else "USFS " + lvl, rhythm)
        out.append((x["name"], "/" + x["slug"], USFS_ICE, sub + " · diagram, steps, timing, music"))
    return out


def build(groups, season="2026-27"):
    """groups: the GROUPS list of build.py (hubs and tools on /resources)."""
    entries = []
    for gid, _, _, cards, links in groups:
        for src, badge, t, url, facts, _docs in cards:
            entries.append((t, url, (src, badge), facts))
        for label, url, note in links:
            if any(url == e[1] for e in entries):
                continue
            sys_ = GEN if gid == "general" else (USFS_SOLO if url.startswith("/usfs-solo-dance") else
                                                 ISU_SOLO if url.startswith("/solo-ice-dance-rules") else
                                                 ISU_ICE if url.startswith("/ice-dance-handbooks") else GEN)
            entries.append((label, url, sys_, note))
    for part in (_isu_solo(), _usfs_solo(), _handbooks(), _dances(season)):
        for e in part:
            if not any(e[1] == x[1] for x in entries):
                entries.append(e)
    out = []
    for t, url, (src, badge), sub in entries:
        e = {"t": TITLE.get(url, t), "u": url, "s": src, "b": badge, "d": sub, "k": KEYWORDS.get(url, "")}
        if url in BOOST:
            e["w"] = BOOST[url]
        out.append(e)
    return out


JS = r"""<script>
(function () {
  /* /resources: pages of the whole Resources section, matched as the visitor types into the one search box.
     The Solo Ice Dance rules text below is the shared rules search (rules-hub.js), untouched. */
  var root = document.querySelector('[data-page="resources"]'); if (!root) return;
  var input = root.querySelector("#ks-rules-q"), box = root.querySelector(".ks-res-pages"), list = root.querySelector("#ks-res-plist"),
      st = root.querySelector("#ks-res-pstatus"), more = root.querySelector(".ks-res-pmore"), rh = root.querySelector(".ks-res-rh--rules");
  var P = []; try { P = JSON.parse(root.querySelector("#ks-res-pages-data").textContent); } catch (e) { return; }
  function norm(s) { return String(s).toLowerCase().replace(/[‘’`]/g, "'").replace(/'/g, "").replace(/[^a-z0-9]+/g, " ").trim(); }
  P.forEach(function (p) { p._t = norm(p.t); p._a = norm(p.t + " " + p.d + " " + p.k + " " + p.b); p._c = p._a.replace(/ /g, ""); });
  var LIMIT = 6, all = false, timer = null;
  function score(p, terms, phrase) {
    var s = 0;
    for (var i = 0; i < terms.length; i++) {
      var t = terms[i];
      if ((" " + p._t + " ").indexOf(" " + t) >= 0) s += 10;
      else if ((" " + p._a + " ").indexOf(" " + t) >= 0) s += 3;
      else if (t.length > 3 && p._c.indexOf(t) >= 0) s += 2;  /* "tenfox", "skaterschoice" */
      else return 0;
    }
    s += p.w || 0;
    if (phrase && p._t.indexOf(phrase) === 0) s += 30; else if (phrase && p._t.indexOf(phrase) >= 0) s += 15;
    else if (terms.length > 1 && p._a.indexOf(phrase) >= 0) s += 8;
    return s;
  }
  function render() {
    var q = norm(input.value || ""); list.innerHTML = "";
    rh.hidden = !q; box.hidden = !q; if (!q) return;
    var terms = q.split(" ").filter(Boolean);
    var hits = P.map(function (p) { return [score(p, terms, q), p]; }).filter(function (x) { return x[0] > 0; })
      .sort(function (a, b) { return b[0] - a[0] || a[1].t.localeCompare(b[1].t); }).map(function (x) { return x[1]; });
    st.textContent = hits.length ? hits.length + " page" + (hits.length === 1 ? "" : "s") : "No page title matches — see the rules text below.";
    (all ? hits : hits.slice(0, LIMIT)).forEach(function (p) {
      var li = document.createElement("li"), a = document.createElement("a"); a.href = p.u;
      if (/^https?:/.test(p.u)) a.rel = "noopener";
      var t = document.createElement("span"); t.className = "ks-rules-r-title";
      var b = document.createElement("span"); b.className = "ks-res-pb ks-res-pb--" + p.s; b.textContent = p.b; t.appendChild(b);
      t.appendChild(document.createTextNode(p.t));
      var m = document.createElement("span"); m.className = "ks-rules-r-meta"; m.textContent = p.d;
      a.appendChild(t); a.appendChild(m); li.appendChild(a); list.appendChild(li);
      a.addEventListener("click", function () { try { if (window.gtag) gtag("event", "select_content", { content_type: "resources_page", item_id: p.u, search_term: q.slice(0, 100) }); } catch (e) {} });
    });
    more.hidden = all || hits.length <= LIMIT; more.textContent = "Show all " + hits.length + " pages";
  }
  input.addEventListener("input", function () { all = false; clearTimeout(timer); timer = setTimeout(render, 120); });
  more.addEventListener("click", function () { all = true; render(); });
  if (input.value) render();
})();
</script>"""

CSS = (".ks-rules-hub .ks-res-rh{font-size:15px;font-weight:700;margin:16px 0 4px;letter-spacing:.01em}"
       ".ks-rules-hub .ks-res-rh span{font-weight:400;color:#555;margin-left:6px}"
       ".ks-rules-hub .ks-res-pb{display:inline-block;font-size:11px;font-weight:700;letter-spacing:.03em;text-transform:uppercase;border-radius:5px;padding:2px 6px;margin-right:8px;vertical-align:2px;color:#fff;background:#0F6E6A}"
       ".ks-rules-hub .ks-res-pb--usfs{background:#1F3A93}.ks-rules-hub .ks-res-pb--gen{background:#5C6670}"
       # own classes, styled like the rules results: rules-hub.js renders into the first .ks-rules-results/.ks-rules-status of the box
       ".ks-rules-hub .ks-res-pstatus{margin:4px 0 0;font-size:14px;color:var(--ks-rules-muted,#555)}"
       ".ks-rules-hub .ks-res-plist{list-style:none;margin:8px 0 0;padding:0;border:1px solid var(--ks-rules-border,#d9e2e4);border-radius:10px;overflow:hidden}"
       ".ks-rules-hub .ks-res-plist:empty{display:none}.ks-rules-hub .ks-res-plist li{margin:0}.ks-rules-hub .ks-res-plist li::before{content:none;display:none}"
       ".ks-rules-hub .ks-res-plist li+li{border-top:1px solid var(--ks-rules-border,#d9e2e4)}"
       ".ks-rules-hub .ks-res-plist a{display:block;padding:12px 16px;text-decoration:none;color:var(--ks-rules-text,#1a1a1a)}"
       ".ks-rules-hub .ks-res-plist a:hover,.ks-rules-hub .ks-res-plist a:focus-visible{background:var(--ks-rules-ice,#F3FAF9)}"
       ".ks-rules-hub .ks-res-pmore{margin-top:8px;font:inherit;font-size:14px;font-weight:600;color:#0F6E6A;background:none;border:1px solid #d9e2e4;border-radius:999px;padding:8px 14px;cursor:pointer}")


def html_block(groups, season="2026-27"):
    data = json.dumps(build(groups, season), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return '<script type="application/json" id="ks-res-pages-data">%s</script>%s' % (data, JS)
