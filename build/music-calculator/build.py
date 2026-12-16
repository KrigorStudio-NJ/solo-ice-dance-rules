#!/usr/bin/env python3
"""Skater's Choice music tempo calculator 2026-27 -> dist/body.html (one Code Block for /skaters-choice-music-calculator).

General page (Resources > General, owner decision 4, 12 Dec 2026): the USFS Skater's Choice Pattern Dance Timing Chart
2026-27 is one document for Ice Dance and Solo Dance, so the dance data (tempo, beats per sequence, sequence-time window,
maximum overall time) comes from it only: data/skaters-choice/2026-27.json, verified cell by cell against the PDF
(build/skaters-choice/verify.py). The TEMPO TOLERANCE is different per discipline and is never carried from one to the other:
  * Ice Dance competitions  — USFS Rulebook 2026-27, rule 8031 B: +/- 2 BPM (no waltz exception in the rule).
  * Solo Dance Series 2027  — not here (owner decision 13 Dec 2026): the Solo calculator /usfs-solo-dance/music-calculator
                              uses the Solo Handbook V2 rules and diagrams (incl. Shadow Dance, Novice Paso Doble, PDE sections);
                              this page links to it.
  * Pattern dance tests     — Rulebook rule 8224: music must conform with the tempo in the dance description; the
                              judge-in-charge checks it (rule 4513). The Rulebook gives no BPM tolerance for tests,
                              so the calculator shows the difference and gives no verdict.
The sequence-time window and the maximum overall time are printed in the chart and checked as printed.
EN is the indexed HTML; RU sits in data-ru (switch on the page, same as the timing chart page).
?event=ice|test and ?dance=<id> preselect the event and the dance (links from the pattern dance pages, build/pdlinks.py);
the facts line links to the dance's Ice Dance test page (diagram and description) — the only discipline on this page.
Usage: python3 build/music-calculator/build.py
"""
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = json.load(open(os.path.join(ROOT, "data", "skaters-choice", "2026-27.json"), encoding="utf-8"))
SRC = DATA["source"]
URL = "https://krigorstudio.com/skaters-choice-music-calculator"
RULEBOOK_PDF = "https://dxbhsrqyrr690.cloudfront.net/sidearm.nextgen.sites/usafs.sidearmsports.com/documents/2026/8/13/2026-27_Rulebook.pdf"
HANDBOOK_PDF = "https://dxbhsrqyrr690.cloudfront.net/sidearm.nextgen.sites/usafs.sidearmsports.com/documents/2026/11/10/2027_Solo_Dance_Series_Handbook.pdf"
OUT = os.path.join(HERE, "dist")
sys.path.insert(0, os.path.join(ROOT, "build"))
import pdlinks  # noqa: E402
LINKS = pdlinks.chart_links([x["dance"] for x in DATA["dances"]])
e = html.escape
NAME = {"CHA CHA": "Cha Cha", "CHA CHA CONGELADO": "Cha Cha Congelado", "TEA-TIME FOXTROT": "Tea-Time Foxtrot",
        "WILLOW WALTZ (U.S.)": "Willow Waltz (U.S.)"}


def T(tag, en, ru, attrs=""):
    return '<%s%s data-ru="%s">%s</%s>' % (tag, attrs, e(ru, quote=True), en, tag)


def secs(s):
    if not s:
        return None
    m, _, r = s.rpartition(":")
    return round((int(m) if m else 0) * 60 + float(r), 2)


def data():
    out = []
    for r in DATA["dances"]:
        d = r["dance"]
        out.append({"id": re.sub(r"[^a-z0-9]+", "-", d.lower()).strip("-"), "name": NAME.get(d, d.title()), "bpm": r["bpm"],
                    "beats": r["beats_per_seq"], "meas": "%d × %d" % (r["measures"], r["beats_per_measure"]),
                    "tmin": secs(r["min_seq"]), "tmax": secs(r["max_seq"]), "waltz": "WALTZ" in d,
                    "ov": [[o["sequences"], secs(o["max_overall"])] for o in r["overall"]], "page": LINKS[d]["test"]})
    return out


