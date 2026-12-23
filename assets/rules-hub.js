/* Krigor Studio — Solo Ice Dance Rules Hub. Progressive enhancement only: every rule is in the HTML already. */
(function () {
  "use strict";
  /* base URL of this release (…/solo-ice-dance-rules@<commit>/), used to load translations of the same version */
  var SELF = (document.currentScript && document.currentScript.src) || "";
  var BASE = SELF.replace(/assets\/rules-hub(\.min)?\.js(\?.*)?$/, "");
  /* pages that have a Russian translation in data/i18n/<page>.ru.json */
  var I18N_PAGES = { "twizzles": 1, "basic-principles": 1, "pattern-dance-elements": 1, "dance-spins": 1, "dance-edge-elements": 1, "step-sequences": 1, "one-foot-turns": 1, "choreographic-elements": 1, "creative-dance-element": 1, "falls-illegal-elements": 1, "appendix-a": 1, "appendix-b": 1, "competition-requirements": 1, "novice-requirements": 1, "junior-requirements": 1, "senior-requirements": 1, "goe-program-components": 1, "deductions-symbols": 1, "pattern-dance-diagrams": 1, "basic-novice": 1, "intermediate-novice": 1, "advanced-novice": 1, "junior": 1, "senior": 1,
    /* ISU Ice Dance Handbooks 2026/27 (/ice-dance-handbooks) */
    "hb-calling-procedures": 1, "hb-code-of-ethics": 1, "hb-competition-quick-reference": 1, "hb-deductions-symbols": 1, "hb-event-referee": 1, "hb-goe-evaluation": 1, "hb-junior-senior-overview": 1, "hb-novice-overview": 1, "hb-novice-pattern-dances": 1, "hb-program-components": 1, "hb-technical-panel-code-of-ethics": 1,
    /* USFS Solo Dance Series 2027 (/usfs-solo-dance) */
    "usfs-pre-juvenile": 1, "usfs-juvenile": 1, "usfs-intermediate": 1, "usfs-novice": 1, "usfs-junior": 1, "usfs-senior": 1, "usfs-whats-new-2027": 1, "usfs-general-information": 1, "usfs-pattern-dance-events": 1, "usfs-shadow-dance": 1, "usfs-combined-events": 1, "usfs-technical-rules": 1, "usfs-officials": 1, "usfs-pattern-dances": 1, "usfs-music-calculator": 1, "usfs-isu-vs-usfs": 1, "usfs-glossary": 1, "usfs-variation-dances": 1, "usfs-hickory-hoedown-variation": 1, "usfs-european-waltz-variation": 1, "usfs-tango-variation": 1, "usfs-blues-variation": 1, "usfs-quickstep-variation": 1, "usfs-midnight-blues-variation": 1, "usfs-rhythm-blues": 1, "usfs-dutch-waltz": 1, "usfs-swing-dance": 1, "usfs-cha-cha": 1, "usfs-ten-fox": 1, "usfs-fourteenstep": 1, "usfs-rocker-foxtrot": 1, "usfs-paso-doble": 1, "usfs-viennese-waltz": 1, "usfs-silver-samba": 1, "usfs-tango-fiesta": 1, "usfs-foxtrot": 1, "usfs-paso-doble-novice": 1, "usfs-westminster-waltz": 1, "usfs-golden-waltz": 1, "usfs-tango-canasta": 1, "usfs-tango-fiesta-shadow": 1, "usfs-willow-waltz": 1, "usfs-foxtrot-shadow": 1, "usfs-american-waltz": 1, "usfs-starlight-waltz": 1, "usfs-argentine-tango": 1, "usfs-tea-time-foxtrot": 1 };

  function init() {
    var roots = document.querySelectorAll("[data-rules-hub]:not([data-ks-init])");
    if (roots.length) { try { skipLink(roots[0]); } catch (e) { warn(e); } }
    for (var i = 0; i < roots.length; i++) {
      var root = roots[i];
      root.setAttribute("data-ks-init", "1");
      try { sourceBadge(root); } catch (e) { warn(e); }
      try { copyLinks(root); } catch (e) { warn(e); }
      try { toc(root); } catch (e) { warn(e); }
      try { filters(root); } catch (e) { warn(e); }
      try { tableViews(root); } catch (e) { warn(e); }
      try { pairPenalties(root); } catch (e) { warn(e); }
      try { tableCards(root); } catch (e) { warn(e); }
      try { scrollHints(root); } catch (e) { warn(e); }
      try { zoomFigures(root); } catch (e) { warn(e); }
      try { pageSearch(root); } catch (e) { warn(e); }
      try { crossLinks(root); } catch (e) { warn(e); }
      try { provenance(root); } catch (e) { warn(e); }
      if (root.hasAttribute("data-ks-mitf")) { try { mitfHub(root); } catch (e) { warn(e); } }
      try { search(root); } catch (e) { warn(e); }
      try { i18n(root); } catch (e) { warn(e); }
      try { musicCalc(root); } catch (e) { warn(e); }
      try { srcBadge(root); } catch (e) { warn(e); }
      try { headLayout(root); } catch (e) { warn(e); }
    }
  }
  /* ---------- v2.16 tables on phones: one card per row (title + label/value grid), 2-column tables as compact
     name → value lists, a row filter on long tables. Values are never moved or rewritten: the script only adds classes
     and a filter box, so the verified HTML stays the single source (also for SEO, AI crawlers and print). */
  function tableCards(root) {
    var lang = function () { var m = root.getAttribute("data-ks-lang") || "en"; return m === "en" ? "en" : "ru"; };
    /* translated cells hold both versions (.ks-i18n-o original + .ks-i18n-t Russian); labels and the short/long
       measure use only the version on screen */
    var visText = function (el) {
      var ru = lang() === "ru", x = el.cloneNode(true);
      if (x.querySelector(".ks-i18n-o, .ks-i18n-t")) {
        x.querySelectorAll(ru ? ".ks-i18n-o" : ".ks-i18n-t").forEach(function (n) {
          /* keep the original where no translation sits next to it */
          if (ru && !(n.nextElementSibling && n.nextElementSibling.classList.contains("ks-i18n-t"))) return;
          n.remove();
        });
      }
      return x.textContent.replace(/\s+/g, " ").trim();
    };
    /* plain tables with a header row (e.g. who acts on each deduction) get the same cards: the label of each value is
       its column header, copied at run time (and again after a language switch) */
    var autos = [];
    root.querySelectorAll("table.ks-rules-table:not(.ks-rules-table--cards):not(.ks-rules-goe):not(.ks-rules-kv):not(.ks-rules-table--single)").forEach(function (table) {
      if (table.closest(".ks-tview")) return;
      var all = Array.prototype.slice.call(table.rows);
      var head = all.filter(function (r) { return r.classList.contains("ks-rules-thead-row") || r.parentNode.tagName === "THEAD"; })[0];
      if (!head && all[0] && Array.prototype.every.call(all[0].cells, function (c) { return c.tagName === "TH"; })) head = all[0];
      if (!head || head.cells.length < 2) return;
      if (Array.prototype.some.call(head.cells, function (c) { return (c.colSpan || 1) > 1; })) return;
      var body = all.filter(function (r) { return r !== head; });
      var regular = body.every(function (r) {
        return Array.prototype.every.call(r.cells, function (c) { return (c.rowSpan || 1) === 1 && (c.colSpan || 1) === 1; }) && r.cells.length === head.cells.length;
      });
      if (!regular || !body.length) return;
      head.classList.add("ks-rules-thead-row");
      table.classList.add("ks-rules-table--cards", "ks-t-auto");
      autos.push({ head: head, body: body });
    });
    /* v2.17 — tables the simple pass leaves out: merged cells (rowspan/colspan), row headers without a header row,
       grade grids. The script maps every cell to its grid column(s) and labels it from the header row; a cell that
       spans several columns is labelled with the range ("-5 … -1"); rows that share a merged first cell, and full-width
       note rows, are drawn as one card. As above, no value is moved or rewritten. */
    var mats = [];
    root.querySelectorAll("table.ks-rules-table:not(.ks-rules-table--cards):not(.ks-rules-kv):not(.ks-rules-table--single)").forEach(function (table) {
      if (table.closest(".ks-tview, .ks-sc")) return;
      var rows = Array.prototype.slice.call(table.rows); if (rows.length < 2) return;
      var occ = [];
      rows.forEach(function (r, ri) {
        var ci = 0; occ[ri] = occ[ri] || [];
        Array.prototype.forEach.call(r.cells, function (cell) {
          while (occ[ri][ci]) ci++;
          var rs = Math.min(cell.rowSpan || 1, rows.length - ri), cs = cell.colSpan || 1;
          for (var a = 0; a < rs; a++) { occ[ri + a] = occ[ri + a] || []; for (var b = 0; b < cs; b++) occ[ri + a][ci + b] = cell; }
          cell._ksPos = { r: ri, c: ci, rs: rs, cs: cs }; ci += cs;
        });
      });
      var cols = Math.max.apply(null, occ.map(function (o) { return o.length; }));
      var first = rows[0];
      var hasHead = first.parentNode.tagName === "THEAD" || first.classList.contains("ks-rules-thead-row") ||
        (first.cells.length > 1 && Array.prototype.every.call(first.cells, function (c) { return c.tagName === "TH"; }));
      if (!hasHead && cols !== 2) return;
      var body = hasHead ? rows.slice(1) : rows;
      if (!body.length) return;
      var m = { table: table, head: hasHead ? first : null, body: body, occ: occ, cols: cols, off: hasHead ? 1 : 0, cells: [] };
      /* a header with empty cells next to filled ones (e.g. "Negative features | (GOE) | Positive features | (GOE)") has
         no row-title column: every cell gets a label, values under an empty header become small tags */
      m.titled = !hasHead || Array.prototype.every.call(first.cells, function (c, i) { return i === 0 || c.textContent.trim(); });
      if (hasHead) first.classList.add("ks-rules-thead-row");
      table.classList.add("ks-rules-table--cards", "ks-t-auto", "ks-t-m");
      if (!hasHead) table.classList.add("ks-t-pair");
      /* group id of each row = the row where its first-column cell starts */
      var gid = body.map(function (r, i) { var c0 = occ[i + m.off][0]; return c0 ? c0._ksPos.r : i + m.off; });
      /* rows grouped under a merged first cell: the second column names each row of the group (dance, segment,
         mark range), so it is shown as the row's sub-title */
      var grouped = m.titled && body.some(function (r, i) { var c0 = occ[i + m.off][0]; return c0 && c0._ksPos.r < i + m.off; });
      var subCol = grouped && cols > 2 && body.every(function (r, i) {
        var ri = i + m.off, c0 = occ[ri][0], c1 = occ[ri][1];
        if (c0 && c0._ksPos.cs === cols) return true;
        return c1 && c1._ksPos.r === ri && c1._ksPos.rs === 1 && c1._ksPos.cs === 1;
      });
      var groups = [], cur = null;
      body.forEach(function (r, i) {
        r.classList.add("ks-t-row");
        var ri = i + m.off, c0 = occ[ri][0];
        var note = c0 && c0._ksPos.r === ri && c0._ksPos.cs === cols;
        /* empty first cell + one cell over all other columns = a note on the row above */
        var lead = occ[ri][1];
        if (!note && c0 && c0._ksPos.r === ri && !c0.textContent.trim() && lead && lead._ksPos.r === ri && lead._ksPos.c === 1 && lead._ksPos.cs === cols - 1) {
          note = true; c0.classList.add("ks-c-empty"); lead.classList.add("ks-c-note");
        }
        var cont = c0 && c0._ksPos.r < ri;
        if (note) { r.classList.add("ks-t-note"); if (c0._ksPos.cs === cols) c0.classList.add("ks-c-note"); }
        if (cont) r.classList.add("ks-t-cont");
        if (!cur || !(note || cont)) { cur = [r]; groups.push(cur); } else cur.push(r);
        Array.prototype.forEach.call(r.cells, function (cell) {
          var p = cell._ksPos;
          if (cell.classList.contains("ks-c-note") || cell.classList.contains("ks-c-empty") && p.c === 0) return;
          if (p.c === 0 && m.titled) {
            cell.classList.add("ks-c-title");
            return;
          }
          if (p.c === 1 && subCol) { cell.classList.add("ks-c-sub"); return; }
          var info = { cell: cell, from: p.c, to: p.c + p.cs - 1, key: null };
          /* a merged cell over exactly the rows of its group belongs to the whole card: it is shown under the card title;
             any other merged cell names the rows it covers, from a column without merges */
          if (p.rs > 1) {
            var g0 = gid[p.r - m.off], gl = 0;
            gid.forEach(function (g) { if (g === g0) gl++; });
            if (g0 === p.r && gl === p.rs && grouped) { cell.classList.add("ks-c-grp"); p.rs = 1; }
          }
          if (p.rs > 1) {
            for (var k = 1; k < cols && !info.key; k++) {
              if (k >= p.c && k <= info.to) continue;
              var ok = true;
              for (var a = p.r; a < p.r + p.rs; a++) { var x = occ[a][k]; if (!x || x._ksPos.r !== a || x._ksPos.rs !== 1) { ok = false; break; } }
              if (ok) info.key = [occ[p.r][k], occ[p.r + p.rs - 1][k]];
            }
          }
          m.cells.push(info);
        });
      });
      groups.forEach(function (g) {
        if (g.length < 2) return;
        g.forEach(function (r, i) { r.classList.add(i === 0 ? "ks-g-first" : i === g.length - 1 ? "ks-g-last" : "ks-g-mid"); r._ksGroup = g; });
        /* v2.18: rows drawn as one card light up together */
        g.forEach(function (r) {
          r.addEventListener("pointerenter", function () { g.forEach(function (x) { x.classList.add("ks-hl"); }); });
          r.addEventListener("pointerleave", function () { g.forEach(function (x) { x.classList.remove("ks-hl"); }); });
        });
      });
      /* long descriptions in the first column (deductions) read as text, not as bold headings — decided per table */
      var tts = table.querySelectorAll(".ks-c-title"), longT = 0;
      tts.forEach(function (c) { if (c.textContent.replace(/\s+/g, " ").trim().length > 90 || c.querySelector("ul,ol,p + p")) longT++; });
      if (tts.length && longT / tts.length >= 0.3) tts.forEach(function (c) { c.classList.add("ks-c-lead"); });
      table._ksM = m;
      mats.push(m);
    });
    function matLabels() {
      mats.forEach(function (m) {
        var hl = function (c) { var h = m.head && m.occ[0][c]; return h ? visText(h) : ""; };
        m.cells.forEach(function (info) {
          var cell = info.cell, lab = "";
          if (m.head) {
            var a = hl(info.from), b = hl(info.to);
            lab = info.to > info.from && b && b !== a ? a + " … " + b : a;
            if (info.key) lab += (lab ? " · " : "") + visText(info.key[0]) + " … " + visText(info.key[1]);
            else if (!lab && info.from > 0 && !m.titled) cell.classList.add("ks-c-tag");
            if (!m.titled && info.from === 0 && !lab) lab = "";
          }
          cell.setAttribute("data-label", lab);
          var vt = visText(cell);
          cell.classList.toggle("ks-c-empty", !vt);
        });
      });
    }
    matLabels();
    function autoLabels() {
      autos.forEach(function (t) {
        t.body.forEach(function (r) {
          for (var c = 1; c < r.cells.length; c++) {
            var lab = visText(t.head.cells[c]);
            r.cells[c].setAttribute("data-label", lab);
            var vt = visText(r.cells[c]);
            r.cells[c].classList.toggle("ks-c-empty", !vt);
            if (/^[✔✓✗✘×]$/.test(vt)) r.cells[c].classList.add("ks-c-check");
          }
        });
      });
    }
    /* hand-built card tables carry English data-labels in the HTML; when the page shows Russian, the card labels
       follow the translated column header (same column index, header without colspans), and go back on English */
    function handLabels() {
      root.querySelectorAll("table.ks-rules-table--cards:not(.ks-t-auto)").forEach(function (table) {
        var head = table.querySelector("thead tr, tr.ks-rules-thead-row"); if (!head) return;
        var ru = lang() === "ru";
        Array.prototype.forEach.call(table.rows, function (r) {
          if (r === head || r.parentNode.tagName === "THEAD" || r.cells.length !== head.cells.length) return;
          for (var c = 0; c < r.cells.length; c++) {
            var cell = r.cells[c], h = head.cells[c];
            if (!cell.hasAttribute("data-label") || (h.colSpan || 1) > 1) continue;
            if (!cell.hasAttribute("data-ks-label0")) cell.setAttribute("data-ks-label0", cell.getAttribute("data-label"));
            var tr = ru && h.querySelector(".ks-i18n-t") ? visText(h) : "";
            cell.setAttribute("data-label", tr || cell.getAttribute("data-ks-label0"));
          }
        });
      });
    }
    autoLabels(); handLabels();
    new MutationObserver(function () { setTimeout(function () { autoLabels(); handLabels(); matLabels(); }, 0); }).observe(root, { attributes: true, attributeFilter: ["data-ks-lang"] });
    root.querySelectorAll("table.ks-rules-table--cards").forEach(function (table, ti) {
      if (table.hasAttribute("data-ks-cards")) return;
      table.setAttribute("data-ks-cards", "1");
      var rows = Array.prototype.filter.call(table.rows, function (r) {
        return !r.classList.contains("ks-rules-thead-row") && r.parentNode.tagName !== "THEAD";
      });
      if (!rows.length) return;
      var M = table._ksM;
      var cols = M ? M.cols : Math.max.apply(null, rows.map(function (r) { return r.cells.length; }));
      if (cols === 2) table.classList.add("ks-t-pair");
      /* value cells with their grid column (merged-cell tables: from the cell map; others: the cell index) */
      var vals = function (r) {
        var out = [];
        Array.prototype.forEach.call(r.cells, function (cell, i) {
          if (cell.classList.contains("ks-c-title") || cell.classList.contains("ks-c-sub") || cell.classList.contains("ks-c-note") || cell.classList.contains("ks-c-tag")) return;
          var c = M ? cell._ksPos.c : i;
          if (c > 0 || (M && !M.titled)) out.push({ cell: cell, c: c });
        });
        return out;
      };
      /* a column is "short" when nearly all its values are short: those sit two (or three) per line, the same way in
         every card; text, lists and notes take the full width */
      var isShort = function (cell) {
        var t = visText(cell);
        /* short = at most 26 characters and no word too long for half a card (Russian compounds) */
        return t.length <= 26 && !/\S{15,}/.test(t) && !cell.querySelector("ul,ol,p + p,.ks-rules-list");
      };
      if (!M) rows.forEach(function (r) { r.classList.add("ks-t-row"); if (r.cells[0]) r.cells[0].classList.add("ks-c-title"); });
      /* the short/dense layout depends on the text, so it is re-measured when the page language switches
         (Russian values are often longer than the English ones they replace) */
      function shortPass() {
        table.classList.remove("ks-t-dense");
        var shortCol = [];
        var n = [], k = [];
        rows.forEach(function (r) {
          vals(r).forEach(function (v) {
            if ((v.cell.colSpan || 1) !== 1 || !v.cell.textContent.trim()) return;
            n[v.c] = (n[v.c] || 0) + 1; if (isShort(v.cell)) k[v.c] = (k[v.c] || 0) + 1;
          });
        });
        for (var c0 = 0; c0 < cols; c0++) shortCol[c0] = n[c0] > 0 && (k[c0] || 0) / n[c0] >= 0.8;
        var cells = 0, short = 0;
        rows.forEach(function (r) {
          vals(r).forEach(function (v) {
            var cell = v.cell; cells++;
            cell.classList.remove("ks-c-s");
            if ((cell.colSpan || 1) > 1 || !cell.hasAttribute("data-label")) { cell.classList.add("ks-c-wide"); return; }
            if (shortCol[v.c] && isShort(cell)) { cell.classList.add("ks-c-s"); short++; }
          });
        });
        /* many short values per row (timing charts): three per line keeps long tables compact */
        if (cols >= 6 && cells && short / cells >= 0.9) table.classList.add("ks-t-dense");
      }
      shortPass();
      new MutationObserver(function () { setTimeout(shortPass, 0); }).observe(root, { attributes: true, attributeFilter: ["data-ks-lang"] });
      /* a filter for long tables (10+ rows) */
      if (rows.length < 10) return;
      var block = table.closest(".ks-rules-table-block") || table.parentNode;
      if (!block || block.querySelector(".ks-t-filter")) return;
      var id = "ks-tf-" + (block.id || ti);
      var box = document.createElement("div"); box.className = "ks-t-filter";
      box.innerHTML = '<label class="ks-t-filter-in"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg>' +
        '<span class="ks-sr">Filter rows</span><input type="search" id="' + id + '" autocomplete="off" spellcheck="false"></label>' +
        '<span class="ks-t-filter-n" role="status" aria-live="polite"></span>';
      var input = box.querySelector("input"), count = box.querySelector(".ks-t-filter-n");
      var norm = function (x) { return String(x).toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "").replace(/[‐-―−-]/g, " ").replace(/\s+/g, " ").trim(); };
      function texts() {
        input.placeholder = lang() === "ru" ? "Фильтр по таблице — например, Tango или 1:30" : "Filter this table — e.g. Tango or 1:30";
      }
      function apply() {
        var q = norm(input.value), toks = q ? q.split(" ") : [], shown = 0;
        /* rows drawn as one card (merged first cell, notes) are matched and shown together */
        var seen = [];
        rows.forEach(function (r) {
          var g = r._ksGroup || [r];
          if (seen.indexOf(g) > -1) return; seen.push(g);
          var hay = g._ksHay || (g._ksHay = norm(g.map(function (x) { return x.textContent; }).join(" ")));
          var ok = toks.every(function (t) { return hay.indexOf(t) > -1; });
          g.forEach(function (x) { x.hidden = !ok; }); if (ok) shown++;
        });
        count.textContent = q ? (lang() === "ru" ? shown + " из " + seen.length : shown + " of " + seen.length) : "";
      }
      input.addEventListener("input", function () { rows.forEach(function (r) { r._ksHay = null; if (r._ksGroup) r._ksGroup._ksHay = null; }); apply(); });
      texts(); block.insertBefore(box, block.firstChild);
      new MutationObserver(texts).observe(root, { attributes: true, attributeFilter: ["data-ks-lang"] });
    });
  }
  /* ---------- source badge: ISU pages get "ISU · International" (USFS pages carry their own badge in the HTML) */

  /* ---------- v2.18 discipline in every source badge (owner decision 2, 12 Dec 2026): "ISU · Ice Dance", "ISU · Solo Ice Dance",
     "USFS · Ice Dance tests", "USFS · Solo Dance Series 2027". Ice Dance and Solo Ice Dance are different disciplines. */
  /* page path: the canonical URL when there is one (same page under www./no-www, ?query, or a preview copy), else location */
  function pagePath() {
    var c = document.querySelector('link[rel="canonical"]'), p = location.pathname;
    try { if (c && c.href) p = new URL(c.href, location.href).pathname; } catch (e) { /* keep location */ }
    return p.replace(/\/+$/, "") || "/";
  }
  function discipline(root) {
    var sec = root.getAttribute("data-ks-section") || "", p = pagePath();
    if (sec === "handbooks" || /^\/ice-dance-handbooks/.test(p)) return { cls: "isu", full: "ISU · Ice Dance · Officials’ handbooks 2026/27", short: "ISU · Ice Dance" };
    if (sec === "usfs-solo" || /^\/usfs-solo-dance/.test(p)) return { cls: "usfs", full: "USFS · Solo Dance Series 2027 · National", short: "USFS · Solo Dance Series 2027" };
    if (sec === "pd") return { cls: "usfs", prefix: "USFS · Ice Dance tests", short: "USFS · Ice Dance tests" };
    if (sec === "isu" || /^\/solo-ice-dance-rules/.test(p)) return { cls: "isu", full: "ISU · Solo Ice Dance · International · 2026/27", short: "ISU · Solo Ice Dance", alt: 1 };
    return null;
  }
  /* ---------- v3 design layer: source badge (dot, short form on phones) + compact head meta row */
  function srcBadge(root) {
    var b = root.querySelector(".ks-rules-head > .ks-src, .ks-rules-hero > .ks-src"); if (!b || b.querySelector(".ks-src-full")) return;
    var ico = b.querySelector("[aria-hidden]"); if (ico) ico.remove();
    var full = b.textContent.replace(/\s+/g, " ").trim();
    var inHead = !!b.closest(".ks-rules-head"); /* hub pages only: the MITF/landing heroes carry other badges */
    var D = discipline(root), short = "";
    if (D && b.classList.contains("ks-src--" + D.cls)) {
      if (D.full) full = D.full; else if (D.prefix) full = full.replace(/^U\.S\. Figure Skating/, D.prefix);
      short = D.short;
    } else short = b.getAttribute("data-short") || (!inHead ? "" : b.classList.contains("ks-src--usfs") ? "USFS · 2027" : b.classList.contains("ks-src--isu") ? "ISU · 2026/27" : "");
    b.innerHTML = '<span class="ks-src-dot" aria-hidden="true"></span><span class="ks-src-full"></span>' + (short ? '<span class="ks-src-short" aria-hidden="true"></span>' : "");
    b.querySelector(".ks-src-full").textContent = full; if (short) b.querySelector(".ks-src-short").textContent = short;
  }
  function headLayout(root) {
    var head = root.querySelector(".ks-rules-head"); if (!head || head.querySelector(".ks-headmeta")) return;
    var h1 = head.querySelector("h1"), lead = head.querySelector(".ks-rules-lead"), meta = head.querySelector(".ks-rules-head-meta");
    var ui = head.querySelector(".ks-i18n-ui"), ps = null;  /* v2.20: no compact search in the head row */
    if (!h1 || (!ui && !ps)) return;
    var row = document.createElement("div"); row.className = "ks-headmeta";
    var tools = document.createElement("div"); tools.className = "ks-headmeta-tools";
    if (meta) row.appendChild(meta);
    if (ps && head.contains(ps)) tools.appendChild(ps);
    if (ui) {
      /* the switch goes in the row; its notes and status stay full width under it */
      var notes = document.createElement("div"); notes.className = "ks-headmeta-notes";
      Array.prototype.slice.call(ui.children).forEach(function (c) { if (!c.classList.contains("ks-i18n-switch")) notes.appendChild(c); });
      tools.appendChild(ui); row.appendChild(tools); row.appendChild(notes);
    } else row.appendChild(tools);
    (lead || h1).insertAdjacentElement("afterend", row);
  }
  function sourceBadge(root) {
    if (root.querySelector(".ks-src")) return;
    var head = root.querySelector(".ks-rules-head, .ks-rules-hero"); if (!head) return;
    var D = discipline(root) || { cls: "isu", full: "ISU · International · 2026/27", short: "ISU · 2026/27" };
    var season = head.querySelector(".ks-rules-season");
    var b = document.createElement("span"); b.className = "ks-src ks-src--" + D.cls;
    b.textContent = D.full; b.setAttribute("data-short", D.short);
    if (season) season.parentNode.insertBefore(b, season); else head.insertBefore(b, head.firstChild);
    /* the "other rules" line stays within Solo Ice Dance (ISU ↔ USFS Solo); Ice Dance pages get none */
    var h1 = head.querySelector("h1");
    if (D.alt && h1 && !root.querySelector(".ks-src-alt")) {
      var a = document.createElement("p"); a.className = "ks-src-alt";
      a.innerHTML = 'These are the <b>ISU international</b> Solo Ice Dance rules. For U.S. Figure Skating national events see the <a href="/usfs-solo-dance">USFS Solo Dance Series 2027 rules</a>.';
      var lead = head.querySelector(".ks-rules-lead"); (lead || h1).insertAdjacentElement("afterend", a);
    }
  }

  /* ---------- Skater's Choice music calculator (USFS Solo Dance 2027): BPM / tap tempo / referee timing of one sequence */
  function musicCalc(root) {
    var box = root.querySelector("[data-ks-calc]"); if (!box || box.getAttribute("data-ks-calc-init")) return;
    box.setAttribute("data-ks-calc-init", "1");
    var D = JSON.parse(box.querySelector(".ks-calc-data").textContent), pdf = box.getAttribute("data-pdf");
    var sel = box.querySelector("#ks-calc-dance"), facts = box.querySelector(".ks-calc-facts"), out = box.querySelector(".ks-calc-out");
    var bpmIn = box.querySelector("#ks-calc-bpm"), secIn = box.querySelector("#ks-calc-sec"), tapBtn = box.querySelector(".ks-calc-tap");
    var mode = "bpm", taps = [], tapBpm = null, sent = {};
    function cur() { for (var i = 0; i < D.length; i++) if (D[i].id === sel.value) return D[i]; return D[0]; }
    function f2(x) { return (Math.round(x * 100) / 100).toFixed(2); }
    function f1(x) { return (Math.round(x * 10) / 10).toFixed(1); }
    /* seconds as m:ss.ss — "0:09.50", never "0:9.50" or "0:0.19" */
    function sec2(s) { var m = Math.floor(s / 60), r = s - m * 60; return m + ":" + (r < 10 ? "0" : "") + f2(r); }
    function mmss(s) { s = Math.max(0, s); var m = Math.floor(s / 60), r = s - m * 60; return m + ":" + (r < 10 ? "0" : "") + f1(r); }
    function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
    function showFacts() {
      var d = cur();
      facts.innerHTML = "<b>" + esc(d.name) + "</b> · " + (d.atLeast ? "at least " + d.bpm : d.bpm + " ± " + d.tol) + " BPM · " + d.beats + " beats per " + (d.atLeast ? "section" : "sequence") +
        (d.atLeast ? " · section max " : " · sequence ") + (d.tmin ? "0:" + f1(d.tmin) + " – " : "") + "0:" + f2(d.tmax).replace(/0$/, "") + (d.overall ? " · " + d.seqs + " × required, max skating time " + mmss(d.overall).replace(/\.0$/, "") : "") +
        ' · <a href="' + pdf + "#page=" + d.page + '" target="_blank" rel="noopener">diagram p. ' + d.page + "</a>";
    }
    function verdict(bpm, bad) {
      var d = cur();
      if (bpm === null || bpm === undefined || (typeof bpm === "number" && isNaN(bpm) && !bad)) { out.innerHTML = ""; return; }
      /* validate before judging: a tempo outside 40–260 BPM is a typing or timing mistake, not music */
      if (!(bpm >= 40 && bpm <= 260)) {
        out.innerHTML = '<p class="ks-calc-v ks-calc-v--no">Check the number you entered</p><p class="ks-calc-hint">' +
          (mode === "seq" ? "Enter the time of one full sequence in seconds" + (d.tmin ? " — for " + esc(d.name) + " about " + f1(d.tmin) + "–" + f1(d.tmax) + " s" : "") + "."
                          : "Enter a tempo between 40 and 260 BPM" + (d.atLeast ? " (at least " + d.bpm + " for " + esc(d.name) + ")." : " (" + esc(d.name) + ": " + d.bpm + " ± " + d.tol + ").")) + "</p>";
        return;
      }
      var t = d.beats * 60 / bpm, rows = [], ok = true;
      var tempoOk = d.atLeast ? bpm >= d.bpm - 1e-9 : Math.abs(bpm - d.bpm) <= d.tol + 1e-9;
      rows.push([tempoOk, "Tempo " + f1(bpm) + " BPM", d.atLeast ? (tempoOk ? "at or above the minimum " + d.bpm : "below the minimum " + d.bpm + " BPM") :
        (tempoOk ? "within " + d.bpm + " ± " + d.tol : (bpm > d.bpm ? "too fast" : "too slow") + " — allowed " + (d.bpm - d.tol) + "–" + (d.bpm + d.tol))]);
      var lo = d.tmin, hi = d.tmax, inWin = (!lo || t >= lo - 0.005) && t <= hi + 0.005;
      var close = !inWin && ((lo && Math.abs(t - lo) <= 0.05) || Math.abs(t - hi) <= 0.05);
      rows.push([inWin ? true : (close ? "warn" : false), "Sequence time " + sec2(t), inWin ? "inside the Referee’s window" + (lo ? " " + sec2(lo).replace(/0$/, "") + "–" + sec2(hi).replace(/0$/, "") : " (max " + sec2(hi) + ")") :
        (close ? "on the edge of the window — very close timing goes to the athlete, but leave a margin" : (t < lo ? "shorter" : "longer") + " than the window " + (lo ? sec2(lo).replace(/0$/, "") + "–" : "max ") + sec2(hi).replace(/0$/, ""))]);
      ok = tempoOk && inWin;
      if (d.overall) {
        var skate = d.seqs * t, left = d.overall - skate;
        rows.push([left >= 8 ? true : (left >= 0 ? "warn" : false), d.seqs + " × sequence = " + mmss(skate).replace(/\.0$/, ""),
          left >= 0 ? mmss(left).replace(/\.0$/, "") + " left for the introduction and ending (max skating time " + mmss(d.overall).replace(/\.0$/, "") + ")" : "already over the maximum skating time " + mmss(d.overall)]);
      }
      var tl = ok ? "Fits the 2027 rules" : "Does not fit — adjust the tempo";
      out.innerHTML = '<p class="ks-calc-v ks-calc-v--' + (ok ? "ok" : "no") + '">' + tl + "</p><ul>" + rows.map(function (r) {
        var c = r[0] === true ? "ok" : r[0] === "warn" ? "warn" : "no", ic = r[0] === true ? "✓" : r[0] === "warn" ? "!" : "✕";
        return '<li class="ks-calc-' + c + '"><span aria-hidden="true">' + ic + "</span> <b>" + r[1] + "</b> — " + r[2] + "</li>";
      }).join("") + "</ul>" +
        /* Handbook inconsistencies are shown with every verdict for these dances, not only on the pattern dances page */
        (d.win2 ? '<p class="ks-calc-hint">Handbook V2: the diagram says ±3 BPM, but the Referee’s time window matches ±2 BPM' + (d.diagMax ? "" : " — stay within ±2 to be safe") + "." +
          (d.diagMax ? " The diagram also prints a maximum sequence time of 0:" + f1(d.diagMax) + "; the timing chart (p. 99) gives " + sec2(d.tmax).replace(/0$/, "") + ", which is used here." : "") +
          ' <a href="/usfs-solo-dance/pattern-dances#pd-timing">Timing chart and notes</a></p>' : "");
      var key = d.id + ":" + (ok ? 1 : 0);
      if (!sent[key]) { sent[key] = 1; track("select_content", { content_type: "music_calc", item_id: d.id, search_page: mode + (ok ? "_ok" : "_fail") }); }
    }
    function run() {
      showFacts();
      if (mode === "bpm") { var v = String(bpmIn.value).trim(); verdict(v ? parseFloat(v.replace(",", ".")) : NaN, !!v); }
      else if (mode === "seq") { var sv = String(secIn.value).trim(), s = parseFloat(sv.replace(",", ".")); verdict(sv ? (s > 0 ? cur().beats * 60 / s : -1) : NaN, !!sv); }
      else verdict(tapBpm);
    }
    function tap() {
      var now = performance.now();
      if (taps.length && now - taps[taps.length - 1] > 2500) taps = [];
      taps.push(now); if (taps.length > 24) taps.shift();
      if (taps.length >= 4) { tapBpm = (taps.length - 1) * 60000 / (taps[taps.length - 1] - taps[0]); }
      tapBtn.textContent = taps.length < 4 ? "Keep tapping… (" + taps.length + ")" : f1(tapBpm) + " BPM · " + taps.length + " taps";
      run();
    }
    box.querySelectorAll("[data-mode]").forEach(function (b) {
      b.addEventListener("click", function () {
        mode = b.getAttribute("data-mode");
        box.querySelectorAll("[data-mode]").forEach(function (x) { x.setAttribute("aria-selected", x === b ? "true" : "false"); });
        box.querySelectorAll("[data-pane]").forEach(function (p) { p.hidden = p.getAttribute("data-pane") !== mode; });
        run();
      });
    });
    sel.addEventListener("change", function () { try { localStorage.setItem("ksCalcDance", sel.value); } catch (e) {} run(); });
    bpmIn.addEventListener("input", run); secIn.addEventListener("input", run);
    tapBtn.addEventListener("click", tap);
    box.querySelector(".ks-calc-reset").addEventListener("click", function () { taps = []; tapBpm = null; tapBtn.textContent = "Tap on every beat"; run(); });
    document.addEventListener("keydown", function (e) {
      if (mode !== "tap" || e.code !== "Space") return;
      var t = e.target && e.target.tagName; if (t === "INPUT" || t === "SELECT" || t === "TEXTAREA") return;
      e.preventDefault(); tap();
    });
    var want = (location.hash.match(/^#dance-([a-z0-9-]+)/) || [])[1];
    try { want = want || localStorage.getItem("ksCalcDance"); } catch (e) {}
    if (want && D.some(function (d) { return d.id === want; })) sel.value = want;
    run();
  }

  function warn(e) { if (window.console) console.warn("[ks-rules]", e); }

  /* ---------- analytics: GA4 via gtag (falls back to dataLayer; silently no-op without either) */
  function track(name, params) {
    try {
      if (typeof window.gtag === "function") window.gtag("event", name, params);
      else if (window.dataLayer && window.dataLayer.push) window.dataLayer.push({ event: name, params: params });
    } catch (e) { /* analytics must never break the page */ }
  }

  /* ---------- diagrams: tap to open full screen; tap again for 1:1 size (pan by scrolling / pinch) */
  var zoomBox = null, zoomBack = null;
  function zoomFigures(root) {
    var imgs = root.querySelectorAll(".ks-rules-figure img");
    for (var i = 0; i < imgs.length; i++) {
      (function (img) {
        img.setAttribute("tabindex", "0"); img.setAttribute("role", "button");
        img.setAttribute("aria-label", (img.getAttribute("alt") || "Diagram") + " — open full screen");
        img.classList.add("ks-zoomable");
        img.addEventListener("click", function () { openZoom(img); });
        img.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openZoom(img); } });
      })(imgs[i]);
    }
  }
  function openZoom(img) {
    if (!zoomBox) {
      zoomBox = document.createElement("div");
      zoomBox.className = "ks-zoom"; zoomBox.setAttribute("role", "dialog"); zoomBox.setAttribute("aria-modal", "true");
      zoomBox.innerHTML = '<div class="ks-zoom-bar"><span class="ks-zoom-hint">Tap the diagram to zoom</span><button type="button" class="ks-zoom-close" aria-label="Close">×</button></div><div class="ks-zoom-stage"><img alt=""></div>';
      document.body.appendChild(zoomBox);
      var big = zoomBox.querySelector("img"), stage = zoomBox.querySelector(".ks-zoom-stage");
      big.addEventListener("click", function (e) {
        var on = !zoomBox.classList.contains("is-full");
        var rx = e.offsetX / big.clientWidth, ry = e.offsetY / big.clientHeight;
        zoomBox.classList.toggle("is-full", on);
        if (on) { stage.scrollLeft = rx * big.clientWidth - stage.clientWidth / 2; stage.scrollTop = ry * big.clientHeight - stage.clientHeight / 2; }
      });
      zoomBox.querySelector(".ks-zoom-close").addEventListener("click", closeZoom);
      stage.addEventListener("click", function (e) { if (e.target === stage) closeZoom(); });
      document.addEventListener("keydown", function (e) { if (e.key === "Escape" && zoomBox.classList.contains("is-open")) closeZoom(); });
    }
    var big2 = zoomBox.querySelector("img");
    big2.src = img.currentSrc || img.src; big2.alt = img.alt || "";
    zoomBox.setAttribute("aria-label", img.alt || "Diagram");
    zoomBox.classList.remove("is-full"); zoomBox.classList.add("is-open");
    document.documentElement.classList.add("ks-zoom-lock");
    zoomBack = img; zoomBox.querySelector(".ks-zoom-close").focus();
    var fig = img.closest ? img.closest("figure") : null;
    track("select_content", { content_type: "diagram", item_id: fig && fig.id ? fig.id : "" });
  }
  function closeZoom() {
    zoomBox.classList.remove("is-open", "is-full");
    document.documentElement.classList.remove("ks-zoom-lock");
    if (zoomBack) { try { zoomBack.focus(); } catch (e) {} }
  }

  /* ---------- skip link: first focusable element of the page, jumps past the site header */
  function skipLink(root) {
    if (document.querySelector(".ks-skip")) return;
    if (!root.id) root.id = "ks-rules-main";
    if (!root.hasAttribute("tabindex")) root.setAttribute("tabindex", "-1");
    var a = document.createElement("a");
    a.className = "ks-skip"; a.href = "#" + root.id; a.textContent = "Skip to rules";
    document.body.insertBefore(a, document.body.firstChild);
  }

  /* ---------- screen-reader announcements (one polite live region per hub) */
  function announce(root, text) {
    var r = root.querySelector(".ks-rules-live");
    if (!r) {
      r = document.createElement("span");
      r.className = "ks-rules-live ks-rules-sr"; r.setAttribute("aria-live", "polite"); r.setAttribute("role", "status");
      root.appendChild(r);
    }
    r.textContent = "";
    setTimeout(function () { r.textContent = text; }, 50);
  }

  /* ---------- EN / RU / plain-language switch (translation loaded on demand, English stays canonical) */
  var LANG_KEY = "ks-rules-lang";
  function i18n(root) {
    var page = root.getAttribute("data-page");
    if (!I18N_PAGES[page] || !BASE) return;
    var head = root.querySelector(".ks-rules-head"); var h1 = head && head.querySelector("h1");
    if (!h1) return;
    var US = root.getAttribute("data-ks-section") === "usfs-solo", ORG = US ? "USFS" : "ISU";
    var ui = document.createElement("div"); ui.className = "ks-i18n-ui";
    ui.innerHTML = '<div class="ks-i18n-switch" role="group" aria-label="Text version">' +
      '<button type="button" data-ks-lang="en" aria-pressed="true">Official (EN)</button>' +
      '<button type="button" data-ks-lang="ru" aria-pressed="false" lang="ru">Русский</button>' +
      '<button type="button" data-ks-lang="plain" aria-pressed="false" lang="ru">Простыми словами</button></div>' +
      '<p class="ks-i18n-note ks-i18n-note--ru" lang="ru">Неофициальный перевод Krigor Studio. При расхождении действует английский текст ' + (US ? "USFS Handbook" : "ISU") + ' — кнопка «EN» у каждого пункта.</p>' +
      '<p class="ks-i18n-note ks-i18n-note--plain" lang="ru">Короткие пояснения Krigor Studio для фигуристов и родителей — смысл правил, а не их текст. Для судейства и споров — официальный текст.</p>' +
      '<p class="ks-i18n-status" aria-live="polite"></p>';
    h1.parentNode.insertBefore(ui, h1.nextSibling);
    var status = ui.querySelector(".ks-i18n-status");
    var data = null, loading = null, applied = false;

    function load() {
      if (data) return Promise.resolve(data);
      if (!loading) {
        status.textContent = "Загрузка перевода…";
        loading = fetch(BASE + "data/i18n/" + page + ".ru.json", { credentials: "omit" })
          .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
          .then(function (d) { data = d; status.textContent = ""; return d; })
          .catch(function (e) { loading = null; status.textContent = "Перевод сейчас недоступен — показан официальный текст."; throw e; });
      }
      return loading;
    }
    function norm(t) { return String(t).replace(/\s+/g, " ").trim(); }
    /* move the element's own text (everything before .ks-rules-meta / anchor) into an "original" span and add a translated twin */
    function wrap(el, html, stop) {
      if (!el || el.querySelector(":scope > .ks-i18n-o")) return null;
      var o = document.createElement("span"); o.className = "ks-i18n-o";
      var t = document.createElement("span"); t.className = "ks-i18n-t"; t.setAttribute("lang", "ru"); t.innerHTML = html;
      var n = el.firstChild;
      while (n && !(n.nodeType === 1 && n.matches(stop))) { var nx = n.nextSibling; o.appendChild(n); n = nx; }
      el.insertBefore(o, n); el.insertBefore(t, n);
      if (o.querySelector("div, p, ul, ol, table")) { o.classList.add("ks-i18n-block"); t.classList.add("ks-i18n-block"); }
      return t;
    }
    var STOP = ".ks-rules-meta, .ks-rules-anchor, .ks-xl";
    function cellText(c) {
      var x = c.cloneNode(true); x.querySelectorAll(".ks-rules-meta, .ks-ded-v, .ks-xl").forEach(function (m) { m.remove(); });
      return norm(x.textContent);
    }
    function apply(d) {
      if (applied) return; applied = true;
      if (d.h1) wrap(h1, d.h1, STOP);
      if (d.lead) wrap(head.querySelector(".ks-rules-lead"), d.lead, STOP);
      /* table of contents: same headings, plain text */
      root.querySelectorAll(".ks-rules-toc a[href^='#']").forEach(function (a) {
        var h = (d.headings || {})[a.getAttribute("href").slice(1)]; if (!h) return;
        var tmp = document.createElement("div"); tmp.innerHTML = h; wrap(a, tmp.textContent.replace(/</g, "&lt;"), STOP);
      });
      Object.keys(d.headings || {}).forEach(function (id) {
        var s = document.getElementById(id); var h = s && s.querySelector(":scope > .ks-rules-h"); if (h) wrap(h, d.headings[id], STOP);
      });
      Object.keys(d.items || {}).forEach(function (id) {
        var el = document.getElementById(id); if (!el || !root.contains(el)) return;
        var body = el.querySelector(":scope > .ks-rules-body") || el;
        if (wrap(body, d.items[id], STOP)) {
          el.classList.add("ks-i18n-has");
          var meta = body.querySelector(":scope > .ks-rules-meta");
          /* USFS list items carry their page link inline: the EN toggle goes at the end of the item */
          if (!meta && US) { meta = document.createElement("span"); meta.className = "ks-i18n-orig-wrap"; body.appendChild(meta); }
          if (meta) {
            var b = document.createElement("button"); b.type = "button"; b.className = "ks-i18n-orig"; b.textContent = "EN";
            b.setAttribute("aria-label", "Show the official English text"); b.setAttribute("aria-pressed", "false");
            b.addEventListener("click", function () { var on = el.classList.toggle("ks-i18n-show-o"); b.setAttribute("aria-pressed", on ? "true" : "false"); });
            meta.insertBefore(b, meta.firstChild);
          }
        }
      });
      var cells = d.cells || {};
      root.querySelectorAll("table caption, table th, table td, .ks-goe-cell").forEach(function (c) { var k = cellText(c); if (cells[k]) wrap(c, cells[k], STOP); });
      Object.keys(d.plain || {}).forEach(function (id) {
        var el = document.getElementById(id); if (!el) return;
        var body = el.querySelector(":scope > .ks-rules-body") || el;
        var p = document.createElement("div"); p.className = "ks-i18n-plain"; p.setAttribute("lang", "ru");
        p.innerHTML = '<div class="ks-i18n-plain-txt">' + d.plain[id] + '</div><div class="ks-i18n-plain-meta">Пояснение Krigor Studio, не текст ' + ORG + ' · <button type="button" class="ks-i18n-full">полный перевод</button></div>';
        p.querySelector(".ks-i18n-full").addEventListener("click", function () { set("ru"); el.scrollIntoView({ block: "center" }); });
        var meta = body.querySelector(":scope > .ks-rules-meta"); body.insertBefore(p, meta || null);
        el.classList.add("ks-i18n-has-plain");
        /* the plain note covers the rule's nested sub-items */
        if (el.tagName === "LI" && el.getAttribute("data-level") === "0") {
          var n = el.nextElementSibling;
          while (n && n.getAttribute("data-level") && n.getAttribute("data-level") !== "0") { n.classList.add("ks-i18n-covered"); n = n.nextElementSibling; }
        }
      });
      Object.keys(d.plainSections || {}).forEach(function (id) {
        var s = document.getElementById(id); var h = s && s.querySelector(":scope > .ks-rules-h"); if (!h) return;
        var p = document.createElement("div"); p.className = "ks-i18n-plain ks-i18n-plain--sec"; p.setAttribute("lang", "ru");
        p.innerHTML = '<div class="ks-i18n-plain-txt">' + d.plainSections[id] + '</div><div class="ks-i18n-plain-meta">Пояснение Krigor Studio, не текст ' + ORG + '</div>';
        h.parentNode.insertBefore(p, h.nextSibling);
      });
    }
    function set(mode, quiet) {
      if (mode !== "ru" && mode !== "plain") mode = "en";
      try { localStorage.setItem(LANG_KEY, mode); } catch (e) { /* ignore */ }
      ui.querySelectorAll("[data-ks-lang]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-ks-lang") === mode ? "true" : "false"); });
      if (mode === "en") { root.setAttribute("data-ks-lang", "en"); return; }
      load().then(function (d) {
        apply(d); root.setAttribute("data-ks-lang", mode);
        try { pairPenalties(root); } catch (e) { warn(e); }
        if (!quiet) track("rules_language", { language_mode: mode, search_page: page });
      }, function () { root.setAttribute("data-ks-lang", "en"); });
    }
    ui.querySelectorAll("[data-ks-lang]").forEach(function (b) { b.addEventListener("click", function () { set(b.getAttribute("data-ks-lang")); }); });
    var saved = "en"; try { saved = localStorage.getItem(LANG_KEY) || "en"; } catch (e) { /* ignore */ }
    root.setAttribute("data-ks-lang", "en");
    if (saved !== "en") set(saved, true);
  }

  /* ---------- copy link */
  function copyLinks(root) {
    var btns = root.querySelectorAll("[data-ks-copy]");
    for (var i = 0; i < btns.length; i++) {
      btns[i].hidden = false;
      btns[i].addEventListener("click", function (ev) {
        var b = ev.currentTarget;
        var url = location.origin + location.pathname + "#" + b.getAttribute("data-ks-copy");
        var done = function () {
          b.textContent = "Copied"; b.classList.add("ks-rules-copied");
          announce(root, "Link copied to clipboard");
          setTimeout(function () { b.textContent = "Copy link"; b.classList.remove("ks-rules-copied"); }, 1600);
        };
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(url).then(done, function () { fallbackCopy(url); done(); });
        } else { fallbackCopy(url); done(); }
      });
    }
  }
  function fallbackCopy(text) {
    var t = document.createElement("textarea");
    t.value = text; t.setAttribute("readonly", ""); t.style.position = "fixed"; t.style.opacity = "0";
    document.body.appendChild(t); t.select();
    try { document.execCommand("copy"); } catch (e) { /* ignore */ }
    document.body.removeChild(t);
  }

  /* ---------- table of contents */
  function toc(root) {
    var nav = root.querySelector(".ks-rules-toc");
    if (!nav) return;
    var btn = nav.querySelector(".ks-rules-toc-toggle");
    nav.classList.add("ks-rules-js");
    btn.hidden = false;
    btn.addEventListener("click", function () {
      var open = !nav.classList.contains("ks-rules-open");
      nav.classList.toggle("ks-rules-open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    var links = nav.querySelectorAll("a[href^='#']");
    for (var i = 0; i < links.length; i++) {
      links[i].addEventListener("click", function () {
        nav.classList.remove("ks-rules-open"); btn.setAttribute("aria-expanded", "false");
      });
    }
    if (!("IntersectionObserver" in window)) return;
    var byId = {};
    for (var j = 0; j < links.length; j++) byId[links[j].getAttribute("href").slice(1)] = links[j];
    var current = null;
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting && byId[en.target.id]) {
          if (current) current.removeAttribute("aria-current");
          current = byId[en.target.id]; current.setAttribute("aria-current", "true");
        }
      });
    }, { rootMargin: "-90px 0px -70% 0px" });
    root.querySelectorAll(".ks-rules-section[id]").forEach(function (s) { if (byId[s.id]) obs.observe(s); });
  }

  /* ---------- filters: category + only changes (nothing is removed from the DOM) */
  function filters(root) {
    var box = root.querySelector(".ks-rules-filters");
    if (!box) return;
    box.hidden = false;
    var sel = box.querySelector("[data-ks-category]");
    var onlyNew = box.querySelector("[data-ks-only-new]");
    var empty = root.querySelector(".ks-rules-empty");
    var key = "ks-rules-category";
    try { if (sel && localStorage.getItem(key)) sel.value = localStorage.getItem(key); } catch (e) { /* storage blocked */ }
    function apply() {
      var cat = sel ? sel.value : "";
      var nw = onlyNew ? onlyNew.checked : false;
      try { if (sel) localStorage.setItem(key, cat); } catch (e) { /* ignore */ }
      var visible = 0;
      root.querySelectorAll(".ks-rules-section").forEach(function (s) {
        var cats = (s.getAttribute("data-categories") || "").split(" ").filter(Boolean);
        var catOk = !cat || !cats.length || cats.indexOf(cat) >= 0;
        var newOk = !nw || s.hasAttribute("data-new");
        var show = catOk && newOk;
        s.classList.toggle("ks-rules-filtered-out", !show);
        s.querySelectorAll(":scope > .ks-rules-list > li[id], :scope > .ks-rules-p[id], :scope > .ks-rules-table-block[id]").forEach(function (b) {
          b.classList.toggle("ks-rules-filtered-out", show && nw && !b.hasAttribute("data-new"));
        });
        /* a nested changed item keeps its parent rule visible for context */
        if (show && nw) s.querySelectorAll("li[data-new][data-level]:not([data-level='0'])").forEach(function (li) {
          var p = li.previousElementSibling;
          while (p && p.getAttribute("data-level") !== "0") p = p.previousElementSibling;
          if (p) p.classList.remove("ks-rules-filtered-out");
        });
        if (show) visible++;
      });
      root.querySelectorAll(".ks-rules-toc a[href^='#']").forEach(function (a) {
        var t = document.getElementById(a.getAttribute("href").slice(1));
        a.parentNode.classList.toggle("ks-rules-filtered-out", !!(t && t.classList.contains("ks-rules-filtered-out")));
      });
      if (empty) empty.hidden = visible > 0;
    }
    if (sel) sel.addEventListener("change", apply);
    if (onlyNew) onlyNew.addEventListener("change", apply);
    apply();
  }

  /* ---------- wide tables get a "Scroll" hint */
  /* ---------- phone-friendly views generated from the SAME table cells (never retyped) */
  function tableGrid(table) {
    var grid = [], rows = table.rows;
    for (var r = 0; r < rows.length; r++) {
      grid[r] = grid[r] || [];
      var c = 0;
      for (var i = 0; i < rows[r].cells.length; i++) {
        var cell = rows[r].cells[i];
        while (grid[r][c]) c++;
        var cs = cell.colSpan || 1, rs = cell.rowSpan || 1;
        for (var y = 0; y < rs; y++) for (var x = 0; x < cs; x++) { grid[r + y] = grid[r + y] || []; grid[r + y][c + x] = cell; }
        c += cs;
      }
    }
    return grid;
  }
  function cellHTML(cell) {
    var x = cell.cloneNode(true);
    x.querySelectorAll(".ks-rules-meta, .ks-rules-sr").forEach(function (m) { m.remove(); });
    x.removeAttribute("id");
    return x.innerHTML.trim();
  }
  function hasText(cell) { return !!(cell && cell.textContent.replace(/\s+/g, "").length); }
  function viewSwitch(block, labelA) {
    var sw = document.createElement("div"); sw.className = "ks-tview-switch"; sw.setAttribute("role", "group"); sw.setAttribute("aria-label", "Table view");
    sw.innerHTML = '<button type="button" data-v="simple" aria-pressed="true">' + labelA + '</button><button type="button" data-v="table" aria-pressed="false">Full table</button>';
    sw.addEventListener("click", function (e) {
      var b = e.target.closest && e.target.closest("button[data-v]"); if (!b) return;
      block.setAttribute("data-tview", b.getAttribute("data-v"));
      sw.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      track("table_view", { view: b.getAttribute("data-v"), table_id: block.id || "" });
    });
    block.setAttribute("data-tview", "simple");
    return sw;
  }
  /* ---------- deduction chart: link each range / case in "Description" to its value in "Penalty".
     The official table stays as published; we only add a small value tag next to each case
     (in the English text and in its Russian twin) and highlight the matching pair on hover/focus. */
  var NUM_RE = /^[−-]?\d+(\.\d+)?$/;
  function pairPenalties(root) {
    root.querySelectorAll("table").forEach(function (table) {
      var hr = table.querySelector("tr"); if (!hr) return;
      var hs = [].map.call(hr.children, function (c) { var o = c.querySelector(":scope > .ks-i18n-o") || c; return (o.textContent || "").trim().toLowerCase(); });
      var di = hs.indexOf("description"), pi = hs.indexOf("penalty");
      if (di < 0 || pi < 0) return;
      [].forEach.call(table.rows, function (tr, ri) {
        if (!ri || tr.cells.length !== hr.children.length) return;
        var dc = tr.cells[di], pc = tr.cells[pi];
        var vals = [].filter.call(pc.querySelectorAll("p"), function (p) { return NUM_RE.test(p.textContent.trim()); });
        if (vals.length < 2 || vals.length !== pc.querySelectorAll("p").length) return;
        /* each language version of the description (original, translation, or the cell itself) */
        var scopes = dc.querySelectorAll(":scope > .ks-i18n-o, :scope > .ks-i18n-t");
        scopes = scopes.length ? [].slice.call(scopes) : [dc];
        scopes.forEach(function (sc) {
          if (sc.querySelector(".ks-ded-v")) return; /* already tagged (tags move with the original text into .ks-i18n-o) */
          var items = sc.querySelectorAll("li .ks-rules-body");
          if (items.length !== vals.length) items = sc.querySelectorAll(":scope > p");
          if (items.length !== vals.length) return;
          [].forEach.call(items, function (it, k) {
            var v = vals[k].textContent.trim().replace("-", "−");
            var tag = document.createElement("span"); tag.className = "ks-ded-v"; tag.textContent = v;
            tag.setAttribute("title", "Penalty for this case (from the Penalty column)");
            it.appendChild(tag); /* no extra text node: translation lookup keys on the cell text */
            it.setAttribute("data-ks-pair", ri + "-" + k); vals[k].setAttribute("data-ks-pair", ri + "-" + k);
            vals[k].classList.add("ks-ded-pv");
          });
          tr.classList.add("ks-ded-paired");
        });
        if (tr.hasAttribute("data-ks-pair-ev")) return;
        tr.setAttribute("data-ks-pair-ev", "1");
        function hi(e) {
          var t = e.target.closest ? e.target.closest("[data-ks-pair]") : null;
          tr.querySelectorAll(".ks-ded-on").forEach(function (x) { x.classList.remove("ks-ded-on"); });
          if (t) tr.querySelectorAll('[data-ks-pair="' + t.getAttribute("data-ks-pair") + '"]').forEach(function (x) { x.classList.add("ks-ded-on"); });
        }
        tr.addEventListener("mouseover", hi);
        tr.addEventListener("mouseleave", function () { tr.querySelectorAll(".ks-ded-on").forEach(function (x) { x.classList.remove("ks-ded-on"); }); });
      });
    });
  }

  function tableViews(root) {
    /* 1. GOE grade grid -> one card per grade (-5 … +5) */
    root.querySelectorAll("table.ks-rules-goe").forEach(function (table) {
      var block = table.closest(".ks-rules-table-block"), wrap = table.closest(".ks-rules-table-wrap");
      if (!block || !wrap || block.querySelector(".ks-goe-grades")) return;
      var g = tableGrid(table); if (g.length < 2) return;
      var head = g[0], list = document.createElement("ol"); list.className = "ks-goe-grades";
      /* a row whose single cell spans every grade is a note for the whole scale: show it once */
      var notes = [];
      for (var r0 = 1; r0 < g.length; r0++) {
        var only = g[r0][1];
        if (only && only !== g[r0][0] && (only.colSpan || 1) >= head.length - 1 && notes.indexOf(only) === -1) notes.push(only);
      }
      for (var c = 1; c < head.length; c++) {
        var grade = head[c].textContent.trim(); if (!grade) continue;
        var n = parseFloat(grade.replace("+", ""));
        var li = document.createElement("li"); li.className = "ks-goe-g"; li.setAttribute("data-sign", n > 0 ? "pos" : n < 0 ? "neg" : "zero");
        var html = '<div class="ks-goe-g-head"><span class="ks-goe-g-num">' + grade + '</span><span class="ks-goe-g-lbl">GOE</span></div><dl>';
        var seen = [], lastLabel = null;
        for (var r = 1; r < g.length; r++) {
          var lab = g[r][0], cell = g[r][c];
          if (!cell || cell === lab || seen.indexOf(cell) !== -1 || notes.indexOf(cell) !== -1 || !hasText(cell)) continue;
          seen.push(cell);
          if (lab !== lastLabel) { html += '<dt class="ks-goe-cell">' + cellHTML(lab) + '</dt>'; lastLabel = lab; }
          html += '<dd class="ks-goe-cell">' + cellHTML(cell) + '</dd>';
        }
        li.innerHTML = html + '</dl>'; list.appendChild(li);
      }
      wrap.parentNode.insertBefore(viewSwitch(block, "By grade"), wrap);
      if (notes.length) {
        var nd = document.createElement("dl"); nd.className = "ks-goe-notes";
        notes.forEach(function (cell) {
          var r1 = cell.parentNode, lab = r1 && r1.cells[0] !== cell ? r1.cells[0] : null;
          nd.insertAdjacentHTML("beforeend", (lab ? '<dt class="ks-goe-cell">' + cellHTML(lab) + '</dt>' : "") + '<dd class="ks-goe-cell">' + cellHTML(cell) + '</dd>');
        });
        wrap.parentNode.insertBefore(nd, wrap);
      }
      wrap.parentNode.insertBefore(list, wrap);
      block.classList.add("ks-tview");
    });
    /* 2. "Negative / Positive features" tables -> two lists with their values */
    root.querySelectorAll(".ks-rules-table-block table").forEach(function (table) {
      var block = table.closest(".ks-rules-table-block"), wrap = table.closest(".ks-rules-table-wrap");
      if (!block || !wrap || block.classList.contains("ks-tview") || table.rows.length < 2) return;
      var h = table.rows[0].cells;
      if (h.length !== 4 || !/^negative features/i.test(h[0].textContent.trim()) || !/^positive features/i.test(h[2].textContent.trim())) return;
      var out = document.createElement("div"); out.className = "ks-feat-lists";
      [[0, 1, "neg"], [2, 3, "pos"]].forEach(function (k) {
        var sec = '<section class="ks-feat" data-sign="' + k[2] + '"><h4 class="ks-feat-h ks-goe-cell">' + cellHTML(h[k[0]]) + '</h4><ul>';
        for (var r = 1; r < table.rows.length; r++) {
          var cells = table.rows[r].cells; var t = cells[k[0]], v = cells[k[1]];
          if (!t || !hasText(t)) continue;
          sec += '<li><div class="ks-feat-t ks-goe-cell">' + cellHTML(t) + '</div>' + (v && hasText(v) ? '<div class="ks-feat-v" title="GOE effect">' + cellHTML(v) + '</div>' : "") + '</li>';
        }
        out.insertAdjacentHTML("beforeend", sec + '</ul></section>');
      });
      wrap.parentNode.insertBefore(viewSwitch(block, "List"), wrap);
      wrap.parentNode.insertBefore(out, wrap);
      block.classList.add("ks-tview");
    });
    /* 3. tables whose rows start with a row header: keep that column visible while scrolling sideways */
    root.querySelectorAll(".ks-rules-table-wrap table").forEach(function (table) {
      var body = [].slice.call(table.rows, 1);
      if (body.length && body.every(function (tr) { return tr.cells[0] && (tr.cells[0].tagName === "TH" || tr.cells.length < table.rows[0].cells.length); }) && table.rows[0].cells.length > 3)
        table.classList.add("ks-rules-rowheads");
    });
  }

  function scrollHints(root) {
    var wraps = root.querySelectorAll(".ks-rules-table-wrap");
    function check() {
      for (var i = 0; i < wraps.length; i++) wraps[i].classList.toggle("ks-rules-scrolls", wraps[i].scrollWidth > wraps[i].clientWidth + 2);
    }
    check();
    window.addEventListener("resize", check);
  }

  /* ---------- cross-links between the two ISU documents (data/xlinks.json of the same release)
     Requirements: element row (Spin, Step Sequence…) -> "Levels" link to the Levels chapter.
     Levels chapter: "Required in" list of every category / segment that asks for this element. */
  var XL = null;
  function xlinks() {
    if (!XL) XL = fetch(BASE + "data/xlinks.json").then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); });
    return XL;
  }
  function bi(en, ru) { return '<span class="ks-i18n-o">' + en + '</span><span class="ks-i18n-t" lang="ru">' + ru + '</span>'; }
  function crossLinks(root) {
    if (!BASE) return;
    var page = root.getAttribute("data-page") || "";
    var isReq = /-requirements$/.test(page) || root.hasAttribute("data-ks-category");
    var CH = { "dance-edge-elements": 1, "dance-spins": 1, "step-sequences": 1, "one-foot-turns": 1, "twizzles": 1, "choreographic-elements": 1, "creative-dance-element": 1, "pattern-dance-elements": 1 };
    if (!isReq && !CH[page]) return;
    xlinks().then(function (d) {
      var dir = "/solo-ice-dance-rules/";
      if (isReq) {
        Object.keys(d.req).forEach(function (id) {
          var tr = document.getElementById(id); if (!tr || !root.contains(tr)) return;
          var th = tr.querySelector("th"); if (!th || th.querySelector(".ks-xl")) return;
          var ch = d.req[id], a = document.createElement("a");
          a.className = "ks-xl"; a.href = dir + ch;
          a.setAttribute("aria-label", "Levels for this element: " + d.chapters[ch] + " (Technical Rules and Level Requirements)");
          a.innerHTML = bi("Levels", "Уровни") + '<span aria-hidden="true"> →</span>';
          a.addEventListener("click", function () { track("select_content", { content_type: "xlink_levels", item_id: ch, search_page: page }); });
          th.appendChild(a);
        });
      } else {
        var rows = d.back[page]; if (!rows || root.querySelector(".ks-xreq")) return;
        var head = root.querySelector(".ks-rules-head"); if (!head) return;
        var box = document.createElement("aside"); box.className = "ks-xreq";
        box.setAttribute("aria-label", "Where this element is required");
        var html = '<p class="ks-xreq-h">' + bi("Required in competition", "Где требуется на соревнованиях") +
          ' <span class="ks-xreq-src">· General Rules and Requirements v4.1</span></p><ul>';
        var seen = {};
        rows.forEach(function (x) {
          var dup = seen[x.cat + x.seg]; seen[x.cat + x.seg] = 1;
          html += '<li><a href="' + x.url + '">' + x.cat + ' <b>' + x.seg + '</b>' + (dup ? ' <span class="ks-xreq-l">· ' + x.label.replace(/</g, "&lt;") + '</span>' : "") + '</a></li>';
        });
        box.innerHTML = html + "</ul>";
        box.addEventListener("click", function (e) { if (e.target.closest && e.target.closest("a")) track("select_content", { content_type: "xlink_requirements", item_id: page }); });
        var after = head.querySelector(".ks-rules-lead") || head.lastChild;
        after.parentNode.insertBefore(box, after.nextSibling);
      }
    }).catch(function (e) { warn(e); });
  }

  /* ---------- "verified" stamp, changelog (hub) and "report an inaccuracy" (data/meta.json of the same release) */
  function fmtDate(iso, ru) {
    var m = /^(\d{4})-(\d{2})-(\d{2})/.exec(iso || ""); if (!m) return iso || "";
    var en = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
    var r = ["января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября", "ноября", "декабря"];
    return ru ? (+m[3]) + " " + r[m[2] - 1] + " " + m[1] : en[m[2] - 1] + " " + (+m[3]) + ", " + m[1];
  }
  function provenance(root) {
    if (!BASE || root.querySelector(".ks-prov") || root.getAttribute("data-ks-prov") === "off") return;   /* library: its own check line */
    var page = root.getAttribute("data-page") || "hub";
    var foot = root.querySelector(".ks-rules-foot"); if (!foot) return;
    var hb = root.getAttribute("data-ks-section") === "handbooks", us = root.getAttribute("data-ks-section") === "usfs-solo";
    fetch(BASE + "data/meta.json").then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (m) {
      var isReq = (m.requirementsPages || []).indexOf(page) > -1;
      var both = page === "hub" || root.hasAttribute("data-ks-category");
      var docs = both ? [m.documents.levels, m.documents.requirements] : [isReq ? m.documents.requirements : m.documents.levels];
      var hbDoc = root.getAttribute("data-ks-doc");
      if (us) docs = [m.documents["usfs-solo-handbook"]];
      if (hb) docs = hbDoc === "both" ? [m.documents["handbook-jr"], m.documents["handbook-tp"]] : [m.documents["handbook-" + hbDoc]];
      var isHub = page === "hub" || page === "hb-hub" || page === "usfs-hub", hubUrl = us ? "/usfs-solo-dance" : hb ? "/ice-dance-handbooks" : "/solo-ice-dance-rules";
      var changelog = us ? m.usfsChangelog : hb ? m.handbooksChangelog : m.changelog;
      var box = document.createElement("div"); box.className = "ks-prov";
      var stamp = docs.map(function (d) {
        var v = d.version ? " v" + d.version : "";
        if (us) return bi("Checked against the official U.S. Figure Skating PDF <b>" + d.title + " " + d.version + "</b> (" + fmtDate(d.issued) + ") on " + fmtDate(d.checked) + ".",
                          "Сверено с официальным PDF U.S. Figure Skating <b>" + d.title + " " + d.version + "</b> (" + fmtDate(d.issued, true) + ") " + fmtDate(d.checked, true) + ".");
        return bi("Checked against the official ISU PDF <b>" + d.title + v + "</b> (" + fmtDate(d.issued) + ") on " + fmtDate(d.checked) + ".",
                  "Сверено с официальным PDF ISU <b>" + d.title + v + "</b> (" + fmtDate(d.issued, true) + ") " + fmtDate(d.checked, true) + ".");
      }).join("<br>");
      box.innerHTML = '<p class="ks-prov-stamp"><span class="ks-prov-ico" aria-hidden="true">✓</span><span>' + stamp +
        ' <span class="ks-prov-mon"></span></span></p>' +
        '<p class="ks-prov-act"><a class="ks-prov-report" href="#">' + bi("Report an inaccuracy", "Сообщить о неточности") + '</a>' +
        (isHub ? "" : ' · <a href="' + hubUrl + '#ks-changelog">' + bi("What’s new", "Что нового") + "</a>") + "</p>";
      var rep = box.querySelector(".ks-prov-report");
      rep.addEventListener("click", function (e) {
        var where = location.origin + location.pathname;
        var subj = (us ? "USFS Solo Dance 2027" : hb ? "ISU Ice Dance Handbooks" : "Rules Hub") + ": inaccuracy on " + (isHub ? "the hub" : page);
        var body = "Page: " + where + "\nRule / section (if any): " + (location.hash || "—") + "\n\nWhat is wrong (please quote the PDF page if you can):\n\n";
        rep.href = "mailto:" + m.contact + "?subject=" + encodeURIComponent(subj) + "&body=" + encodeURIComponent(body);
        track("select_content", { content_type: "report_inaccuracy", item_id: location.hash || page, search_page: page });
      });
      var src = foot.querySelector(".ks-rules-source");
      foot.insertBefore(box, src ? src.nextSibling : foot.firstChild);
      if (isHub && changelog && changelog.length) {
        var cl = document.createElement("section"); cl.className = "ks-changelog"; cl.id = "ks-changelog";
        cl.innerHTML = '<h2 class="ks-changelog-h">' + bi("What’s new", "Что нового") + "</h2><ol>" + changelog.map(function (c) {
          return '<li><time datetime="' + c.date + '">' + bi(fmtDate(c.date), fmtDate(c.date, true)) + "</time> " + bi(c.en, c.ru) + "</li>";
        }).join("") + "</ol>";
        foot.parentNode.insertBefore(cl, foot);
        if (location.hash === "#ks-changelog") cl.scrollIntoView();
      }
      if (!hb && !us) studioLinks(root, page, m.studio);
      /* the ISU text of 1.9 says the SOV "will be published": it is — link it where 1.9 appears */
      var sov = m.documents.sov, s19 = sov && document.getElementById("req-1-9");
      if (s19 && root.contains(s19) && !s19.querySelector(".ks-sov")) {
        var n = document.createElement("p"); n.className = "ks-sov";
        n.innerHTML = '<span class="ks-studio-tag">Krigor Studio</span> ' + bi("The ISU has published the " + sov.title + " (" + fmtDate(sov.issued) + ") — base values of all elements:",
          "ISU опубликовал " + sov.title + " (" + fmtDate(sov.issued, true) + ") — базовые стоимости всех элементов:") +
          ' <a href="' + sov.url + '" target="_blank" rel="noopener">' + bi("Open SOV PDF", "Открыть SOV (PDF)") + "</a>";
        n.querySelector("a").addEventListener("click", function () { track("select_content", { content_type: "sov_pdf", item_id: page }); });
        var after = s19.querySelector(".ks-rules-table-block, .ks-rules-table-wrap") || s19.lastElementChild;
        after.parentNode.insertBefore(n, after);
      }
      /* daily ISU monitor (GitHub Action) — live state from the main branch, best effort */
      if (m.monitor && !us) fetch(m.monitor, { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (s) {
        if (!s || !s.checked_at) return;
        box.querySelector(".ks-prov-mon").innerHTML = bi("ISU document list auto-checked daily, last check " + fmtDate(s.checked_at) + ".",
                                                         "Список документов ISU проверяется автоматически каждый день, последняя проверка " + fmtDate(s.checked_at, true) + ".");
      }).catch(function () {});
    }).catch(function (e) { warn(e); });
  }

  /* ---------- Krigor Studio links on pattern-dance pages (clearly marked as the studio's own material, not ISU) */
  function studioLinks(root, page, st) {
    if (!st || (st.pages || []).indexOf(page) < 0 || root.querySelector(".ks-studio")) return;
    Object.keys(st.dances || {}).forEach(function (id) {
      var sec = document.getElementById(id); if (!sec || !root.contains(sec)) return;
      var d = st.dances[id], fig = sec.querySelector(".ks-rules-figure");
      var p = document.createElement("p"); p.className = "ks-studio ks-studio--dance";
      p.innerHTML = '<span class="ks-studio-tag">Krigor Studio</span> <a href="' + d[1] + '">' +
        bi(d[0] + ": steps, chart and description", d[0] + ": шаги, схема и описание") + ' →</a>';
      p.querySelector("a").addEventListener("click", function () { track("select_content", { content_type: "studio_dance", item_id: d[1], search_page: page }); });
      (fig || sec.lastElementChild).insertAdjacentElement("afterend", p);
    });
    var foot = root.querySelector(".ks-rules-foot"); if (!foot) return;
    var box = document.createElement("aside"); box.className = "ks-studio ks-studio--cta";
    box.setAttribute("aria-label", "Krigor Studio");
    box.innerHTML = '<p class="ks-studio-h">' + bi("Learning the Pattern Dances?", "Учите Pattern Dances?") + '</p><p>' +
      bi("Krigor Studio coaches solo ice dance — from the first Pattern Dances to Junior and Senior.",
         "Krigor Studio тренирует solo ice dance — от первых Pattern Dances до Junior и Senior.") +
      '</p><p class="ks-studio-links"><a class="ks-studio-btn" href="' + st.lessons + '">' + bi("Solo ice dance lessons", "Занятия solo ice dance") + '</a></p>' +
      '<p class="ks-studio-note">' + bi("Studio material, not part of the ISU rules.", "Материалы студии, не часть правил ISU.") + "</p>";
    box.addEventListener("click", function (e) { var a = e.target.closest && e.target.closest("a"); if (a) track("select_content", { content_type: "studio_cta", item_id: a.getAttribute("href"), search_page: page }); });
    foot.parentNode.insertBefore(box, foot);
  }

  /* ---------- the same search box as on the hubs, on every page of the section (v2.20):
     full width, labelled, right under the page header and above the contents. Hubs carry it in their HTML. */
  var SEARCH_BOX = {
    "usfs-solo": { idx: "data/usfs-solo-index.json", label: "Search the rules: USFS Solo Dance 2027 + ISU International",
                   ph: "Juvenile, Tango Fiesta, Shadow, Key Point, deductions\u2026", ru: "ISU и USFS" },
    "handbooks": { idx: "data/handbooks-index.json", label: "Search the handbooks",
                   ph: "GOE, Key Point, review process, Paso Doble, Referee\u2026", ru: "ISU" },
    "music-calc": { idx: "data/search-index.json", label: "Search the Solo Ice Dance rules: ISU International + USFS Solo Dance 2027",
                   ph: "Skater\u2019s Choice, tempo, Key Point, twizzle\u2026", ru: "ISU и USFS" },
    "isu":       { idx: "data/search-index.json", label: "Search the rules: ISU International + USFS Solo Dance 2027",
                   ph: "Search elements, codes, features, levels or terms\u2026", ru: "ISU и USFS" }
  };
  function searchHint(box, ru) {
    if (box.querySelector(".ks-rules-search-hint")) return;
    var input = box.querySelector("input"); if (!input) return;
    var h = document.createElement("p"); h.className = "ks-rules-search-hint"; h.setAttribute("lang", "ru");
    h.textContent = "\u041f\u043e\u0438\u0441\u043a \u2014 \u043f\u043e \u0430\u043d\u0433\u043b\u0438\u0439\u0441\u043a\u043e\u043c\u0443 \u0442\u0435\u043a\u0441\u0442\u0443 " + ru + ": \u0432\u0432\u043e\u0434\u0438\u0442\u0435 \u0442\u0435\u0440\u043c\u0438\u043d\u044b, \u043d\u0430\u043f\u0440\u0438\u043c\u0435\u0440 twizzle, ChSt, Level 4.";
    input.insertAdjacentElement("afterend", h);
  }
  function pageSearch(root) {
    if (root.getAttribute("data-ks-search") === "off") return;   /* e.g. the documents library: no rules text to search */
    var sect = root.getAttribute("data-ks-section") || "isu", cfg = SEARCH_BOX[sect] || SEARCH_BOX.isu;
    var have = root.querySelector(".ks-rules-search");
    if (have) { searchHint(have, cfg.ru); return; }            /* hubs: the box is in the HTML */
    if (!BASE) return;
    var head = root.querySelector(".ks-rules-head"); if (!head || !head.querySelector("h1")) return;
    var w = document.createElement("div");
    w.className = "ks-rules-search ks-rules-search--page"; w.setAttribute("role", "search");
    w.setAttribute("data-ks-compact", ""); w.setAttribute("data-ks-index", BASE + cfg.idx);
    w.innerHTML = '<label class="ks-rules-search-label" for="ks-rules-q"></label>' +
      '<input id="ks-rules-q" type="search" autocomplete="off" spellcheck="false" aria-controls="ks-rules-results" aria-describedby="ks-rules-status">' +
      '<p id="ks-rules-status" class="ks-rules-status" aria-live="polite"></p>' +
      '<ul id="ks-rules-results" class="ks-rules-results" role="listbox" aria-label="Search results"></ul>';
    w.querySelector("label").textContent = cfg.label; w.querySelector("input").placeholder = cfg.ph;
    searchHint(w, cfg.ru);
    /* same place as on the hubs: after the intro (title, lead, source line), before the page's own tools —
       the category filter of the ISU chapters stays with the content it filters */
    var tools = head.querySelector(".ks-rules-filters");
    if (tools) tools.parentNode.insertBefore(w, tools); else head.parentNode.insertBefore(w, head.nextSibling);
    /* "/" jumps to the box, as before */
    document.addEventListener("keydown", function (e) {
      if (e.key !== "/" || e.ctrlKey || e.metaKey || e.altKey) return;
      var t = e.target, tag = t && t.tagName;
      if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || (t && t.isContentEditable)) return;
      e.preventDefault(); var i = w.querySelector("input"); i.focus(); i.select();
      try { w.scrollIntoView({ block: "start", behavior: "smooth" }); } catch (e2) { w.scrollIntoView(); }
    });
  }

  /* ---------- search (client-side, index loaded on first use) */
  function search(root) {
    var box = root.querySelector(".ks-rules-search");
    if (!box) return;
    var input = box.querySelector("input");
    var list = box.querySelector(".ks-rules-results");
    var status = box.querySelector(".ks-rules-status");
    /* Solo Ice Dance search covers both rule systems: ISU (International) and USFS (U.S. national Series).
       The page names its own index; the other one comes from this release. Handbooks keep their own index. */
    var sect = root.getAttribute("data-ks-section") || "isu";
    var urls = (box.getAttribute("data-ks-index") || "").split(/\s+/).filter(Boolean);
    if (sect !== "handbooks" && BASE) {
      var other = sect === "usfs-solo" ? "data/search-index.json" : "data/usfs-solo-index.json";
      if (!urls.some(function (u) { return u.indexOf(other) >= 0; })) urls.push(BASE + other);
    }
    var multi = urls.length > 1, home = sect === "usfs-solo" ? "usfs" : "isu";
    var SRC = { isu: "ISU \u00b7 International", usfs: "USFS \u00b7 U.S. National" };
    var srcF = "all";
    try { srcF = new URL(location.href).searchParams.get("src") || localStorage.getItem("ks-rules-src") || "all"; } catch (e) { /* ignore */ }
    if (!/^(all|isu|usfs)$/.test(srcF)) srcF = "all";
    var chips = null;
    if (multi && status) {
      chips = document.createElement("div"); chips.className = "ks-rules-srcf"; chips.setAttribute("role", "group"); chips.setAttribute("aria-label", "Rules source"); chips.hidden = true;
      ["all", "isu", "usfs"].forEach(function (k) {
        var b = document.createElement("button"); b.type = "button"; b.setAttribute("data-src", k);
        b.className = "ks-rules-srcf-b ks-rules-srcf-b--" + k; b.setAttribute("aria-pressed", String(k === srcF));
        b.innerHTML = (k === "all" ? "All" : SRC[k]) + ' <span class="ks-rules-srcf-n"></span>';
        chips.appendChild(b);
      });
      status.parentNode.insertBefore(chips, status);
      chips.addEventListener("click", function (e) {
        var b = e.target.closest ? e.target.closest("button[data-src]") : null;
        if (!b) return;
        srcF = b.getAttribute("data-src"); shown = 20;
        try { localStorage.setItem("ks-rules-src", srcF); } catch (e2) { /* private mode */ }
        [].forEach.call(chips.querySelectorAll("button"), function (x) { x.setAttribute("aria-pressed", String(x === b)); });
        if (!box.hasAttribute("data-ks-compact")) try { var u = new URL(location.href); if (srcF === "all") u.searchParams.delete("src"); else u.searchParams.set("src", srcF); history.replaceState(null, "", u.toString()); } catch (e3) { /* old browser */ }
        track("select_content", { content_type: "rules_search_source", item_id: srcF, search_page: page });
        if (index && input.value.trim()) render(input.value.trim());
      });
    }
    if (status && !status.hasAttribute("aria-live")) status.setAttribute("aria-live", "polite");
    var index = null, loading = null, shown = 20, active = -1, last = [];
    var page = root.getAttribute("data-page") || "hub";
    var sentQ = null, sendTimer = null;
    /* one "search" event per settled query (typing pauses 1.5 s, or a result is opened) */
    function report(q) {
      q = (q || "").trim().toLowerCase().slice(0, 100);
      if (!q || q === sentQ || !index) return;
      sentQ = q;
      track("search", { search_term: q, results_count: last.length, search_page: page, search_source: srcF });
    }

    function prep(data, src) {
      return (Array.isArray(data) ? data : []).map(function (r) {
        r._t = norm(r.title || ""); r._x = norm(r.text || r.excerpt || ""); r._c = (r.codes || []).map(norm);
        r._s = src || home; r._k = r._s + ":" + r.id;
        return r;
      });
    }
    function srcOf(u) { return /usfs-solo-index/.test(u) ? "usfs" : "isu"; }
    function load() {
      if (index) return Promise.resolve(index);
      var inline = root.querySelector("script[data-ks-index-inline]");
      if (inline) {
        try { index = prep(JSON.parse(inline.textContent), home); return Promise.resolve(index); }
        catch (e) { warn(e); status.textContent = "Search is unavailable right now. Browse the chapters below."; return Promise.reject(e); }
      }
      if (!loading) {
        status.textContent = "Loading search…";
        /* the page's own index must load; the other system's index is a bonus (search still works without it) */
        loading = Promise.all(urls.map(function (u, i) {
          return fetch(u, { credentials: "omit" }).then(function (r) {
            if (!r.ok) throw new Error("HTTP " + r.status);
            return r.json();
          }).then(function (data) { return prep(data, srcOf(u)); }, function (e) { if (!i) throw e; warn(e); return []; });
        })).then(function (parts) {
          index = [].concat.apply([], parts);
          multi = parts.filter(function (p) { return p.length; }).length > 1;
          if (chips && !multi) chips.remove();
          status.textContent = "";
          return index;
        }).catch(function (e) {
          warn(e); loading = null;
          status.textContent = "Search is unavailable right now. Browse the chapters below.";
          throw e;
        });
      }
      return loading;
    }
    function norm(s) { return String(s).toLowerCase().replace(/[‘’]/g, "'").replace(/[–—]/g, "-").replace(/\s+/g, " "); }
    function parse(q) {
      var terms = [], m, re = /"([^"]+)"|(\S+)/g;
      while ((m = re.exec(q))) { var t = norm(m[1] || m[2]).trim(); if (t) terms.push(t); }
      return terms;
    }
    function has(hay, t) {
      /* numbers match whole numbers only: "3" must not match "135" or "30%" */
      if (/^\d+$/.test(t)) return new RegExp("(^|[^\\d.])" + t + "(?![\\d.]*\\d)").test(hay);
      return hay.indexOf(t) >= 0;
    }
    function score(r, terms, phrase) {
      var s = 0;
      for (var i = 0; i < terms.length; i++) {
        var t = terms[i], hit = false;
        if (has(r._t, t)) { s += 10; hit = true; }
        if (r._c.indexOf(t) >= 0) { s += 8; hit = true; }
        if (has(r._x, t)) { s += 1; hit = true; }
        if (!hit) return 0;
      }
      if (phrase && terms.length > 1) {
        if (r._t.indexOf(phrase) >= 0) s += 25;
        else if (r._x.indexOf(phrase) >= 0) s += 12;
      }
      if (r.type === "section") s += 2;
      if (multi && r._s === home) s += 3;
      /* category pages answer "senior", "basic novice"…: put them first when the query names the category */
      if (r.type === "category") { s += 15; if (phrase && r._t.indexOf(phrase) === 0) s += 60; }
      return s;
    }
    function snippet(text, terms) {
      var low = norm(text), pos = -1;
      for (var i = 0; i < terms.length && pos < 0; i++) pos = low.indexOf(terms[i]);
      var start = Math.max(0, pos - 60);
      var s = (start > 0 ? "…" : "") + text.slice(start, start + 200) + (text.length > start + 200 ? "…" : "");
      return s;
    }
    function highlight(el, text, terms) {
      var low = norm(text), i = 0;
      while (i < text.length) {
        var best = -1, len = 0;
        for (var k = 0; k < terms.length; k++) {
          var p = low.indexOf(terms[k], i);
          if (p >= 0 && (best < 0 || p < best)) { best = p; len = terms[k].length; }
        }
        if (best < 0) { el.appendChild(document.createTextNode(text.slice(i))); break; }
        if (best > i) el.appendChild(document.createTextNode(text.slice(i, best)));
        var mk = document.createElement("mark"); mk.textContent = text.slice(best, best + len); el.appendChild(mk);
        i = best + len;
      }
    }
    var TYPE = { faq: "FAQ", category: "Category page", section: "Section", rule: "Rule", "level-table": "Level table", table: "Table", text: "Text", illustration: "Illustration" };
    function render(q) {
      list.innerHTML = ""; active = -1;
      var terms = parse(q);
      if (!terms.length) { status.textContent = ""; last = []; return; }
      var phrase = norm(q).trim().replace(/"/g, "");
      last = index.map(function (r) { return [score(r, terms, phrase), r]; })
        .filter(function (x) { return x[0] > 0; })
        .sort(function (a, b) { return b[0] - a[0] || a[1].chapterNumber - b[1].chapterNumber; })
        .map(function (x) { return x[1]; });
      /* a section is listed only when none of its own items matched */
      var ids = last.map(function (r) { return r._k; });
      last = last.filter(function (r) {
        if (r.type !== "section") return true;
        return !ids.some(function (id) { return id !== r._k && id.indexOf(r._k + "-") === 0; });
      });
      if (chips) {
        var n = { all: last.length, isu: 0, usfs: 0 };
        last.forEach(function (r) { n[r._s]++; });
        chips.hidden = !last.length;
        [].forEach.call(chips.querySelectorAll("button"), function (b) { b.querySelector(".ks-rules-srcf-n").textContent = n[b.getAttribute("data-src")]; });
        if (srcF !== "all") last = last.filter(function (r) { return r._s === srcF; });
        if (!last.length && n.all) { status.textContent = "No " + SRC[srcF] + " results \u2014 see the other filter."; return; }
      }
      if (!last.length) { status.textContent = "No matching rules found. Try another term."; return; }
      status.textContent = (last.length > shown ? shown + " of " : "") + last.length + " result" + (last.length === 1 ? "" : "s") + (chips && srcF !== "all" ? " \u00b7 " + SRC[srcF] : "") + (last.length > shown ? " \u00b7 show " + Math.min(20, last.length - shown) + " more below" : "");
      last.slice(0, shown).forEach(function (r, i) {
        var li = document.createElement("li"); li.setAttribute("role", "option"); li.id = "ks-rules-opt-" + i;
        var a = document.createElement("a"); a.href = r.url; a.setAttribute("data-ks-rid", r.id); a.setAttribute("data-ks-src", r._s); a.setAttribute("data-ks-pos", String(i + 1));
        var t = document.createElement("span"); t.className = "ks-rules-r-title";
        if (multi) { var sb = document.createElement("span"); sb.className = "ks-rules-r-src ks-rules-r-src--" + r._s; sb.textContent = r._s === "usfs" ? "USFS" : "ISU"; sb.title = SRC[r._s]; t.appendChild(sb); }
        highlight(t, r.title, terms);
        if (r.new) { var nb = document.createElement("span"); nb.className = "ks-rules-badge-new"; nb.textContent = "New"; t.appendChild(nb); }
        var m = document.createElement("span"); m.className = "ks-rules-r-meta";
        m.textContent = (TYPE[r.type] || "Text") + " · " + r.chapter + (r.sourcePages && r.sourcePages.length ? " · p. " + r.sourcePages[0] : "");
        var ex = document.createElement("span"); ex.className = "ks-rules-r-ex"; highlight(ex, snippet(r.text || r.excerpt || "", terms), terms);
        a.appendChild(t); a.appendChild(m); a.appendChild(ex); li.appendChild(a); list.appendChild(li);
      });
      if (last.length > shown) {
        var more = document.createElement("li"); var b = document.createElement("button");
        b.type = "button"; b.className = "ks-rules-more"; b.textContent = "Show " + Math.min(20, last.length - shown) + " more (" + (last.length - shown) + " left)";
        b.addEventListener("click", function () { shown += 20; render(input.value); });
        more.appendChild(b); list.appendChild(more);
      }
    }
    var timer = null;
    function onInput() {
      clearTimeout(timer);
      timer = setTimeout(function () {
        var q = input.value.trim(); shown = 20;
        if (!box.hasAttribute("data-ks-compact")) try {
          var u = new URL(location.href);
          if (q) u.searchParams.set("q", q); else u.searchParams.delete("q");
          history.replaceState(null, "", u.toString());
        } catch (e) { /* old browser */ }
        clearTimeout(sendTimer);
        if (!q) { render(""); return; }
        load().then(function () {
          render(q);
          sendTimer = setTimeout(function () { report(q); }, 1500);
        }, function () {});
      }, 120);
    }
    function move(d) {
      var opts = list.querySelectorAll("[role=option]");
      if (!opts.length) return;
      if (active >= 0) opts[active].removeAttribute("aria-selected");
      active = (active + d + opts.length) % opts.length;
      opts[active].setAttribute("aria-selected", "true");
      input.setAttribute("aria-activedescendant", opts[active].id);
      opts[active].scrollIntoView({ block: "nearest" });
    }
    list.addEventListener("click", function (e) {
      var a = e.target.closest ? e.target.closest("a[data-ks-rid]") : null;
      if (!a) return;
      clearTimeout(sendTimer); report(input.value);
      track("select_content", { content_type: "rules_search_result", item_id: a.getAttribute("data-ks-rid"), search_source: a.getAttribute("data-ks-src") || home,
        search_term: (input.value || "").trim().toLowerCase().slice(0, 100), result_position: Number(a.getAttribute("data-ks-pos")), search_page: page });
    });
    input.addEventListener("blur", function () { clearTimeout(sendTimer); report(input.value); });
    input.addEventListener("focus", function () { load().catch(function () {}); }, { once: true });
    input.addEventListener("input", onInput);
    input.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown") { e.preventDefault(); move(1); }
      else if (e.key === "ArrowUp") { e.preventDefault(); move(-1); }
      else if (e.key === "Enter") {
        e.preventDefault();
        var opts = list.querySelectorAll("[role=option] a");
        if (opts.length) opts[Math.max(active, 0)].click();
      } else if (e.key === "Escape") { input.value = ""; onInput(); }
    });
    var q0 = "";
    try { q0 = new URL(location.href).searchParams.get("q") || ""; } catch (e) { /* ignore */ }
    if (q0 && !box.hasAttribute("data-ks-compact")) { input.value = q0; onInput(); }
  }


  /* ---------------------------------------------------------------- site-wide (v2.10, audit #3)
     1. Lite YouTube: Squarespace 7.0 Video blocks keep the player in data-html and insert every iframe on load
        (23 players = ~460 requests on /pattern-dance-descriptions-charts). Before Squarespace runs, each YouTube
        block becomes a thumbnail button; the player loads on click. Anything unexpected → the block is left as is.
     2. Bridges: a short "which page do you need" box on older Resources pages and on the three pattern-dance pages,
        linking them to the 2026/27 rules hubs and tools. Content lives in BRIDGES below. */
  function liteVideos() {
    var ws = document.querySelectorAll(".sqs-video-wrapper[data-html]:not([data-ks-lite])");
    for (var i = 0; i < ws.length; i++) {
      try {
        var w = ws[i], html = w.getAttribute("data-html") || "", dec = html;
        try { dec = decodeURIComponent(html); } catch (e0) { /* keep raw */ }
        var m = dec.match(/(?:youtube(?:-nocookie)?\.com\/(?:embed\/|watch\?v=)|youtu\.be\/)([\w-]{11})/);
        if (!m) continue;
        var id = m[1], tm = html.match(/title="([^"]*)"/), title = tm ? tm[1].replace(/&amp;/g, "&").replace(/&quot;/g, '"') : "";
        if (!title || /embedly|youtube embed/i.test(title)) { var cap = w.closest(".sqs-block") && w.closest(".sqs-block").querySelector(".video-caption, .sqs-video-caption, p"); title = cap ? cap.textContent.trim().slice(0, 120) : "video"; }
        w.setAttribute("data-ks-lite", "1"); w.setAttribute("data-ks-html", html); w.removeAttribute("data-html");
        var b = document.createElement("button"); b.type = "button"; b.className = "ks-lite-yt"; b.setAttribute("aria-label", "Play video: " + title);
        b.innerHTML = '<img src="https://i.ytimg.com/vi/' + id + '/hqdefault.jpg" alt="" loading="lazy" decoding="async"><span class="ks-lite-yt-play" aria-hidden="true"></span>';
        b.addEventListener("click", (function (vid, btn, t) { return function () {
          var f = document.createElement("iframe");
          f.src = "https://www.youtube.com/embed/" + vid + "?autoplay=1&rel=0"; f.title = t;
          f.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"; f.allowFullscreen = true; f.className = "ks-lite-yt-frame";
          btn.replaceWith(f); f.focus(); track("select_content", { content_type: "video", item_id: vid });
        }; })(id, b, title));
        w.innerHTML = ""; w.appendChild(b);
      } catch (e) { warn(e); }
    }
  }

  /* v2.18 bridges — only links of the page's own discipline (owner decision 1, 12 Dec 2026); general pages (Skating Skills,
     Introduction) list both disciplines, each row labelled with its discipline (decision 2). */
  var PD_SOLO = [
    ["usfs", "USFS · Solo Dance Series 2027", "Competing in the 2027 Solo Dance Series: tempo, sequence time, Key Points and steps for every level — all 29 dances.", "/usfs-solo-dance/pattern-dances"],
    ["isu", "ISU · Solo Ice Dance", "Competing internationally: ISU solo pattern dance elements and diagrams.", "/solo-ice-dance-rules/pattern-dance-diagrams"]];
  var PD_ICE = [
    ["test", "USFS · Ice Dance tests", "Preparing for a USFS pattern dance test (Preliminary–Gold): descriptions and charts by test.", "/pattern-dance-descriptions-charts"],
    ["isu", "ISU · Ice Dance", "Competing internationally in ice dance (couples): ISU Novice pattern dances 2026/27 — tempo, steps 10–90%, diagrams.", "/ice-dance-handbooks/novice-pattern-dances"]];
  var TOOLS = [["Music tempo calculator", "/skaters-choice-music-calculator"], ["Test Session Finder", "https://finder.krigorstudio.com/"]];
  var RULES = [
    ["isu", "ISU · Solo Ice Dance", "International Solo Ice Dance rules: requirements, levels, GOE, by category.", "/solo-ice-dance-rules"],
    ["usfs", "USFS · Solo Dance Series 2027", "U.S. Figure Skating Solo Dance Series 2027: levels, pattern dances, deductions.", "/usfs-solo-dance"],
    ["isu", "ISU · Ice Dance", "ISU Ice Dance (couples) officials’ handbooks 2026/27: GOE, components, calling, deductions.", "/ice-dance-handbooks"],
    ["test", "USFS · Ice Dance tests", "USFS pattern dance tests: descriptions and charts by test.", "/pattern-dance-descriptions-charts"]];
  var TEST_SESSIONS = ["test", "Test sessions", "Find a USFS test session near you — virtual and in person.", "https://finder.krigorstudio.com/"];
  var BRIDGES = {
    "/pattern-dance-descriptions-charts": { t: "Ice Dance: which pattern dance page do you need?", rows: PD_ICE, tools: [["Timing Chart for Skater’s Choice", "/timing-chart-for-skaters-choice"]] },
    "/ice-dance-handbooks/novice-pattern-dances": { t: "Ice Dance: which pattern dance page do you need?", rows: PD_ICE, hub: 1 },
    "/usfs-solo-dance/pattern-dances": { t: "Solo Ice Dance: which pattern dance page do you need?", rows: PD_SOLO, hub: 1 },
    "/solo-ice-dance-rules/pattern-dance-diagrams": { t: "Solo Ice Dance: which pattern dance page do you need?", rows: PD_SOLO, hub: 1 },
    "/solo-ice-dance-rules/pattern-dance-elements": { t: "Solo Ice Dance: which pattern dance page do you need?", rows: PD_SOLO, hub: 1 },
    /* /timing-chart-for-skaters-choice: no bridge since v2.16 — the chart is one USFS document for Ice Dance and Solo Dance */
    "/moves-in-the-field-diagrams": { t: "Testing or competing this season?", rows: [TEST_SESSIONS].concat(RULES) },
    "/adaptive-skating-moves-in-the-field": { t: "Testing or competing this season?", rows: [TEST_SESSIONS].concat(RULES) },
    "/introduction-to-figure-skating": { t: "Rules and tools for the 2026/27 season", rows: RULES, tools: TOOLS, after: ".image-title" }
  };
  function bridges() {
    var path = pagePath(), cfg = BRIDGES[path];
    if (!cfg) return;
    /* a bridge already in the page HTML (Skating Skills, Adaptive) is redrawn from this config — one source of truth */
    var old = document.querySelector(".ks-bridge");
    if (old && old.getAttribute("data-ks-bridge")) return;
    var box = document.createElement("aside"); box.className = "ks-bridge"; box.setAttribute("aria-label", cfg.t);
    var LBL = { test: "ks-bridge-tag--test", usfs: "ks-bridge-tag--usfs", isu: "ks-bridge-tag--isu" };
    box.innerHTML = '<p class="ks-bridge-t">' + cfg.t + "</p><ul>" + cfg.rows.map(function (r) {
      var here = r[3] === path, ext = /^https?:/.test(r[3]);
      return '<li' + (here ? ' class="is-here"' : "") + '><span class="ks-bridge-tag ' + LBL[r[0]] + '">' + r[1] + "</span> " +
        (here ? "<span>" + r[2] + ' <b class="ks-bridge-here">You are here</b></span>' : '<a href="' + r[3] + '"' + (ext ? ' rel="noopener"' : "") + ">" + r[2] + "</a>") + "</li>";
    }).join("") + "</ul>" + (cfg.tools ? '<p class="ks-bridge-tools">' + cfg.tools.map(function (t) { return '<a href="' + t[1] + '">' + t[0] + " →</a>"; }).join(" ") + "</p>" : "");
    box.addEventListener("click", function (e) { var a = e.target.closest && e.target.closest("a"); if (a) track("select_content", { content_type: "bridge", item_id: path + " > " + a.getAttribute("href") }); });
    box.setAttribute("data-ks-bridge", "1");
    if (old) { if (old.classList.contains("ks-bridge--hub")) box.classList.add("ks-bridge--hub"); old.replaceWith(box); return; }
    if (cfg.hub) {
      var art = document.querySelector("[data-rules-hub] .ks-rules-content"); if (!art) return;
      box.classList.add("ks-bridge--hub"); art.insertBefore(box, art.firstChild); return;
    }
    var blocks = document.querySelectorAll(".Main-content .sqs-layout > .sqs-row .sqs-block, #content .sqs-layout .sqs-block");
    if (!blocks.length) return;
    /* under the page title: after the first block (intro poster), or after the block with the H1 if it is near the top */
    var ref = null;
    if (cfg.after) { var an = document.querySelector(cfg.after); ref = an && an.closest(".sqs-block"); if (!ref) return; }
    for (var i = 0; !ref && i < Math.min(3, blocks.length); i++) if (blocks[i].querySelector("h1")) ref = blocks[i];
    if (ref) ref.parentNode.insertBefore(box, ref.nextSibling); else blocks[0].parentNode.insertBefore(box, blocks[0]);
  }
  /* ---------- v2.17 booking band: "preparing for a test?" with Instagram + Book a lesson, under the hero of the busiest
     reference pages, and an Instagram button beside "Ask about lessons" in their #coaching section. One config by path;
     clicks are counted by the site-wide booking_click tag (cta_location = ks-book-top / coaching). */
  var IG = "https://www.instagram.com/krigorstudio/";
  var BOOK = {
    "/moves-in-the-field-diagrams": { t: "Preparing for a skating skills test?", d: "Private lessons and test preparation with two-time Olympians Igor Lukanin and Kristen Fraser at Montclair State University Ice Arena, Little Falls, NJ." },
    "/pattern-dance-descriptions-charts": { t: "Preparing for a pattern dance test?", d: "Solo or with a partner: private lessons with two-time Olympic ice dancers Igor Lukanin and Kristen Fraser at Montclair State University Ice Arena, Little Falls, NJ." }
  };
  function bookCta() {
    var cfg = BOOK[pagePath()], root = document.querySelector("[data-rules-hub]");
    if (!cfg || !root || root.querySelector("#ks-book-top")) return;
    var hero = root.querySelector("header.ks-rules-hero");
    if (hero) {
      var box = document.createElement("aside"); box.className = "ks-book"; box.id = "ks-book-top"; box.setAttribute("aria-label", "Lessons at Krigor Studio");
      box.innerHTML = '<div class="ks-book-txt"><p class="ks-book-t">' + cfg.t + '</p><p class="ks-book-d">' + cfg.d + '</p></div>' +
        '<div class="ks-book-row"><a class="ks-book-b ks-book-b1" href="' + IG + '" target="_blank" rel="noopener">Message us on Instagram</a>' +
        '<a class="ks-book-b ks-book-b2" href="/contact-us">Book a lesson</a></div>';
      hero.parentNode.insertBefore(box, hero.nextSibling);
    }
    var ask = root.querySelector('#coaching a.ks-rules-btn[href="/contact-us"]');
    if (ask && !ask.parentNode.querySelector('a[href*="instagram.com"]')) {
      var ig = document.createElement("a"); ig.className = "ks-book-b ks-book-b1"; ig.href = IG; ig.target = "_blank"; ig.rel = "noopener"; ig.textContent = "Message us on Instagram";
      ask.className = "ks-book-b ks-book-b2"; ask.parentNode.classList.add("ks-book-pair"); ask.parentNode.insertBefore(ig, ask);
    }
  }
  try { liteVideos(); } catch (e) { warn(e); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
  /* ---------- MITF reference page (v2.12): /adaptive-skating-moves-in-the-field on the hub system.
     Desktop: sticky "On this page" rail with the current move; overview = 4 level columns.
     Phones: overview becomes level tabs; bottom bar (level · n of N, ‹ ›, all moves).
     Everywhere: diagrams open in a viewer (big diagram + description, ‹ › and ←/→, tap to zoom, swipe);
     old links (#Forward%20Crossovers) land on the new anchors. */
  function mitfHub(root) {
    var moves = Array.prototype.slice.call(root.querySelectorAll(".ks-mitf-move")), levels = Array.prototype.slice.call(root.querySelectorAll(".ks-mitf-level"));
    if (!moves.length) return;
    var byId = {}, old = {};
    moves.concat(levels).forEach(function (el) { byId[el.id] = el; if (el.getAttribute("data-old-id")) old[el.getAttribute("data-old-id")] = el; });
    var lvName = {}; levels.forEach(function (l) { lvName[l.id] = l.querySelector("h2").firstChild.textContent.trim(); });
    function info(m) {
      var l = m.getAttribute("data-level"), same = moves.filter(function (x) { return x.getAttribute("data-level") === l; });
      return { level: lvName[l], n: same.indexOf(m) + 1, of: same.length, name: m.querySelector("h3").textContent };
    }
    var mbar = document.querySelector(".Mobile-bar--top");
    function headH() { return mbar && getComputedStyle(mbar).position === "fixed" ? mbar.offsetHeight : 0; }
    function go(el, how, noHash) {
      if (!el) return;
      var t = el.classList.contains("ks-mitf-move") ? (el.querySelector(".ks-mitf-fig") && window.matchMedia("(min-width: 768px)").matches ? el : el.querySelector(".ks-mitf-kicker")) : el;
      var want = function () { return Math.max(0, t.getBoundingClientRect().top + window.pageYOffset - headH() - 14); };
      var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      window.scrollTo({ top: want(), behavior: how || (reduce ? "auto" : "smooth") });
      /* diagrams above load while scrolling and move the target: correct once the scroll settles */
      var tries = 0, fix = function () { var y = want(); if (Math.abs(window.pageYOffset - y) > 4) window.scrollTo({ top: y, behavior: "auto" }); if (++tries < 3) setTimeout(fix, 450); };
      setTimeout(fix, how === "auto" ? 200 : 700);
      if (!noHash) try { history.replaceState(null, "", "#" + el.id); } catch (e) { /* ignore */ }
      var h = el.querySelector("h3, h2"); if (h) { h.setAttribute("tabindex", "-1"); try { h.focus({ preventScroll: true }); } catch (e) { /* ignore */ } }
    }
    /* in-page links (overview, rail, sheet) */
    root.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a[href^='#']"); if (!a || !root.contains(a)) return;
      var el = byId[a.getAttribute("href").slice(1)]; if (!el) return;
      e.preventDefault(); closeSheet(); go(el); track("select_content", { content_type: "mitf_nav", item_id: el.id });
    });
    /* old and new hashes on arrival */
    if (location.hash) {
      var hv = location.hash.slice(1), dec = hv; try { dec = decodeURIComponent(hv); } catch (e) { /* ignore */ }
      var t0 = byId[dec] || old[dec];
      if (t0) setTimeout(function () { go(t0, "auto", !old[dec]); if (old[dec]) try { history.replaceState(null, "", "#" + t0.id); } catch (e) { /* ignore */ } }, 300);
    }
    /* overview → level tabs on phones, one tab row per track (.ks-mitf-cols); all lists stay in the HTML */
    var ov = root.querySelector(".ks-mitf-overview");
    var store = "ks-mitf-" + (root.getAttribute("data-page") || "mitf"), saved = null; try { saved = localStorage.getItem(store); } catch (e) { /* ignore */ }
    if (root.getAttribute("data-page") === "mitf-adaptive") try { saved = saved || localStorage.getItem("ks-mitf-adaptive"); } catch (e) { /* ignore */ }
    function tabs(host, uid, onPick) {
      var cs = Array.prototype.slice.call(host.querySelectorAll(".ks-mitf-col")), sel = 0;
      cs.forEach(function (c, i) { if (c.getAttribute("data-level") === saved) sel = i; });
      var bar = document.createElement("div"); bar.className = "ks-mitf-levels"; bar.setAttribute("role", "tablist"); bar.setAttribute("aria-label", host.getAttribute("data-track-label") || "Test level");
      bar.innerHTML = cs.map(function (c, i) {
        var nm = c.getAttribute("data-short") || lvName[c.getAttribute("data-level")], cnt = c.querySelectorAll("li").length;
        return '<button type="button" role="tab" id="' + uid + "-t" + i + '" data-i="' + i + '"><span>' + nm + "</span><small>" + cnt + " moves</small></button>";
      }).join("");
      host.insertBefore(bar, host.firstChild);
      var bs = bar.querySelectorAll("button");
      function pick(i, focus) {
        for (var t = 0; t < bs.length; t++) { var on = t === i; bs[t].setAttribute("aria-selected", on); bs[t].tabIndex = on ? 0 : -1; cs[t].classList.toggle("is-on", on); }
        if (focus) bs[i].focus();
      }
      cs.forEach(function (c, p) { c.setAttribute("role", "tabpanel"); c.setAttribute("aria-labelledby", uid + "-t" + p); });
      bar.addEventListener("click", function (e) { var b = e.target.closest("button"); if (!b) return; var i = +b.getAttribute("data-i"); pick(i); onPick(cs[i].getAttribute("data-level")); });
      bar.addEventListener("keydown", function (e) {
        var b = e.target.closest("button"); if (!b) return; var i = +b.getAttribute("data-i"), n = bs.length;
        if (e.key === "ArrowRight") i = (i + 1) % n; else if (e.key === "ArrowLeft") i = (i - 1 + n) % n; else if (e.key === "Home") i = 0; else if (e.key === "End") i = n - 1; else return;
        e.preventDefault(); pick(i, true); onPick(cs[i].getAttribute("data-level"));
      });
      pick(sel);
      return { has: function (lv) { return cs.some(function (c) { return c.getAttribute("data-level") === lv; }); },
               pickLevel: function (lv) { cs.forEach(function (c, i) { if (c.getAttribute("data-level") === lv) pick(i); }); } };
    }
    function remember(lv) { saved = lv; try { localStorage.setItem(store, lv); } catch (e) { /* ignore */ } track("select_content", { content_type: "mitf_level", item_id: lv }); }
    if (ov) { ov.classList.add("ks-js"); Array.prototype.forEach.call(ov.querySelectorAll(".ks-mitf-cols"), function (g, gi) { tabs(g, "ks-mitf-a" + gi, remember); }); }
    /* rail: current move (desktop) */
    var rail = root.querySelector(".ks-mitf-rail"), railA = {};
    if (rail) Array.prototype.forEach.call(rail.querySelectorAll("a"), function (a) { railA[a.getAttribute("href").slice(1)] = a; });
    /* bottom bar + sheet (phones) */
    var bb = document.createElement("div"); bb.className = "ks-mitf-bar"; bb.hidden = true;
    bb.innerHTML = '<button type="button" class="ks-mitf-step" data-d="-1" aria-label="Previous move">‹</button><button type="button" class="ks-mitf-open" aria-haspopup="dialog" aria-expanded="false"><span class="ks-sr">Open the list: </span><span class="ks-mitf-where"></span><span class="ks-mitf-cur"></span></button><button type="button" class="ks-mitf-step" data-d="1" aria-label="Next move">›</button>';
    var sh = document.createElement("div"); sh.className = "ks-mitf-sheet"; sh.hidden = true;
    sh.innerHTML = '<div class="ks-mitf-scrim"></div><div class="ks-mitf-panel" role="dialog" aria-modal="true" aria-label="All moves" tabindex="-1"><div class="ks-mitf-panel-h"><p>All moves</p><button type="button" class="ks-mitf-close">Close</button></div></div>';
    var sheetPickers = [];
    if (ov) Array.prototype.forEach.call(ov.querySelectorAll(".ks-mitf-cols"), function (g, gi) {
      var c = g.cloneNode(true), oldBar = c.querySelector(".ks-mitf-levels"); if (oldBar) oldBar.remove();
      Array.prototype.forEach.call(c.querySelectorAll("[id]"), function (x) { x.removeAttribute("id"); });
      var lbl = g.getAttribute("data-track-label");
      if (lbl && ov.querySelectorAll(".ks-mitf-cols").length > 1) { var h = document.createElement("p"); h.className = "ks-mitf-sheet-track"; h.textContent = lbl; sh.querySelector(".ks-mitf-panel").appendChild(h); }
      sh.querySelector(".ks-mitf-panel").appendChild(c); sheetPickers.push(tabs(c, "ks-mitf-b" + gi, remember));
      c.addEventListener("click", function (e) {
        var a = e.target.closest("a[href^='#']"); if (!a) return; e.preventDefault();
        var el = byId[a.getAttribute("href").slice(1)]; closeSheet(); go(el); track("select_content", { content_type: "mitf_nav", item_id: el ? el.id : "" });
      });
    });
    var hostEl = root.closest(".sqs-block") ? document.body : root; document.body.appendChild(bb); document.body.appendChild(sh); void hostEl;
    var opener = bb.querySelector(".ks-mitf-open"), now = null;
    function openSheet(kb) {
      if (now) { var lv = now.getAttribute("data-level"); sheetPickers.forEach(function (sp) { if (sp.has(lv)) sp.pickLevel(lv); }); }
      Array.prototype.forEach.call(sh.querySelectorAll("a[data-id]"), function (a) { if (now && a.getAttribute("data-id") === now.id) a.setAttribute("aria-current", "location"); else a.removeAttribute("aria-current"); });
      sh.hidden = false; document.documentElement.classList.add("ks-mitf-lock"); opener.setAttribute("aria-expanded", "true");
      var c = sh.querySelector("[aria-current]") || sh.querySelector("[aria-selected=true]");
      if (kb && c) c.focus(); else { sh.querySelector(".ks-mitf-panel").focus({ preventScroll: true }); if (c) c.scrollIntoView({ block: "nearest" }); }
    }
    function closeSheet() { if (sh.hidden) return; sh.hidden = true; document.documentElement.classList.remove("ks-mitf-lock"); opener.setAttribute("aria-expanded", "false"); }
    opener.addEventListener("click", function (e) { openSheet(e.detail === 0); track("select_content", { content_type: "mitf_sheet", item_id: now ? now.id : "" }); });
    sh.querySelector(".ks-mitf-close").addEventListener("click", function () { closeSheet(); opener.focus(); });
    sh.querySelector(".ks-mitf-scrim").addEventListener("click", function () { closeSheet(); opener.focus(); });
    trapFocus(sh);
    Array.prototype.forEach.call(bb.querySelectorAll(".ks-mitf-step"), function (s) {
      s.addEventListener("click", function () { var i = now ? moves.indexOf(now) + +s.getAttribute("data-d") : 0; if (i >= 0 && i < moves.length) { go(moves[i]); track("select_content", { content_type: "mitf_step", item_id: moves[i].id }); } });
    });
    var mq = window.matchMedia("(max-width: 767px)"), tick = false, mainEl = root.querySelector(".ks-mitf-main");
    function upd() {
      tick = false;
      var line = headH() + window.innerHeight * 0.35, found = null;
      for (var i = 0; i < moves.length; i++) if (moves[i].getBoundingClientRect().top <= line) found = moves[i];
      if (found !== now) {
        if (now && railA[now.id]) railA[now.id].removeAttribute("aria-current");
        now = found;
        if (now && railA[now.id]) { railA[now.id].setAttribute("aria-current", "location"); }
        Array.prototype.forEach.call(rail ? rail.querySelectorAll(".ks-mitf-rail-l") : [], function (a) { var on = !!now && a.getAttribute("href").slice(1) === now.getAttribute("data-level"); a.classList.toggle("is-in", on); a.parentNode.classList.toggle("is-in", on); });
        var m = now || moves[0], f = info(m);
        bb.querySelector(".ks-mitf-where").textContent = f.level + " · " + f.n + " of " + f.of;
        bb.querySelector(".ks-mitf-cur").textContent = f.name;
        var ix = moves.indexOf(m); bb.querySelector('[data-d="-1"]').disabled = !now || ix <= 0; bb.querySelector('[data-d="1"]').disabled = ix >= moves.length - 1;
      }
      var r = mainEl.getBoundingClientRect(), show = mq.matches && r.top < window.innerHeight * 0.4 && r.bottom > window.innerHeight * 0.6;
      if (bb.hidden === show) bb.hidden = !show;
      document.documentElement.classList.toggle("ks-mitf-has-bar", show);
    }
    window.addEventListener("scroll", function () { if (!tick) { tick = true; requestAnimationFrame(upd); } }, { passive: true });
    window.addEventListener("resize", upd); upd();
    mitfViewer(root, moves.filter(function (m) { return m.querySelector(".ks-mitf-zoom"); }), info);
  }
  function trapFocus(box) {
    box.addEventListener("keydown", function (e) {
      if (e.key !== "Tab") return;
      var vis = Array.prototype.filter.call(box.querySelectorAll("button:not([disabled]), a[href], [tabindex='0']"), function (x) { return x.offsetParent && x.tabIndex >= 0; });
      if (!vis.length) return; var first = vis[0], last = vis[vis.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); } else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
  }
  function mitfViewer(root, moves, info) {
    var v = document.createElement("div"); v.className = "ks-mitf-viewer"; v.hidden = true; v.setAttribute("role", "dialog"); v.setAttribute("aria-modal", "true");
    v.innerHTML = '<div class="ks-mitf-v-top"><p class="ks-mitf-v-where"></p><button type="button" class="ks-mitf-v-close" aria-label="Close">Close ×</button></div>' +
      '<div class="ks-mitf-v-body"><div class="ks-mitf-v-stage"><img alt=""></div><div class="ks-mitf-v-text"><h2></h2><div class="ks-mitf-v-desc"></div></div></div>' +
      '<div class="ks-mitf-v-nav"><button type="button" data-d="-1"><span aria-hidden="true">‹</span> <span class="ks-mitf-v-lbl"></span></button><p class="ks-mitf-v-tip">Tap the diagram to zoom</p><button type="button" data-d="1"><span class="ks-mitf-v-lbl"></span> <span aria-hidden="true">›</span></button></div>';
    document.body.appendChild(v); trapFocus(v);
    var img = v.querySelector("img"), stage = v.querySelector(".ks-mitf-v-stage"), cur = -1, back = null;
    function show(i) {
      cur = i; var m = moves[i], f = info(m), a = m.querySelector(".ks-mitf-zoom");
      v.classList.remove("is-zoom"); img.src = a.getAttribute("href"); img.alt = m.querySelector("img").alt;
      img.width = +a.getAttribute("data-w"); img.height = +a.getAttribute("data-h");
      v.querySelector(".ks-mitf-v-where").textContent = f.level + " · " + f.n + " of " + f.of;
      v.querySelector("h2").textContent = f.name; v.setAttribute("aria-label", f.name);
      v.querySelector(".ks-mitf-v-desc").innerHTML = m.querySelector(".ks-mitf-desc").innerHTML;
      var p = v.querySelector('[data-d="-1"]'), n = v.querySelector('[data-d="1"]');
      p.disabled = i <= 0; n.disabled = i >= moves.length - 1;
      p.querySelector(".ks-mitf-v-lbl").textContent = i > 0 ? info(moves[i - 1]).name : "";
      n.querySelector(".ks-mitf-v-lbl").textContent = i < moves.length - 1 ? info(moves[i + 1]).name : "";
      stage.scrollTop = 0; stage.scrollLeft = 0; v.querySelector(".ks-mitf-v-text").scrollTop = 0;
      track("select_content", { content_type: "diagram", item_id: m.id });
    }
    function open(i, from) { back = from; show(i); v.hidden = false; document.documentElement.classList.add("ks-mitf-lock"); v.querySelector(".ks-mitf-v-close").focus(); }
    function close() {
      if (v.hidden) return; v.hidden = true; document.documentElement.classList.remove("ks-mitf-lock");
      var m = moves[cur]; if (m && !back) back = m.querySelector(".ks-mitf-zoom");
      if (back && !m.contains(back)) back = m.querySelector(".ks-mitf-zoom");
      if (m) { var r = m.getBoundingClientRect(); if (r.top < 0 || r.top > window.innerHeight) m.scrollIntoView({ block: "start" }); }
      if (back) try { back.focus({ preventScroll: true }); } catch (e) { /* ignore */ }
    }
    root.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest(".ks-mitf-zoom"); if (!a) return;
      e.preventDefault(); open(moves.indexOf(a.closest(".ks-mitf-move")), a);
    });
    v.querySelector(".ks-mitf-v-close").addEventListener("click", close);
    Array.prototype.forEach.call(v.querySelectorAll(".ks-mitf-v-nav button"), function (b) {
      b.addEventListener("click", function () { var i = cur + +b.getAttribute("data-d"); if (i >= 0 && i < moves.length) show(i); });
    });
    document.addEventListener("keydown", function (e) {
      if (v.hidden) return;
      if (e.key === "Escape") { close(); return; }
      if (e.target.closest && e.target.closest("button") && (e.key === "Enter" || e.key === " ")) return;
      if (e.key === "ArrowRight" && cur < moves.length - 1) { e.preventDefault(); show(cur + 1); }
      else if (e.key === "ArrowLeft" && cur > 0) { e.preventDefault(); show(cur - 1); }
    });
    img.addEventListener("click", function (e) {
      var on = !v.classList.contains("is-zoom"), rx = e.offsetX / img.clientWidth, ry = e.offsetY / img.clientHeight;
      v.classList.toggle("is-zoom", on);
      if (on) { stage.scrollLeft = rx * img.clientWidth - stage.clientWidth / 2; stage.scrollTop = ry * img.clientHeight - stage.clientHeight / 2; }
    });
    /* swipe between moves (not while zoomed) */
    var sx = null, sy = null;
    stage.addEventListener("touchstart", function (e) { if (e.touches.length === 1 && !v.classList.contains("is-zoom")) { sx = e.touches[0].clientX; sy = e.touches[0].clientY; } else sx = null; }, { passive: true });
    stage.addEventListener("touchend", function (e) {
      if (sx === null) return; var dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy; sx = null;
      if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.5) { var i = cur + (dx < 0 ? 1 : -1); if (i >= 0 && i < moves.length) show(i); }
    }, { passive: true });
  }

  /* ---------------------------------------------------------------- MITF navigator (v2.11)
     Long one-page references of Moves in the Field (22 diagrams, ~21 000 px on a phone). On phones:
     a "choose your test" switcher replaces the long table of contents; a bottom bar shows where you are
     (level · n of N), steps to the previous/next move and opens the full list. Every move heading gets a
     "Level · n of N" label; anchors land below the fixed mobile header. Built from the page's own anchors
     (empty <div id="…"> in Code Blocks); anything unexpected → the page is left as is. */
  var MITF_PAGES = { "/adaptive-skating-moves-in-the-field": { levelRe: /^Adaptive Skating (.+?) Moves in the Field$/, key: "adaptive" } };
  function mitfNav() {
    var path = location.pathname.replace(/\/+$/, "") || "/", cfg = MITF_PAGES[path];
    if (!cfg || document.querySelector(".ks-mitf-nav")) return;
    var anchors = document.querySelectorAll(".sqs-block-code div[id]"), levels = [], cur = null, all = [];
    var hs = Array.prototype.slice.call(document.querySelectorAll(".sqs-block-html h3"));
    for (var i = 0; i < anchors.length; i++) {
      var a = anchors[i], id = a.id, lm = id.match(cfg.levelRe);
      if (lm) { cur = { name: lm[1], id: id, el: a, moves: [] }; levels.push(cur); continue; }
      if (!cur) continue;
      var h = null; for (var j = 0; j < hs.length; j++) if (hs[j].textContent.replace(/\s+/g, " ").trim() === id) { h = hs[j]; break; }
      if (!h) continue;
      var mv = { name: id, id: id, el: a, h: h, level: cur, n: cur.moves.length + 1 };
      cur.moves.push(mv); all.push(mv);
    }
    if (levels.length < 2 || all.length < 4) return;
    var esc = function (s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;"); };
    var bar = document.querySelector(".Mobile-bar--top");
    function headH() { return bar && getComputedStyle(bar).position === "fixed" ? bar.offsetHeight : 0; }
    function go(item, how) {
      var y = (item.k || item.el).getBoundingClientRect().top + window.pageYOffset - headH() - 14;
      window.scrollTo({ top: Math.max(0, y), behavior: how || "smooth" });
      try { history.replaceState(null, "", "#" + encodeURIComponent(item.id)); } catch (e) { /* ignore */ }
      if (item.h) { item.h.setAttribute("tabindex", "-1"); item.h.setAttribute("data-ks-mitf-h", ""); try { item.h.focus({ preventScroll: true }); } catch (e) { /* ignore */ } }
      track("select_content", { content_type: "mitf_nav", item_id: item.id });
    }
    var byId = {}; levels.forEach(function (l) { byId[l.id] = l; }); all.forEach(function (m) { byId[m.id] = m; });
    /* labels above each move heading + anchors that clear the fixed header */
    all.forEach(function (m) {
      var k = document.createElement("p"); k.className = "ks-mitf-kicker";
      k.textContent = m.level.name + " · " + m.n + " of " + m.level.moves.length; m.h.parentNode.insertBefore(k, m.h); m.k = k;
    });
    var store = "ks-mitf-" + cfg.key, saved = null; try { saved = localStorage.getItem(store); } catch (e) { /* ignore */ }
    var sel = 0; levels.forEach(function (l, i) { if (l.name === saved) sel = i; });
    /* one list component, used on the page and in the sheet */
    function list(uid) {
      var w = document.createElement("div"); w.className = "ks-mitf-list";
      w.innerHTML = '<div class="ks-mitf-levels" role="tablist" aria-label="Test level">' + levels.map(function (l, i) {
        return '<button type="button" role="tab" id="' + uid + "-t" + i + '" aria-controls="' + uid + "-p" + i + '" aria-selected="' + (i === sel) + '" tabindex="' + (i === sel ? 0 : -1) + '" data-i="' + i + '"><span>' + esc(l.name) + "</span><small>" + l.moves.length + " moves</small></button>";
      }).join("") + "</div>" + levels.map(function (l, i) {
        return '<ol class="ks-mitf-moves" role="tabpanel" id="' + uid + "-p" + i + '" aria-labelledby="' + uid + "-t" + i + '"' + (i === sel ? "" : " hidden") + ">" + l.moves.map(function (m) {
          return '<li><a href="#' + esc(encodeURIComponent(m.id)) + '" data-id="' + esc(m.id) + '"><span class="ks-mitf-n">' + m.n + '</span><span class="ks-mitf-name">' + esc(m.name) + "</span></a></li>";
        }).join("") + "</ol>";
      }).join("");
      var tabs = w.querySelectorAll('[role="tab"]');
      function pick(i, focus) {
        for (var t = 0; t < tabs.length; t++) { var on = t === i; tabs[t].setAttribute("aria-selected", on); tabs[t].tabIndex = on ? 0 : -1; w.querySelector("#" + uid + "-p" + t).hidden = !on; }
        if (focus) tabs[i].focus();
      }
      w.addEventListener("click", function (e) {
        var b = e.target.closest("[role=tab]");
        if (b) { var i = +b.getAttribute("data-i"); pick(i); sel = i; try { localStorage.setItem(store, levels[i].name); } catch (e2) { /* ignore */ } track("select_content", { content_type: "mitf_level", item_id: levels[i].name }); return; }
        var a = e.target.closest("a[data-id]"); if (!a) return;
        e.preventDefault(); closeSheet(); go(byId[a.getAttribute("data-id")]);
      });
      w.addEventListener("keydown", function (e) {
        var b = e.target.closest("[role=tab]"); if (!b) return;
        var i = +b.getAttribute("data-i"), n = tabs.length;
        if (e.key === "ArrowRight") i = (i + 1) % n; else if (e.key === "ArrowLeft") i = (i - 1 + n) % n; else if (e.key === "Home") i = 0; else if (e.key === "End") i = n - 1; else return;
        e.preventDefault(); pick(i, true); sel = i;
      });
      w.ksPick = pick;
      return w;
    }
    /* 1. on the page: replaces the 4-column table of contents on phones */
    var nav = document.createElement("nav"); nav.className = "ks-mitf-nav"; nav.setAttribute("aria-label", "Moves by test level");
    nav.innerHTML = '<p class="ks-mitf-t">Choose your test</p>'; var pageList = list("ks-mitf-a"); nav.appendChild(pageList);
    var oldToc = [], blocks = document.querySelectorAll(".sqs-block-html");
    for (var b = 0; b < blocks.length; b++) {
      var ls = blocks[b].querySelectorAll("a"), inner = 0;
      for (var q = 0; q < ls.length; q++) if ((ls[q].getAttribute("href") || "").charAt(0) === "#") inner++;
      if (ls.length && inner === ls.length) { oldToc.push(blocks[b]); blocks[b].classList.add("ks-mitf-oldtoc"); }
    }
    if (!oldToc.length) return;
    /* right under the page title (above the bridge box), else above the old table of contents */
    var h1 = document.querySelector(".sqs-block-html h1"), h1b = h1 && h1.closest(".sqs-block");
    if (h1b) h1b.parentNode.insertBefore(nav, h1b.nextSibling);
    else { var host = oldToc[0].closest(".sqs-row") || oldToc[0]; host.parentNode.insertBefore(nav, host); }
    /* 2. bottom bar + sheet (phones) */
    var bb = document.createElement("div"); bb.className = "ks-mitf-bar"; bb.hidden = true;
    bb.innerHTML = '<button type="button" class="ks-mitf-step" data-d="-1" aria-label="Previous move">‹</button>' +
      '<button type="button" class="ks-mitf-open" aria-haspopup="dialog" aria-expanded="false"><span class="ks-sr">Open the list: </span><span class="ks-mitf-where"></span><span class="ks-mitf-cur"></span></button>' +
      '<button type="button" class="ks-mitf-step" data-d="1" aria-label="Next move">›</button>';
    var sh = document.createElement("div"); sh.className = "ks-mitf-sheet"; sh.hidden = true;
    sh.innerHTML = '<div class="ks-mitf-scrim"></div><div class="ks-mitf-panel" role="dialog" aria-modal="true" aria-label="All moves"><div class="ks-mitf-panel-h"><p>All moves</p><button type="button" class="ks-mitf-close">Close</button></div></div>';
    var sheetList = list("ks-mitf-b"); sh.querySelector(".ks-mitf-panel").appendChild(sheetList);
    document.body.appendChild(bb); document.body.appendChild(sh);
    var opener = bb.querySelector(".ks-mitf-open"), now = null;
    function openSheet(kb) {
      if (now) { var li = levels.indexOf(now.level); sheetList.ksPick(li); }
      Array.prototype.forEach.call(sheetList.querySelectorAll("a[data-id]"), function (a) { if (now && a.getAttribute("data-id") === now.id) a.setAttribute("aria-current", "location"); else a.removeAttribute("aria-current"); });
      sh.hidden = false; document.documentElement.classList.add("ks-mitf-lock"); opener.setAttribute("aria-expanded", "true");
      var c = sheetList.querySelector("[aria-current]") || sheetList.querySelector("[aria-selected=true]");
      if (c) { if (kb) c.focus(); else { sh.querySelector(".ks-mitf-panel").setAttribute("tabindex", "-1"); sh.querySelector(".ks-mitf-panel").focus({ preventScroll: true }); c.scrollIntoView({ block: "nearest" }); } }
    }
    function closeSheet() { if (sh.hidden) return; sh.hidden = true; document.documentElement.classList.remove("ks-mitf-lock"); opener.setAttribute("aria-expanded", "false"); }
    opener.addEventListener("click", function (e) { openSheet(e.detail === 0); track("select_content", { content_type: "mitf_sheet", item_id: now ? now.id : "" }); });
    sh.querySelector(".ks-mitf-close").addEventListener("click", function () { closeSheet(); opener.focus(); });
    sh.querySelector(".ks-mitf-scrim").addEventListener("click", function () { closeSheet(); opener.focus(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !sh.hidden) { closeSheet(); opener.focus(); } });
    sh.addEventListener("keydown", function (e) { /* keep focus inside */
      if (e.key !== "Tab") return;
      var f = sh.querySelectorAll("button:not([tabindex='-1']), a:not([hidden])"), vis = Array.prototype.filter.call(f, function (x) { return x.offsetParent; });
      if (!vis.length) return; var first = vis[0], last = vis[vis.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); } else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    Array.prototype.forEach.call(bb.querySelectorAll(".ks-mitf-step"), function (s) {
      s.addEventListener("click", function () {
        var d = +s.getAttribute("data-d"), i = now ? all.indexOf(now) + d : 0;
        if (i >= 0 && i < all.length) go(all[i]);
      });
    });
    var mq = window.matchMedia("(max-width: 767px)"), tick = false, endEl = document.querySelector("footer, .Footer");
    function upd() {
      tick = false;
      if (!mq.matches) { bb.hidden = true; return; }
      var line = headH() + window.innerHeight * 0.35, found = null;
      for (var i = 0; i < all.length; i++) if (all[i].el.getBoundingClientRect().top <= line) found = all[i];
      var navBottom = nav.getBoundingClientRect().bottom, end = endEl ? endEl.getBoundingClientRect().top < window.innerHeight * 0.6 : false;
      var show = navBottom < 0 && !end;
      if (bb.hidden === show) bb.hidden = !show;
      document.documentElement.classList.toggle("ks-mitf-has-bar", show);
      if (found !== now) {
        now = found || all[0];
        bb.querySelector(".ks-mitf-where").textContent = now.level.name + " · " + now.n + " of " + now.level.moves.length;
        bb.querySelector(".ks-mitf-cur").textContent = now.name;
        var ix = all.indexOf(now); bb.querySelector('[data-d="-1"]').disabled = ix <= 0; bb.querySelector('[data-d="1"]').disabled = ix >= all.length - 1;
      }
    }
    window.addEventListener("scroll", function () { if (!tick) { tick = true; requestAnimationFrame(upd); } }, { passive: true });
    window.addEventListener("resize", upd); upd();
    /* a shared link with #anchor: land below the fixed header */
    if (location.hash) { var t0 = null; try { t0 = byId[decodeURIComponent(location.hash.slice(1))]; } catch (e) { /* ignore */ } if (t0) setTimeout(function () { go(t0, "auto"); }, 400); }
    /* the old desktop table of contents also lands below the header */
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest(".ks-mitf-oldtoc a[href^='#']"); if (!a) return;
      var t = null; try { t = byId[decodeURIComponent(a.getAttribute("href").slice(1))]; } catch (e2) { /* ignore */ }
      if (t) { e.preventDefault(); go(t); }
    });
  }
  function siteWide() { try { liteVideos(); } catch (e) { warn(e); } try { bridges(); } catch (e) { warn(e); } try { bookCta(); } catch (e) { warn(e); } try { mitfNav(); } catch (e) { warn(e); } }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", siteWide); else siteWide();
  /* Squarespace 7.0 templates with Ajax page loading */
  window.addEventListener("mercury:load", init);
})();
