/* Krigor Studio — Solo Ice Dance Rules Hub. Progressive enhancement only: every rule is in the HTML already. */
(function () {
  "use strict";

  function init() {
    var roots = document.querySelectorAll("[data-rules-hub]:not([data-ks-init])");
    if (roots.length) { try { skipLink(roots[0]); } catch (e) { warn(e); } }
    for (var i = 0; i < roots.length; i++) {
      var root = roots[i];
      root.setAttribute("data-ks-init", "1");
      try { copyLinks(root); } catch (e) { warn(e); }
      try { toc(root); } catch (e) { warn(e); }
      try { filters(root); } catch (e) { warn(e); }
      try { scrollHints(root); } catch (e) { warn(e); }
      try { search(root); } catch (e) { warn(e); }
    }
  }
  function warn(e) { if (window.console) console.warn("[ks-rules]", e); }

  /* ---------- analytics: GA4 via gtag (falls back to dataLayer; silently no-op without either) */
  function track(name, params) {
    try {
      if (typeof window.gtag === "function") window.gtag("event", name, params);
      else if (window.dataLayer && window.dataLayer.push) window.dataLayer.push({ event: name, params: params });
    } catch (e) { /* analytics must never break the page */ }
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
  function scrollHints(root) {
    var wraps = root.querySelectorAll(".ks-rules-table-wrap");
    function check() {
      for (var i = 0; i < wraps.length; i++) wraps[i].classList.toggle("ks-rules-scrolls", wraps[i].scrollWidth > wraps[i].clientWidth + 2);
    }
    check();
    window.addEventListener("resize", check);
  }

  /* ---------- search (client-side, index loaded on first use) */
  function search(root) {
    var box = root.querySelector(".ks-rules-search");
    if (!box) return;
    var input = box.querySelector("input");
    var list = box.querySelector(".ks-rules-results");
    var status = box.querySelector(".ks-rules-status");
    var url = box.getAttribute("data-ks-index");
    if (status && !status.hasAttribute("aria-live")) status.setAttribute("aria-live", "polite");
    var index = null, loading = null, shown = 20, active = -1, last = [];
    var page = root.getAttribute("data-page") || "hub";
    var sentQ = null, sendTimer = null;
    /* one "search" event per settled query (typing pauses 1.5 s, or a result is opened) */
    function report(q) {
      q = (q || "").trim().toLowerCase().slice(0, 100);
      if (!q || q === sentQ || !index) return;
      sentQ = q;
      track("search", { search_term: q, results_count: last.length, search_page: page });
    }

    function prep(data) {
      index = (Array.isArray(data) ? data : []).map(function (r) {
        r._t = norm(r.title || ""); r._x = norm(r.text || r.excerpt || ""); r._c = (r.codes || []).map(norm);
        return r;
      });
      return index;
    }
    function load() {
      if (index) return Promise.resolve(index);
      var inline = root.querySelector("script[data-ks-index-inline]");
      if (inline) {
        try { return Promise.resolve(prep(JSON.parse(inline.textContent))); }
        catch (e) { warn(e); status.textContent = "Search is unavailable right now. Browse the chapters below."; return Promise.reject(e); }
      }
      if (!loading) {
        status.textContent = "Loading search…";
        loading = fetch(url, { credentials: "omit" }).then(function (r) {
          if (!r.ok) throw new Error("HTTP " + r.status);
          return r.json();
        }).then(function (data) {
          prep(data);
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
    var TYPE = { section: "Section", rule: "Rule", "level-table": "Level table", table: "Table", text: "Text", illustration: "Illustration" };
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
      var ids = last.map(function (r) { return r.id; });
      last = last.filter(function (r) {
        if (r.type !== "section") return true;
        return !ids.some(function (id) { return id !== r.id && id.indexOf(r.id + "-") === 0; });
      });
      if (!last.length) { status.textContent = "No matching rules found. Try another term."; return; }
      status.textContent = last.length + " result" + (last.length === 1 ? "" : "s");
      last.slice(0, shown).forEach(function (r, i) {
        var li = document.createElement("li"); li.setAttribute("role", "option"); li.id = "ks-rules-opt-" + i;
        var a = document.createElement("a"); a.href = r.url; a.setAttribute("data-ks-rid", r.id); a.setAttribute("data-ks-pos", String(i + 1));
        var t = document.createElement("span"); t.className = "ks-rules-r-title"; highlight(t, r.title, terms);
        if (r.new) { var nb = document.createElement("span"); nb.className = "ks-rules-badge-new"; nb.textContent = "New"; t.appendChild(nb); }
        var m = document.createElement("span"); m.className = "ks-rules-r-meta";
        m.textContent = (TYPE[r.type] || "Text") + " · " + r.chapter + (r.sourcePages && r.sourcePages.length ? " · p. " + r.sourcePages[0] : "");
        var ex = document.createElement("span"); ex.className = "ks-rules-r-ex"; highlight(ex, snippet(r.text || r.excerpt || "", terms), terms);
        a.appendChild(t); a.appendChild(m); a.appendChild(ex); li.appendChild(a); list.appendChild(li);
      });
      if (last.length > shown) {
        var more = document.createElement("li"); var b = document.createElement("button");
        b.type = "button"; b.className = "ks-rules-more"; b.textContent = "Show more (" + (last.length - shown) + ")";
        b.addEventListener("click", function () { shown += 20; render(input.value); });
        more.appendChild(b); list.appendChild(more);
      }
    }
    var timer = null;
    function onInput() {
      clearTimeout(timer);
      timer = setTimeout(function () {
        var q = input.value.trim(); shown = 20;
        try {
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
      track("select_content", { content_type: "rules_search_result", item_id: a.getAttribute("data-ks-rid"),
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
    if (q0) { input.value = q0; onInput(); }
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
  /* Squarespace 7.0 templates with Ajax page loading */
  window.addEventListener("mercury:load", init);
})();