EVENTS = [  # id, label en, label ru, tolerance (None = no tolerance in the rule), rule html en, rule html ru
    ("ice", "Ice Dance (couples) — competition", "Ice Dance (пары) — соревнования", "2",
     'USFS Rulebook 2026–27, <a href="%s#page=191" target="_blank" rel="noopener">rule 8031 B</a>: music may be ±2 beats per minute from the tempo in the dance description.' % RULEBOOK_PDF,
     'Рулбук USFS 2026–27, <a href="%s#page=191" target="_blank" rel="noopener">правило 8031 B</a>: музыка может отличаться от темпа в описании танца на ±2 удара в минуту.' % RULEBOOK_PDF),
    ("test", "Pattern dance test", "Тест по pattern dance", None,
     'USFS Rulebook 2026–27, <a href="%s#page=208" target="_blank" rel="noopener">rule 8224</a>: music must conform with the rhythm and tempo in the dance description; the judge-in-charge checks the tempo (<a href="%s#page=141" target="_blank" rel="noopener">rule 4513</a>). The Rulebook gives no BPM tolerance for tests.' % (RULEBOOK_PDF, RULEBOOK_PDF),
     'Рулбук USFS 2026–27, <a href="%s#page=208" target="_blank" rel="noopener">правило 8224</a>: музыка должна соответствовать ритму и темпу из описания танца; темп проверяет judge-in-charge (<a href="%s#page=141" target="_blank" rel="noopener">правило 4513</a>). Допуск в BPM для тестов в рулбуке не указан.' % (RULEBOOK_PDF, RULEBOOK_PDF)),
]

CSS = """<style>
/* The Adobe Fonts futura-pt kit has no Cyrillic: in RU use the hub font stack (as rules-hub.css does for [lang="ru"]) so Russian falls back to a sans face, not serif. */
.ks-rules-hub.ks-mc:lang(ru),.ks-rules-hub.ks-mc:lang(ru) *{font-family:futura-pt,"Futura PT","Avenir Next","Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
.ks-mc .ks-mc-lang{display:inline-flex;border:1px solid var(--ks-rules-border,#d9e2e4);border-radius:999px;overflow:hidden;margin-left:8px;vertical-align:middle}
.ks-mc .ks-mc-lang button{border:0;background:#fff;padding:6px 12px;font:inherit;font-size:13px;font-weight:700;cursor:pointer;color:#5C6366}
.ks-mc .ks-mc-lang button[aria-pressed=true]{background:#0F6E6A;color:#fff}
.ks-mc .ks-mc-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 16px}
.ks-mc .ks-mc-rule{font-size:14px;color:#5C6366;background:#F3FAF9;border-left:3px solid #0F6E6A;border-radius:0 8px 8px 0;padding:8px 12px;margin:10px 0 14px}
.ks-mc .ks-calc-info{background:#EEF3F6;color:#24323A}
.ks-mc .ks-calc-v--info{color:#24323A}
.ks-mc .ks-mc-rules{list-style:none;margin:0;padding:0}
.ks-mc .ks-mc-rules li{margin:0;padding:12px 4px;border-top:1px solid #eef2f3}
.ks-mc .ks-mc-rules li::before{content:none;display:none}
.ks-mc .ks-mc-rules b{display:block;margin-bottom:2px}
.ks-mc .ks-mc-steps{margin:0;padding-left:22px}
.ks-mc .ks-mc-steps li{margin:0 0 8px}
@media (max-width:640px){.ks-mc .ks-mc-grid{grid-template-columns:minmax(0,1fr)}}
</style>"""

