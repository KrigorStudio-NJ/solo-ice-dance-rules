/* Skater's Choice timing chart — progressive enhancement: every value is already in the HTML table. */
(function () {
  "use strict";
  var root = document.querySelector("[data-ks-sc]:not([data-ks-sc-init])");
  if (!root) return;
  root.setAttribute("data-ks-sc-init", "1");
  document.documentElement.classList.add("ks-js");
  var $ = function (s, r) { return (r || root).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || root).querySelectorAll(s)); };
  var store = { get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
                set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) { /* private mode */ } } };
  var track = function (name, p) { try { if (window.gtag) window.gtag("event", name, p); } catch (e) { /* ignore */ } };

  /* ---------- language: EN text is the HTML; RU lives in data-ru / data-label-ru */
  var lang = "en";
  var i18nEls = $$("[data-ru]"), labelEls = $$("[data-label-ru]"), phEls = $$("[data-ph-ru]");
  i18nEls.forEach(function (el) { el.setAttribute("data-en", el.innerHTML); });
  labelEls.forEach(function (el) { el.setAttribute("data-label-en", el.getAttribute("data-label")); });
  phEls.forEach(function (el) { el.setAttribute("data-ph-en", el.getAttribute("placeholder")); });
  var UI = {
    en: { shown: function (n, t) { return "Showing <b>" + n + "</b> of <b>" + t + "</b> dances"; }, csv: "CSV exported" },
    ru: { shown: function (n, t) { return "Показано <b>" + n + "</b> из <b>" + t + "</b> танцев"; }, csv: "CSV сохранён" }
  };
  function setLang(l) {
    lang = l === "ru" ? "ru" : "en";
    i18nEls.forEach(function (el) { el.innerHTML = el.getAttribute(lang === "ru" ? "data-ru" : "data-en"); });
    labelEls.forEach(function (el) { el.setAttribute("data-label", el.getAttribute(lang === "ru" ? "data-label-ru" : "data-label-en")); });
    phEls.forEach(function (el) { el.setAttribute("placeholder", el.getAttribute(lang === "ru" ? "data-ph-ru" : "data-ph-en")); });
    $$(".sc-lang button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-lang") === lang)); });
    root.setAttribute("lang", lang);
    store.set("ks-sc-lang", lang);
    update();
  }

  /* ---------- tabs */
  var tabs = $$(".sc-tab"), panels = $$("[role=tabpanel]");
  function showTab(id, focus) {
    tabs.forEach(function (t) {
      var on = t.getAttribute("aria-controls") === id;
      t.setAttribute("aria-selected", String(on)); t.tabIndex = on ? 0 : -1; if (on && focus) t.focus();
    });
    panels.forEach(function (p) { p.hidden = p.id !== id; });
  }
  $(".sc-tabs").hidden = false;
  $$(".sc-panel-h").forEach(function (h) { h.classList.add("sc-tabbed"); });
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { showTab(t.getAttribute("aria-controls")); track("select_content", { content_type: "sc_tab", item_id: t.getAttribute("aria-controls") }); });
    t.addEventListener("keydown", function (e) {
      var d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0; if (!d) return;
      e.preventDefault(); showTab(tabs[(i + d + tabs.length) % tabs.length].getAttribute("aria-controls"), true);
    });
  });
  var hashPanel = location.hash && document.getElementById(location.hash.slice(1));
  showTab(hashPanel && hashPanel.getAttribute("role") === "tabpanel" ? hashPanel.id : panels[0].id);

  /* ---------- chart: search, type chips, sequences, sort */
  var tbody = $("#sc-rows"), rows = $$("#sc-rows > tr"), total = rows.length;
  var state = { q: "", type: "all", seq: "all", sort: "name" };
  var norm = function (s) { return String(s).toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "").replace(/[‐-―-]/g, " ").replace(/\s+/g, " ").trim(); };
  var secs = function (t) { var p = String(t).split(":"); return Number(p[0]) * 60 + Number(p[1]); };
  rows.forEach(function (r) { var lk = r.querySelector(".sc-links"); r._hay = norm(r.getAttribute("data-search") + " " + r.textContent.replace(lk ? lk.textContent : "", "")); });
  function match(r) {
    if (state.type !== "all" && r.getAttribute("data-type") !== state.type) return false;
    if (state.seq !== "all" && (" " + r.getAttribute("data-seq") + " ").indexOf(" " + state.seq + " ") < 0) return false;
    var q = norm(state.q); if (!q) return true;
    var toks = q.split(" ").filter(function (x) { return x && x !== "bpm"; });
    if (toks.length === 1 && /^\d{2,3}$/.test(toks[0])) return r.getAttribute("data-bpm") === toks[0];
    return toks.every(function (t) { return r._hay.indexOf(t) > -1; });
  }
  function key(r) {
    switch (state.sort) {
      case "bpm-asc": return [+r.getAttribute("data-bpm")];
      case "bpm-desc": return [-r.getAttribute("data-bpm")];
      case "time": return [secs(r.getAttribute("data-min"))];
      case "max": return [secs(r.getAttribute("data-max"))];
      default: return [];
    }
  }
  function update() {
    var shown = rows.filter(match);
    shown.sort(function (a, b) { var ka = key(a), kb = key(b); return (ka[0] || 0) - (kb[0] || 0) || a.getAttribute("data-name").localeCompare(b.getAttribute("data-name")); });
    rows.forEach(function (r) { r.hidden = true; });
    shown.forEach(function (r) { r.hidden = false; tbody.appendChild(r); });
    $("#sc-shown").innerHTML = UI[lang].shown(shown.length, total);
    $("#sc-empty").hidden = shown.length > 0;
    $(".sc-clear").hidden = !state.q;
  }
  var input = $("#sc-q"), tq = null;
  input.addEventListener("input", function () {
    state.q = input.value; update();
    clearTimeout(tq); tq = setTimeout(function () { if (state.q) track("search", { search_term: state.q, search_page: "skaters-choice" }); }, 900);
  });
  $(".sc-clear").addEventListener("click", function () { input.value = ""; state.q = ""; update(); input.focus(); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "/" && !/input|select|textarea/i.test((document.activeElement || {}).tagName || "")) { e.preventDefault(); showTab("sc-p-chart"); input.focus(); }
  });
  $$(".sc-chip").forEach(function (c) {
    c.addEventListener("click", function () {
      state.type = c.getAttribute("data-type");
      $$(".sc-chip").forEach(function (x) { x.setAttribute("aria-pressed", String(x === c)); }); update();
    });
  });
  $("#sc-seq").addEventListener("change", function (e) { state.seq = e.target.value; update(); });
  $("#sc-sort").addEventListener("change", function (e) { state.sort = e.target.value; update(); });
  $("#sc-reset").addEventListener("click", function () {
    state = { q: "", type: "all", seq: "all", sort: "name" }; input.value = "";
    $("#sc-seq").value = "all"; $("#sc-sort").value = "name";
    $$(".sc-chip").forEach(function (x) { x.setAttribute("aria-pressed", String(x.getAttribute("data-type") === "all")); }); update();
  });

  /* ---------- CSV of the visible rows: the same text as the verified table.
     Same columns as the Excel file; one column per number of sequences keeps columns narrow, and the source and
     version go into the file name instead of a long text row. A CSV has no page setup — the Excel file prints on one page. */
  $("#sc-csv").addEventListener("click", function () {
    var head = ["Dance", "Sequences", "Beats per sequence", "Tempo (BPM)", "Measures per sequence", "Min. sequence time", "Max. sequence time", "Max. overall 4 seq.", "Max. overall 3 seq.", "Max. overall 2 seq.", "Max. overall 1 seq."];
    var q = function (v) { return /[",;\n]/.test(String(v)) ? '"' + String(v).replace(/"/g, '""') + '"' : String(v); };
    var lines = [head.map(q).join(",")];
    rows.filter(function (r) { return !r.hidden; }).forEach(function (r) {
      var seqs = r.getAttribute("data-seq").split(" "), times = $$(".sc-ov dd", r).map(function (dd) { return dd.textContent.trim(); });
      var over = { "4": "", "3": "", "2": "", "1": "" };
      seqs.forEach(function (n, i) { over[n] = times[i] || ""; });
      lines.push([r.getAttribute("data-name"), seqs.join(" or "), r.getAttribute("data-beats"), r.getAttribute("data-bpm"),
        r.getAttribute("data-measures"), r.getAttribute("data-min"), r.getAttribute("data-max-seq"),
        over["4"], over["3"], over["2"], over["1"]].map(q).join(","));
    });
    var blob = new Blob(["\ufeff" + lines.join("\r\n") + "\r\n"], { type: "text/csv;charset=utf-8" });
    var a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = "USFS Skaters Choice Timing Chart v2.0 2026-10-30.csv";
    document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
    track("select_content", { content_type: "sc_csv", item_id: String(lines.length - 1) });
  });

  $("#sc-xlsx").addEventListener("click", function () { track("select_content", { content_type: "sc_xlsx", item_id: "all" }); });

  /* ---------- sticky offsets under the Squarespace header */
  function offsets() {
    var h = document.querySelector(".Header, #header, header.Header, .header");
    var top = h && getComputedStyle(h).position === "fixed" ? h.getBoundingClientRect().height : 0;
    root.style.setProperty("--ks-sc-top", top + "px");
    var tools = $(".sc-tools");
    root.style.setProperty("--ks-sc-thead", (top + (tools && getComputedStyle(tools).position === "sticky" ? tools.offsetHeight : 0)) + "px");
  }
  offsets(); window.addEventListener("resize", offsets);

  $$(".sc-lang button").forEach(function (b) { b.addEventListener("click", function () { setLang(b.getAttribute("data-lang")); track("rules_language", { language: lang, page: "skaters-choice" }); }); });
  setLang(store.get("ks-sc-lang") || "en");

  /* ---------- a link to one dance row (#sc-<dance>, from the pattern dance pages): bring it below the sticky
     search bar and table header, which the browser's own jump does not know about */
  function toRow() {
    var r = location.hash && document.getElementById(location.hash.slice(1));
    if (r && r.tagName === "TR" && !r.hidden) setTimeout(function () { offsets(); r.scrollIntoView({ block: "start" }); }, 250);
  }
  toRow(); window.addEventListener("hashchange", toRow);
})();
