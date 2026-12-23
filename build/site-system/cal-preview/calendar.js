/* Krigor Studio — competition calendar widget (v1, 23 Dec 2026)
 * Renders data/calendar/calendar.json (built daily from official U.S. Figure Skating and ISU sources by
 * tools/calendar/collect.py) into <div id="ks-cal" data-src="…" data-ics="…"></div>.
 * Upcoming events first; past events of each group folded; Google / Apple / Outlook links; schema.org Event
 * JSON-LD for upcoming events is added at run time, so it is always in sync with the data file.
 * Visual design adapted from the owner's calendar package (widget_template.html).
 */
(function () {
  "use strict";
  var root = document.getElementById("ks-cal");
  if (!root || root.getAttribute("data-ks-ready")) return;
  root.setAttribute("data-ks-ready", "1");
  root.classList.add("ks-cal");
  var SRC = (root.getAttribute("data-src") || "").split("|").filter(Boolean);
  var ICS = root.getAttribute("data-ics") || "";
  var US_STATES = "Alabama,Alaska,Arizona,Arkansas,California,Colorado,Connecticut,Delaware,Florida,Georgia,Hawaii,Idaho,Illinois,Indiana,Iowa,Kansas,Kentucky,Louisiana,Maine,Maryland,Massachusetts,Michigan,Minnesota,Mississippi,Missouri,Montana,Nebraska,Nevada,New Hampshire,New Jersey,New Mexico,New York,North Carolina,North Dakota,Ohio,Oklahoma,Oregon,Pennsylvania,Rhode Island,South Carolina,South Dakota,Tennessee,Texas,Utah,Vermont,Virginia,Washington,West Virginia,Wisconsin,Wyoming,District of Columbia".split(",");
  var M = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."];
  var CSS = [
    ".ks-cal{font-family:inherit;color:#14191b;max-width:900px;margin:0 auto;line-height:1.5}",
    ".ks-cal *{box-sizing:border-box}",
    ".ks-cal-card{background:#fff;border:1px solid #dfe5e5;border-radius:14px;overflow:hidden}",
    ".ks-cal-head{background:#0b2b2a;color:#fff;padding:22px 24px 18px;border-bottom:4px solid #0F6E6A}",
    ".ks-cal-head h2{margin:0 0 4px;font-size:22px;line-height:1.2;color:#fff!important}",
    ".ks-cal-head p{margin:0 0 12px;font-size:14px;color:#cfe7e5}",
    ".ks-cal-btns{display:flex;flex-wrap:wrap;gap:8px;align-items:center}",
    ".ks-cal-btn{display:inline-flex;flex:0 0 auto;height:auto;align-items:center;gap:6px;min-height:44px;padding:10px 16px;border-radius:999px;font-weight:600;font-size:14px;text-decoration:none!important;border:1.5px solid #fff;color:#fff!important;background:transparent}",
    ".ks-cal-btn.is-primary{background:#fff;color:#0b2b2a!important}",
    ".ks-cal-btn:focus-visible,.ks-cal a:focus-visible,.ks-cal button:focus-visible{outline:3px solid #f0b429;outline-offset:2px}",
    ".ks-cal-upd{margin:12px 0 0!important;font-size:12.5px!important;color:#a9cfcc!important}",
    ".ks-cal-bar{display:flex;flex-wrap:wrap;gap:6px;padding:14px 24px;border-bottom:1px solid #edf1f1}",
    ".ks-cal-pill{font:inherit;font-size:13px;font-weight:600;color:#0F6E6A;background:#e7f4f3;border:0;border-radius:999px;padding:8px 13px;min-height:36px;cursor:pointer}",
    ".ks-cal-pill[aria-pressed=true]{background:#0F6E6A;color:#fff}",
    ".ks-cal-body{padding:4px 24px 8px}",
    ".ks-cal-h3{margin:20px 0 6px!important;font-size:13px!important;font-weight:700!important;text-transform:uppercase;letter-spacing:.06em;color:#0F6E6A!important}",
    ".ks-cal-row{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 0;border-bottom:1px solid #f0f3f3;flex-wrap:wrap}",
    ".ks-cal-row:last-child{border-bottom:0}",
    ".ks-cal-info{flex:1;min-width:220px}",
    ".ks-cal-name{font-weight:600;font-size:15.5px;color:#14191b}",
    ".ks-cal-name a{color:#14191b!important;text-decoration:none;border-bottom:1px dotted #0F6E6A}",
    ".ks-cal-meta{font-size:13.5px;color:#55605f}",
    ".ks-cal-tag{display:inline-block;font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.03em;padding:2px 7px;border-radius:4px;margin-right:6px;background:#e7f4f3;color:#0F6E6A}",
    ".ks-cal-now{background:#fff4d6;color:#7a5200}",
    ".ks-cal-add{display:inline-flex;align-self:center;flex:0 0 auto;height:auto;align-items:center;gap:6px;min-height:40px;padding:8px 13px;border-radius:8px;border:1.5px solid #d5dddd;background:#f6f8f8;color:#14191b!important;text-decoration:none!important;font-size:13px;font-weight:600;white-space:nowrap}",
    ".ks-cal-add:hover{border-color:#0F6E6A;background:#e7f4f3}",
    ".ks-cal details{border-top:1px solid #edf1f1}",
    ".ks-cal summary{cursor:pointer;list-style:none;padding:14px 0;font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:#55605f;display:flex;justify-content:space-between;gap:10px}",
    ".ks-cal summary::-webkit-details-marker{display:none}",
    ".ks-cal summary::after{content:'+';font-size:18px;line-height:1;color:#0F6E6A}",
    ".ks-cal details[open]>summary::after{content:'–'}",
    ".ks-cal-count{font-weight:600;text-transform:none;letter-spacing:0;color:#7c8786}",
    ".ks-cal-past{opacity:.72}",
    ".ks-cal-foot{padding:14px 24px 20px;font-size:12.5px;color:#66706f;border-top:1px solid #edf1f1}",
    ".ks-cal-foot a{color:#0F6E6A}",
    ".ks-cal-empty{padding:16px 0;color:#55605f}",
    "@media (max-width:640px){.ks-cal-head,.ks-cal-bar,.ks-cal-body,.ks-cal-foot{padding-left:16px;padding-right:16px}.ks-cal-row{flex-direction:column;align-items:flex-start}.ks-cal-add{width:100%;justify-content:center}}"
  ].join("");

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }
  function p(iso) { var a = String(iso).split("-"); return { y: +a[0], m: +a[1], d: +a[2] }; }
  function range(s, e) {
    var a = p(s), b = p(e);
    if (s === e) return M[a.m - 1] + " " + a.d + ", " + a.y;
    if (a.y === b.y && a.m === b.m) return M[a.m - 1] + " " + a.d + "–" + b.d + ", " + a.y;
    if (a.y === b.y) return M[a.m - 1] + " " + a.d + " – " + M[b.m - 1] + " " + b.d + ", " + a.y;
    return M[a.m - 1] + " " + a.d + ", " + a.y + " – " + M[b.m - 1] + " " + b.d + ", " + b.y;
  }
  function todayISO() {
    var t = new Date();
    return t.getFullYear() + "-" + ("0" + (t.getMonth() + 1)).slice(-2) + "-" + ("0" + t.getDate()).slice(-2);
  }
  function gcal(ev) {
    return "https://calendar.google.com/calendar/render?action=TEMPLATE&text=" + encodeURIComponent(ev.name) +
      "&dates=" + ev.start.replace(/-/g, "") + "/" + ev.endExclusive.replace(/-/g, "") +
      "&location=" + encodeURIComponent(ev.location === "TBD" ? "" : ev.location) +
      "&details=" + encodeURIComponent("Official source: " + ev.sourceUrl + "\nVia krigorstudio.com — always confirm dates with the organizer.");
  }
  function row(ev, today) {
    var r = el("div", "ks-cal-row" + (ev.end < today ? " ks-cal-past" : ""));
    var info = el("div", "ks-cal-info");
    var name = el("div", "ks-cal-name");
    var href = ev.url || ev.sourceUrl;
    var a = el("a", null, ev.name);
    a.href = href; a.target = "_blank"; a.rel = "noopener";
    name.appendChild(a);
    info.appendChild(name);
    var meta = el("div", "ks-cal-meta");
    if (ev.start <= today && ev.end >= today) meta.appendChild(el("span", "ks-cal-tag ks-cal-now", "Now"));
    if (ev.discipline) meta.appendChild(el("span", "ks-cal-tag", ev.discipline));
    meta.appendChild(document.createTextNode(range(ev.start, ev.end) + " · " + (ev.location === "TBD" ? "Location TBD" : ev.location)));
    info.appendChild(meta);
    r.appendChild(info);
    if (ev.end >= today) {
      var b = el("a", "ks-cal-add", "Add to Google Calendar");
      b.href = gcal(ev); b.target = "_blank"; b.rel = "noopener";
      b.setAttribute("aria-label", "Add " + ev.name + " to Google Calendar");
      r.appendChild(b);
    }
    return r;
  }
  function jsonld(groups, today) {
    var graph = [];
    groups.forEach(function (g) {
      g.events.forEach(function (ev) {
        if (ev.end < today) return;
        var place = { "@type": "Place", "name": ev.location === "TBD" ? "Location to be announced" : ev.location };
        var parts = ev.location.split(", ");
        if (ev.location !== "TBD" && parts.length === 2) {
          place.address = US_STATES.indexOf(parts[1]) >= 0 ?
            { "@type": "PostalAddress", "addressLocality": parts[0], "addressRegion": parts[1], "addressCountry": "US" } :
            { "@type": "PostalAddress", "addressLocality": parts[0], "addressCountry": parts[1] };
        }
        var o = {
          "@type": "SportsEvent", "name": ev.name, "startDate": ev.start, "endDate": ev.end, "sport": "Figure skating",
          "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled",
          "location": place, "url": ev.url || ev.sourceUrl,
          "organizer": /isu-skating|isu\.org/.test(ev.sourceUrl) ? { "@type": "Organization", "name": "International Skating Union", "url": "https://isu-skating.com/" } :
            { "@type": "Organization", "name": "U.S. Figure Skating", "url": "https://usfigureskating.org/" },
          "description": ev.name + (ev.discipline ? " (" + ev.discipline + ")" : "") + ". Dates from the official source; listed by Krigor Studio."
        };
        graph.push(o);
      });
    });
    if (!graph.length) return;
    var s = document.createElement("script");
    s.type = "application/ld+json";
    s.id = "ks-cal-jsonld";
    s.textContent = JSON.stringify({ "@context": "https://schema.org", "@graph": graph });
    var old = document.getElementById("ks-cal-jsonld");
    if (old) old.remove();
    document.head.appendChild(s);
  }

  function render(data) {
    var today = todayISO();
    var groups = [];
    (data.seasons || []).forEach(function (s) { (s.groups || []).forEach(function (g) { groups.push(g); }); });
    root.innerHTML = "";
    var card = el("div", "ks-cal-card");
    var head = el("div", "ks-cal-head");
    head.appendChild(el("h2", null, "2026–27 Competition Calendar"));
    head.appendChild(el("p", null, "U.S. Figure Skating qualifying series, U.S. Championships, ISU Grand Prix and championships — dates from the official sources, checked daily."));
    var btns = el("div", "ks-cal-btns");
    if (ICS) {
      var g = el("a", "ks-cal-btn is-primary", "Subscribe in Google Calendar");
      g.href = "https://calendar.google.com/calendar/r?cid=" + encodeURIComponent(ICS.replace(/^https:/, "webcal:"));
      g.target = "_blank"; g.rel = "noopener";
      var ap = el("a", "ks-cal-btn", "Apple / Outlook (webcal)");
      ap.href = ICS.replace(/^https:/, "webcal:");
      var dl = el("a", "ks-cal-btn", "Download .ics");
      dl.href = ICS; dl.target = "_blank"; dl.rel = "noopener";
      btns.appendChild(g); btns.appendChild(ap); btns.appendChild(dl);
    }
    head.appendChild(btns);
    head.appendChild(el("p", "ks-cal-upd", "Updated " + ((data.meta || {}).updatedAt || "—") + (data.__fallback ? " · showing a saved copy" : "")));
    card.appendChild(head);

    var bar = el("div", "ks-cal-bar");
    bar.setAttribute("role", "group");
    bar.setAttribute("aria-label", "Show events");
    var body = el("div", "ks-cal-body");
    var pills = [{ id: "upcoming", label: "Coming up" }].concat(groups.map(function (g) { return { id: g.id, label: g.pill || g.title }; }));
    pills.forEach(function (pl, i) {
      var b = el("button", "ks-cal-pill", pl.label);
      b.type = "button";
      b.setAttribute("aria-pressed", i === 0 ? "true" : "false");
      b.addEventListener("click", function () {
        [].forEach.call(bar.children, function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        show(pl.id);
      });
      bar.appendChild(b);
    });
    card.appendChild(bar);
    card.appendChild(body);

    function show(id) {
      body.innerHTML = "";
      if (id === "upcoming") {
        var all = [];
        groups.forEach(function (g) { g.events.forEach(function (ev) { if (ev.end >= today) all.push(ev); }); });
        all.sort(function (a, b) { return a.start < b.start ? -1 : a.start > b.start ? 1 : a.name < b.name ? -1 : 1; });
        body.appendChild(el("h3", "ks-cal-h3", "Coming up"));
        if (!all.length) body.appendChild(el("p", "ks-cal-empty", "No upcoming events in this season's data yet."));
        all.slice(0, 15).forEach(function (ev) { body.appendChild(row(ev, today)); });
        if (all.length > 15) body.appendChild(el("p", "ks-cal-empty", "+ " + (all.length - 15) + " more — choose a category above."));
        return;
      }
      groups.forEach(function (g) {
        if (g.id !== id) return;
        body.appendChild(el("h3", "ks-cal-h3", g.title));
        if (g.status === "pending") { body.appendChild(el("p", "ks-cal-empty", g.pendingNote || "Not announced yet.")); return; }
        var up = g.events.filter(function (e) { return e.end >= today; });
        var past = g.events.filter(function (e) { return e.end < today; });
        if (!up.length) body.appendChild(el("p", "ks-cal-empty", "All events of this group are over for the season."));
        up.forEach(function (ev) { body.appendChild(row(ev, today)); });
        if (past.length) {
          var d = el("details");
          var sm = el("summary");
          sm.appendChild(document.createTextNode("Earlier this season "));
          sm.appendChild(el("span", "ks-cal-count", "(" + past.length + ")"));
          d.appendChild(sm);
          past.forEach(function (ev) { d.appendChild(row(ev, today)); });
          body.appendChild(d);
        }
      });
    }
    show("upcoming");

    var foot = el("div", "ks-cal-foot");
    foot.appendChild(document.createTextNode("Sources: "));
    ((data.meta || {}).sources || []).forEach(function (s, i) {
      if (i) foot.appendChild(document.createTextNode(" · "));
      var a = el("a", null, s.name);
      a.href = s.url; a.target = "_blank"; a.rel = "noopener";
      foot.appendChild(a);
    });
    foot.appendChild(document.createTextNode(". Checked automatically every day. Always confirm dates, locations and entry deadlines with the host club, U.S. Figure Skating or the ISU before booking travel. Krigor Studio is not affiliated with either organization."));
    card.appendChild(foot);
    root.appendChild(card);
    jsonld(groups, today);
  }

  function load(i) {
    if (i >= SRC.length) {
      root.innerHTML = "";
      var msg = el("p", "ks-cal-empty", "The calendar could not be loaded right now. See the official ");
      var a = el("a", null, "U.S. Figure Skating events calendar");
      a.href = "https://usfigureskating.org/calendar";
      msg.appendChild(a);
      msg.appendChild(document.createTextNode("."));
      root.appendChild(msg);
      return;
    }
    fetch(SRC[i], { cache: "no-cache" }).then(function (r) {
      if (!r.ok) throw new Error("HTTP " + r.status);
      return r.json();
    }).then(function (d) {
      if (!d || !Array.isArray(d.seasons)) throw new Error("bad data");
      if (i > 0) d.__fallback = true;
      render(d);
    }).catch(function () { load(i + 1); });
  }
  var st = document.createElement("style");
  st.textContent = CSS;
  document.head.appendChild(st);
  root.textContent = "Loading the competition calendar…";
  load(0);
})();