JS = r"""<script>
(function () {
  "use strict";
  var root = document.querySelector("[data-ks-mc]:not([data-ks-mc-init])"); if (!root) return;
  root.setAttribute("data-ks-mc-init", "1");
  var $ = function (s) { return root.querySelector(s); }, $$ = function (s) { return Array.prototype.slice.call(root.querySelectorAll(s)); };
  var store = { get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } }, set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} } };
  var track = function (n, p) { try { if (window.gtag) window.gtag("event", n, p); } catch (e) {} };
  var D = JSON.parse($(".ks-mc-data").textContent), EV = JSON.parse($(".ks-mc-events").textContent);
  var evSel = $("#ks-mc-event"), dSel = $("#ks-mc-dance"), qSel = $("#ks-mc-seqs"), facts = $(".ks-calc-facts"), rule = $(".ks-mc-rule"), out = $(".ks-calc-out");
  var bpmIn = $("#ks-mc-bpm"), secIn = $("#ks-mc-sec"), tapBtn = $(".ks-calc-tap"), mode = "bpm", taps = [], tapBpm = null, lang = "en", sent = {};
  var TX = {
    en: { bpm: "BPM", beats: "beats per sequence", seq: "sequence", ov: "max overall", diag: "chart",
      tempo: "Tempo", within: "within", allowed: "allowed", fast: "too fast", slow: "too slow", seqt: "Sequence time", inside: "inside the chart window", shorter: "shorter than the chart window", longer: "longer than the chart window", edge: "on the edge of the window — very close timing goes to the athlete, but leave a margin",
      left: "left for the introduction and ending (max overall", over: "over the maximum overall time", fits: "Fits the chart and the tempo rule", nofit: "Does not fit — adjust the tempo",
      testv: "Tests: no BPM tolerance in the Rulebook — compare with the stated tempo", diff: function (x, b) { return x === 0 ? "exactly the stated tempo " + b : (x > 0 ? "+" : "") + x + " BPM from the stated tempo " + b; },
      chk: "Check the number you entered", rng: "Enter a tempo between 40 and 260 BPM.", seqHint: "Enter the time of one full sequence in seconds.", keep: "Keep tapping… ", taps: " taps", xseq: " × sequence = " },
    ru: { bpm: "BPM", beats: "долей в последовательности", seq: "последовательность", ov: "макс. общее", diag: "таблица",
      tempo: "Темп", within: "в пределах", allowed: "допустимо", fast: "слишком быстро", slow: "слишком медленно", seqt: "Время последовательности", inside: "внутри окна из таблицы", shorter: "короче окна из таблицы", longer: "длиннее окна из таблицы", edge: "на границе окна — при очень близком времени решение в пользу спортсмена, но оставьте запас",
      left: "остаётся на вступление и окончание (макс. общее", over: "больше максимального общего времени", fits: "Подходит по таблице и по правилу темпа", nofit: "Не подходит — поправьте темп",
      testv: "Тесты: допуск в BPM в рулбуке не указан — сравните с темпом из описания", diff: function (x, b) { return x === 0 ? "точно темп из описания " + b : (x > 0 ? "+" : "") + x + " BPM от темпа из описания " + b; },
      chk: "Проверьте введённое число", rng: "Введите темп от 40 до 260 BPM.", seqHint: "Введите время одной полной последовательности в секундах.", keep: "Продолжайте… ", taps: " нажатий", xseq: " × последовательность = " } };
  function t() { return TX[lang]; }
  function f1(x) { return (Math.round(x * 10) / 10).toFixed(1); }
  function f2(x) { return (Math.round(x * 100) / 100).toFixed(2); }
  function sec(s) { var m = Math.floor(s / 60), r = s - m * 60; return m + ":" + (r < 10 ? "0" : "") + f1(r); }
  function sec2(s) { var m = Math.floor(s / 60), r = s - m * 60; return m + ":" + (r < 10 ? "0" : "") + f2(r); }
  function mm(s) { var m = Math.floor(s / 60), r = Math.round(s - m * 60); return m + ":" + (r < 10 ? "0" : "") + r; }
  function esc(x) { return String(x).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function cur() { for (var i = 0; i < D.length; i++) if (D[i].id === dSel.value) return D[i]; return D[0]; }
  function ev() { for (var i = 0; i < EV.length; i++) if (EV[i].id === evSel.value) return EV[i]; return EV[0]; }
  function tol(d, e) { return e.tol === null ? null : (e.tol === "2/3" ? (d.waltz ? 3 : 2) : +e.tol); }
  function fillSeqs() {
    var d = cur(), keep = qSel.value; qSel.innerHTML = d.ov.map(function (o) { return '<option value="' + o[0] + '">' + o[0] + " × · " + mm(o[1]) + "</option>"; }).join("");
    if (keep && d.ov.some(function (o) { return String(o[0]) === keep; })) qSel.value = keep;
  }
  function showFacts() {
    var d = cur(), e = ev(), tl = tol(d, e);
    facts.innerHTML = "<b>" + esc(d.name) + "</b> · " + d.bpm + (tl !== null ? " ± " + tl : "") + " " + t().bpm + " · " + d.beats + " " + t().beats + " (" + d.meas + ") · " + t().seq + " " +
      (d.tmin ? sec(d.tmin) + " – " : "") + sec(d.tmax) + " · " + t().ov + " " + d.ov.map(function (o) { return o[0] + "× " + mm(o[1]); }).join(", ") +
      ' · <a href="' + d.page + '">' + (lang === "ru" ? "Схема и описание танца" : "Pattern diagram &amp; description") + "</a>";
    rule.innerHTML = e[lang === "ru" ? "ru" : "en"];
  }
  function verdict(bpm, typed) {
    var d = cur(), e = ev(), tl = tol(d, e);
    if (bpm === null || bpm === undefined || (isNaN(bpm) && !typed)) { out.innerHTML = ""; return; }
    if (!(bpm >= 40 && bpm <= 260)) { out.innerHTML = '<p class="ks-calc-v ks-calc-v--no">' + t().chk + '</p><p class="ks-calc-hint">' + (mode === "seq" ? t().seqHint : t().rng) + "</p>"; return; }
    var rows = [], s = d.beats * 60 / bpm, okT = true;
    if (tl === null) rows.push(["info", t().tempo + " " + f1(bpm) + " BPM", t().diff(Math.round((bpm - d.bpm) * 10) / 10, d.bpm)]);
    else { okT = Math.abs(bpm - d.bpm) <= tl + 1e-9; rows.push([okT, t().tempo + " " + f1(bpm) + " BPM", okT ? t().within + " " + d.bpm + " ± " + tl : (bpm > d.bpm ? t().fast : t().slow) + " — " + t().allowed + " " + (d.bpm - tl) + "–" + (d.bpm + tl)]); }
    var lo = d.tmin, hi = d.tmax, inW = (!lo || s >= lo - 0.005) && s <= hi + 0.005, close = !inW && ((lo && Math.abs(s - lo) <= 0.05) || Math.abs(s - hi) <= 0.05);
    var wtxt = (lo ? sec(lo) + "–" : "") + sec(hi);
    rows.push([tl === null ? "info" : (inW ? true : close ? "warn" : false), t().seqt + " " + sec2(s), inW ? t().inside + " " + wtxt : close ? t().edge : (s < lo ? t().shorter : t().longer) + " " + wtxt]);
    var n = +qSel.value, o = d.ov.filter(function (x) { return x[0] === n; })[0] || d.ov[0], sk = o[0] * s, left = o[1] - sk;
    rows.push([tl === null ? "info" : (left >= 8 ? true : left >= 0 ? "warn" : false), o[0] + t().xseq + mm(sk), left >= 0 ? mm(left) + " " + t().left + " " + mm(o[1]) + ")" : t().over + " " + mm(o[1])]);
    var ok = okT && inW && left >= 0, head = tl === null ? '<p class="ks-calc-v ks-calc-v--info">' + t().testv + "</p>" : '<p class="ks-calc-v ks-calc-v--' + (ok ? "ok" : "no") + '">' + (ok ? t().fits : t().nofit) + "</p>";
    out.innerHTML = head + "<ul>" + rows.map(function (r) {
      var c = r[0] === true ? "ok" : r[0] === "warn" ? "warn" : r[0] === "info" ? "info" : "no", ic = { ok: "✓", warn: "!", info: "i", no: "✕" }[c];
      return '<li class="ks-calc-' + c + '"><span aria-hidden="true">' + ic + "</span> <b>" + r[1] + "</b> — " + r[2] + "</li>"; }).join("") + "</ul>";
    var key = e.id + ":" + d.id + ":" + (ok ? 1 : 0); if (!sent[key]) { sent[key] = 1; track("select_content", { content_type: "music_calc_general", item_id: e.id + "/" + d.id, search_page: mode + (ok ? "_ok" : "_fail") }); }
  }
  function run() {
    showFacts();
    if (mode === "bpm") { var v = String(bpmIn.value).trim(); verdict(v ? parseFloat(v.replace(",", ".")) : NaN, !!v); }
    else if (mode === "seq") { var sv = String(secIn.value).trim(), x = parseFloat(sv.replace(",", ".")); verdict(sv ? (x > 0 ? cur().beats * 60 / x : -1) : NaN, !!sv); }
    else verdict(tapBpm, false);
  }
  function tap() {
    var now = performance.now(); if (taps.length && now - taps[taps.length - 1] > 2500) taps = [];
    taps.push(now); if (taps.length > 24) taps.shift();
    if (taps.length >= 4) tapBpm = (taps.length - 1) * 60000 / (taps[taps.length - 1] - taps[0]);
    tapBtn.textContent = taps.length < 4 ? t().keep + "(" + taps.length + ")" : f1(tapBpm) + " BPM · " + taps.length + t().taps; run();
  }
  $$("[data-mode]").forEach(function (b) { b.addEventListener("click", function () {
    mode = b.getAttribute("data-mode"); $$("[data-mode]").forEach(function (x) { x.setAttribute("aria-selected", String(x === b)); });
    $$("[data-pane]").forEach(function (p) { p.hidden = p.getAttribute("data-pane") !== mode; }); run(); }); });
  tapBtn.addEventListener("click", tap);
  document.addEventListener("keydown", function (k) { if (mode === "tap" && k.code === "Space" && !/INPUT|SELECT|TEXTAREA|BUTTON/.test((document.activeElement || {}).tagName || "")) { k.preventDefault(); tap(); } });
  $(".ks-calc-reset").addEventListener("click", function () { taps = []; tapBpm = null; tapBtn.textContent = tapBtn.getAttribute("data-label-" + lang); run(); });
  evSel.addEventListener("change", function () { store.set("ks-mc-event", evSel.value); run(); });
  dSel.addEventListener("change", function () { fillSeqs(); run(); });
  qSel.addEventListener("change", run); bpmIn.addEventListener("input", run); secIn.addEventListener("input", run);
  /* language */
  var i18n = $$("[data-ru]"); i18n.forEach(function (el) { el.setAttribute("data-en", el.innerHTML); });
  var opts = $$("option[data-ru-text]"); opts.forEach(function (o) { o.setAttribute("data-en-text", o.textContent); });
  function setLang(l) {
    lang = l === "ru" ? "ru" : "en"; i18n.forEach(function (el) { el.innerHTML = el.getAttribute("data-" + lang); });
    opts.forEach(function (o) { o.textContent = o.getAttribute("data-" + lang + "-text"); });
    if (!taps.length) tapBtn.textContent = tapBtn.getAttribute("data-label-" + lang);
    $$(".ks-mc-lang button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-lang") === lang)); });
    root.setAttribute("lang", lang); store.set("ks-sc-lang", lang); run();
  }
  $$(".ks-mc-lang button").forEach(function (b) { b.addEventListener("click", function () { setLang(b.getAttribute("data-lang")); }); });
  var q = (location.search.match(/[?&]event=(ice|test)/) || [])[1], sv = store.get("ks-mc-event"); evSel.value = q || (sv === "test" ? "test" : "ice");
  var qd = (location.search.match(/[?&]dance=([a-z0-9-]+)/) || [])[1];
  if (qd && D.some(function (x) { return x.id === qd; })) dSel.value = qd;
  fillSeqs(); setLang(store.get("ks-sc-lang") || "en");
})();
</script>"""


def build():
    pdf = SRC["pdf"]
    d = data()
    ev = [{"id": i, "tol": tl, "en": en_r, "ru": ru_r} for i, _, _, tl, en_r, ru_r in EVENTS]
    o = [CSS, '<div class="ks-rules-hub ks-mc" data-rules-hub data-ks-mc data-ks-section="music-calc" data-page="music-calculator" lang="en">']
    o.append('<nav class="ks-rules-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/resources">Resources</a></li>'
             '<li><a href="/resources#general">General</a></li><li aria-current="page">Music tempo calculator</li></ol></nav>')
    o.append('<header class="ks-rules-head"><span class="ks-src ks-src--usfs" data-short="USFS · Skater’s Choice">USFS · Skater’s Choice timing chart 2026–27</span>'
             + T("h1", "Skater’s Choice Music Tempo Calculator 2026–27", "Калькулятор темпа музыки Skater’s Choice 2026–27")
             + T("p", "Check Skater’s Choice pattern dance music before an event or a test: enter the BPM, tap the beat or time one sequence. "
                 "For Ice Dance (couples) competitions and pattern dance tests; dance data from the USFS timing chart. Solo Dance Series 2027 has its own rules — use the <a href=\"/usfs-solo-dance/music-calculator\">Solo calculator</a>.",
                 "Проверьте музыку Skater’s Choice для pattern dance до соревнования или теста: введите BPM, отстучите доли или засеките одну последовательность. "
                 "Для соревнований Ice Dance (пары) и тестов по pattern dance; данные танцев — из таблицы USFS. У Solo Dance Series 2027 свои правила — для них <a href=\"/usfs-solo-dance/music-calculator\">калькулятор Solo</a>.", ' class="ks-rules-lead"')
             + '<p class="ks-rules-head-meta">Source: <a href="%s" target="_blank" rel="noopener">%s</a>, %s, %s · %d dances'
               '<span class="ks-mc-lang" role="group" aria-label="Language"><button type="button" data-lang="en" aria-pressed="true">EN</button>'
               '<button type="button" data-lang="ru" aria-pressed="false" lang="ru">RU</button></span></p></header>'
             % (e(pdf), e(SRC["title"]), e(SRC["version"]), "October 30, 2026 (Final)", len(d)))
    o.append('<section class="ks-rules-block-sec" id="mc-tool">' + T("h2", "Check your music", "Проверьте музыку"))
    o.append('<div class="ks-calc">'
             '<script type="application/json" class="ks-mc-data">%s</script><script type="application/json" class="ks-mc-events">%s</script>'
             % (json.dumps(d, ensure_ascii=False).replace("</", "<\\/"), json.dumps(ev, ensure_ascii=False).replace("</", "<\\/")))
    o.append('<div class="ks-mc-grid"><div>' + T("label", "Your event", "Ваш старт", ' for="ks-mc-event"') + '<select id="ks-mc-event">'
             + "".join('<option value="%s" data-ru-text="%s">%s</option>' % (i, e(ru), e(en)) for i, en, ru, _, _, _ in EVENTS) + "</select>"
             + T("p", 'Solo Dance Series 2027? Use the <a href="/usfs-solo-dance/music-calculator">Solo calculator</a> — Handbook V2 rules, incl. Shadow Dance and PDE.',
                 'Solo Dance Series 2027? Вам нужен <a href="/usfs-solo-dance/music-calculator">калькулятор Solo</a> — по правилам Handbook V2, включая Shadow Dance и PDE.', ' class="ks-calc-hint"') + "</div>"
             '<div>' + T("label", "Dance", "Танец", ' for="ks-mc-dance"') + '<select id="ks-mc-dance">'
             + "".join('<option value="%s">%s</option>' % (x["id"], e(x["name"])) for x in d) + "</select></div>"
             '<div>' + T("label", "Sequences · max overall time", "Последовательности · макс. общее время", ' for="ks-mc-seqs"') + '<select id="ks-mc-seqs"></select></div></div>')
    o.append('<p class="ks-mc-rule" aria-live="polite"></p><p class="ks-calc-facts" aria-live="polite"></p>'
             '<div class="ks-calc-modes" role="tablist" aria-label="How to measure">'
             + T("button", "Enter BPM", "Ввести BPM", ' type="button" role="tab" data-mode="bpm" aria-selected="true"')
             + T("button", "Tap the beat", "Отстучать доли", ' type="button" role="tab" data-mode="tap" aria-selected="false"')
             + T("button", "Time one sequence", "Засечь последовательность", ' type="button" role="tab" data-mode="seq" aria-selected="false"') + "</div>"
             '<div class="ks-calc-pane" data-pane="bpm">' + T("label", "Beats per minute of your music", "Удары в минуту вашей музыки", ' for="ks-mc-bpm"')
             + '<input id="ks-mc-bpm" type="number" inputmode="decimal" min="40" max="260" step="0.1"></div>'
             '<div class="ks-calc-pane" data-pane="tap" hidden><button type="button" class="ks-calc-tap" data-label-en="Tap on every beat" data-label-ru="Нажимайте на каждую долю">Tap on every beat</button>'
             + T("p", "Tap at least 8 beats while the music plays (or press the space bar).", "Нажмите хотя бы 8 раз в такт музыке (или пробел).", ' class="ks-calc-hint"')
             + T("button", "Reset", "Сбросить", ' type="button" class="ks-calc-reset"') + "</div>"
             '<div class="ks-calc-pane" data-pane="seq" hidden>' + T("label", "Seconds for one sequence, from beat one to beat one of the next measure",
                                                                     "Секунды одной последовательности — от первой доли до первой доли следующего такта", ' for="ks-mc-sec"')
             + '<input id="ks-mc-sec" type="number" inputmode="decimal" min="1" max="200" step="0.01"></div>'
             '<div class="ks-calc-out" aria-live="polite"></div></div></section>')
    # rules per discipline
    o.append('<section class="ks-rules-block-sec" id="mc-rules">' + T("h2", "Which tempo rule applies", "Какое правило темпа применяется")
             + T("p", "The dance data is the same for every event; the allowed tempo difference is set by the rules of each discipline. We do not carry a rule from one discipline to the other.",
                 "Данные танцев одинаковы для всех стартов; допустимое отклонение темпа задают правила каждой дисциплины. Правило одной дисциплины на другую мы не переносим.", ' class="ks-res-intro"')
             + '<ul class="ks-mc-rules">' + "".join("<li>%s%s</li>" % (T("b", e(en), ru), T("span", en_r, ru_r)) for _, en, ru, _, en_r, ru_r in EVENTS)
             + "<li>%s%s</li>" % (T("b", "Solo Dance Series 2027", "Solo Dance Series 2027"),
                                  T("span", 'Its own Handbook rules (±2 BPM, ±3 for waltzes, p. 8) and diagrams — see the <a href="/usfs-solo-dance/music-calculator">Solo calculator</a>.',
                                    'Свои правила Handbook (±2 BPM, ±3 для вальсов, стр. 8) и схемы — см. <a href="/usfs-solo-dance/music-calculator">калькулятор Solo</a>.')) + "</ul>"
             + T("p", "The sequence-time windows in the chart are printed per dance and are checked as printed; tempo and sequence time are checked separately.",
                 "Окна времени последовательности в таблице напечатаны для каждого танца и проверяются как напечатано; темп и время последовательности проверяются отдельно.", ' class="ks-calc-hint"')
             + "</section>")
    steps = [
        ("Find the window", "Найдите окно", "Take the measures per sequence and the allowed sequence-time window from the chart or the Key Point diagram.",
         "Возьмите число тактов в последовательности и допустимое окно времени из таблицы или Key Point diagram."),
        ("Time one sequence", "Засеките одну последовательность", "Start on beat one of a measure, count the measures of one sequence, stop on beat one of the next measure.",
         "Старт на первой доле такта, отсчитайте такты одной последовательности, стоп на первой доле следующего такта."),
        ("Compare", "Сравните", "Compare the time with the window. Time the first sequence, so the check can be repeated if the timing seems off.",
         "Сравните время с окном. Засекайте первую последовательность — тогда проверку можно повторить, если темп вызывает сомнения."),
        ("Close call", "Если почти совпало", "If the timing is very close, the benefit goes to the athlete(s). The event referee may give a coach BPM feedback.",
         "Если время очень близко к границе, решение в пользу спортсмена. Рефери соревнования может сообщить тренеру о BPM."),
    ]
    o.append('<section class="ks-rules-block-sec" id="mc-how">' + T("h2", "How the referee checks the tempo", "Как рефери проверяет темп")
             + '<ol class="ks-mc-steps">' + "".join("<li>%s %s</li>" % (T("b", e(a), b), T("span", e(c), dd)) for a, b, c, dd in steps) + "</ol>"
             + T("p", 'Summary of the “BPM timing procedure” printed under the chart (<a href="%s#page=2" target="_blank" rel="noopener">PDF p. 2</a>); the PDF prevails. '
                 'The chart also notes: for Juvenile – Novice qualifying partnered dance specifications, refer to the referee timing marks on the domestic Key Point diagrams.' % e(pdf),
                 'Пересказ «BPM timing procedure» под таблицей (<a href="%s#page=2" target="_blank" rel="noopener">PDF стр. 2</a>); приоритет у PDF. '
                 'В таблице также сказано: для Juvenile – Novice qualifying partnered dance смотрите отметки рефери на национальных Key Point diagrams.' % e(pdf), ' class="ks-calc-hint"')
             + T("p", 'All dances in one table: <a href="/timing-chart-for-skaters-choice">Skater’s Choice timing chart 2026–27</a> (Excel and CSV).',
                 'Все танцы в одной таблице: <a href="/timing-chart-for-skaters-choice">Skater’s Choice timing chart 2026–27</a> (Excel и CSV).')
             + "</section>")
    o.append(T("p", "A planning aid by Krigor Studio, not an official USFS tool. The referee’s (or judge-in-charge’s) timing at the event decides. "
               "Krigor Studio is not affiliated with U.S. Figure Skating; the official documents always prevail.",
               "Вспомогательный инструмент Krigor Studio, не официальный инструмент USFS. Решает хронометраж рефери (или judge-in-charge) на месте. "
               "Krigor Studio не связана с U.S. Figure Skating; приоритет всегда у официальных документов.", ' class="ks-rules-disclaimer"'))
    o.append("</div>")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "@id": URL + "#app", "name": "Skater’s Choice Music Tempo Calculator 2026–27", "url": URL, "applicationCategory": "UtilitiesApplication",
         "operatingSystem": "Any (web browser)", "isAccessibleForFree": True, "inLanguage": ["en", "ru"],
         "description": "Checks Skater’s Choice pattern dance music against the USFS Skater’s Choice Pattern Dance Timing Chart 2026–27 (v2.0, Final, October 30, 2026) "
                        "with the tempo rule of the event: Ice Dance (couples) competitions (Rulebook rule 8031 B, ±2 BPM) and pattern dance tests (rule 8224, no BPM tolerance stated).",
         "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": "https://www.krigorstudio.com"},
         "isBasedOn": [{"@type": "CreativeWork", "name": SRC["title"] + " " + SRC["version"], "url": pdf},
                       {"@type": "CreativeWork", "name": "2026-27 U.S. Figure Skating Rulebook", "url": RULEBOOK_PDF},
                       ]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.krigorstudio.com/"},
                                                        {"@type": "ListItem", "position": 2, "name": "Resources", "item": "https://www.krigorstudio.com/resources"},
                                                        {"@type": "ListItem", "position": 3, "name": "Music tempo calculator", "item": URL}]}]}
    o.append('<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"))
    o.append(JS)
    os.makedirs(OUT, exist_ok=True)
    body = "\n".join(o)
    open(os.path.join(OUT, "body.html"), "w", encoding="utf-8").write(body)
    seo = {"page_title": "Skater’s Choice Music Tempo Calculator 2026–27 — Ice Dance & Tests",
           "slug": "skaters-choice-music-calculator",
           "seo_title": "Skater’s Choice Music Tempo Calculator 2026–27 — Ice Dance & Tests | Krigor Studio",
           "seo_description": "Check Skater’s Choice pattern dance music: BPM, tap tempo or one-sequence timing for 34 dances from the USFS 2026–27 timing chart, with the tempo rule for Ice Dance competitions or pattern dance tests."}
    json.dump(seo, open(os.path.join(OUT, "seo.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("dist/body.html", len(body), "dances", len(d))


if __name__ == "__main__":
    build()
