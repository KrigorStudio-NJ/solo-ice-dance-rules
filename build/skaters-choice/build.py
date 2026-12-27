"""Skater's Choice Pattern Dance Timing Chart 2026-27 -> dist/body.html (one Code Block for /timing-chart-for-skaters-choice).

Data: data/skaters-choice/2026-27.json (USFS PDF v2.0, Final, October 30, 2026), checked cell by cell by verify.py.
Design: one HTML table — a table on wide screens, cards on phones (CSS only), so no value exists twice.
Search, type chips, sequence filter, sort, tabs, CSV and the EN/RU switch are progressive enhancement (sc.js);
without JavaScript every value and every section is still on the page (SEO, AI crawlers, print).
CSS (sc.css) and JS (sc.js) are inlined and scoped to .ks-sc. The chart is one USFS document for Ice Dance and
Solo Dance, so there is no discipline bridge; each row links to the dance's own pages, each link labelled with its
discipline (Ice Dance test page; Solo Dance 2027 where the Solo Handbook has the dance) — links only, no data from
those pages here (build/pdlinks.py).
Usage: python3 build/skaters-choice/build.py
"""
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = json.load(open(os.path.join(ROOT, "data", "skaters-choice", "2026-27.json"), encoding="utf-8"))
sys.path.insert(0, os.path.join(ROOT, "build"))
import pdlinks  # noqa: E402
LINKS = pdlinks.chart_links([x["dance"] for x in DATA["dances"]])
SRC = DATA["source"]
URL = "https://krigorstudio.com/timing-chart-for-skaters-choice"
OUT = os.path.join(HERE, "dist")
# commit that holds dist/skaters-choice-timing-chart-2026-27.xlsx (build xlsx.py, commit, then build this page)
XLSX_COMMIT = os.environ.get("XLSX_COMMIT", "cc428918a9ee1025719afd2e8f1abd2e45e98735")
# jsDelivr refuses .xlsx (403), so the file is served from GitHub raw at the pinned commit (application/octet-stream -> download)
XLSX = ("https://raw.githubusercontent.com/KrigorStudio-NJ/solo-ice-dance-rules/%s/build/skaters-choice/dist/skaters-choice-timing-chart-2026-27.xlsx" % XLSX_COMMIT)
e = html.escape

NAME = {"CHA CHA": "Cha Cha", "CHA CHA CONGELADO": "Cha Cha Congelado", "TEA-TIME FOXTROT": "Tea-Time Foxtrot",
        "WILLOW WALTZ (U.S.)": "Willow Waltz (U.S.)"}
# Russian names people may type into the search (dance names stay English on the page)
RU_ALIAS = {
    "AMERICAN WALTZ": "американский вальс", "ARGENTINE TANGO": "аргентинское танго", "AUSTRIAN WALTZ": "австрийский вальс",
    "BLUES": "блюз", "CHA CHA": "ча ча", "CHA CHA CONGELADO": "ча ча конгеладо", "DUTCH WALTZ": "голландский вальс",
    "EUROPEAN WALTZ": "европейский вальс", "FINNSTEP": "финнстеп финстеп", "FOURTEENSTEP": "фортинстеп", "FOXTROT": "фокстрот",
    "GOLDEN WALTZ": "золотой вальс", "HICKORY HOEDOWN": "хикори хоудаун", "KILIAN": "килиан", "MIDNIGHT BLUES": "миднайт блюз",
    "PASO DOBLE": "пасодобль пасо добле", "QUICKSTEP": "квикстеп", "RAVENSBURGER WALTZ": "равенсбургер вальс", "RHUMBA": "румба",
    "RHYTHM BLUES": "ритм блюз", "ROCKER FOXTROT": "рокер фокстрот", "SILVER SAMBA": "серебряная самба", "STARLIGHT WALTZ": "старлайт вальс",
    "SWING DANCE": "свинг", "TANGO": "танго", "TANGO CANASTA": "танго канаста", "TANGO FIESTA": "танго фиеста",
    "TANGO ROMANTICA": "танго романтика", "TEA-TIME FOXTROT": "ти тайм фокстрот", "TEN FOX": "тен фокс", "VIENNESE WALTZ": "венский вальс",
    "WESTMINSTER WALTZ": "вестминстерский вальс", "WILLOW WALTZ (U.S.)": "уиллоу вальс", "YANKEE POLKA": "янки полька"}
# Previous table on this page (data/skaters-choice/previous-page-2026-12-12.txt): rows whose values changed
CHANGED = [  # dance, what (en, ru), previous, now
    ("AUSTRIAN WALTZ", ("Maximum overall time", "Макс. общее время"), "2:05", "2:20"),
    ("CHA CHA", ("Maximum overall time, 3 sequences", "Макс. общее время, 3 посл."), "1:40", "1:30"),
    ("EUROPEAN WALTZ", ("Sequence time", "Время последовательности"), "0:23.6 – 0:24.4", "0:23.4 – 0:24.6"),
    ("HICKORY HOEDOWN", ("Maximum overall time, 3 sequences", "Макс. общее время, 3 посл."), "1:50", "1:40"),
    ("KILIAN", ("Sequences · maximum overall time", "Последовательности · макс. общее время"), "6 · 1:30", "4 · 1:25"),
    ("MIDNIGHT BLUES", ("Maximum overall time, 2 sequences", "Макс. общее время, 2 посл."), "2:05", "2:15"),
    ("QUICKSTEP", ("Sequences · maximum overall time", "Последовательности · макс. общее время"), "4 · 1:35", "3 · 1:20"),
    ("ROCKER FOXTROT", ("Maximum overall time, 4 sequences", "Макс. общее время, 4 посл."), "1:45", "1:35"),
    ("TEA-TIME FOXTROT", ("Sequences · maximum overall time", "Последовательности · макс. общее время"), "1 · 1:30", "2 · 2:30"),
    ("WESTMINSTER WALTZ", ("Maximum sequence time · overall time", "Макс. время последовательности · общее время"), "0:29.5 · 1:35", "0:29.4 · 1:45"),
    ("WILLOW WALTZ (U.S.)", ("Maximum overall time, 3 sequences", "Макс. общее время, 3 посл."), "1:50", "1:45"),
    ("YANKEE POLKA", ("Maximum overall time", "Макс. общее время"), "1:40", "1:30"),
]
NEW = {"GOLDEN WALTZ"}
FLAG = {"AUSTRIAN WALTZ": (
    "Check: the chart gives 147 beats per sequence, but 24 measures of 6 beats make 144. The window 0:48.2 – 0:49.8 fits 147 beats at 180 BPM (0:49.0). Shown as printed.",
    "Проверьте: в таблице 147 долей в последовательности, но 24 такта по 6 долей — это 144. Окно 0:48.2 – 0:49.8 соответствует 147 долям при 180 BPM (0:49.0). Значения — как напечатано.")}


def T(tag, en, ru, attrs=""):
    """Element whose content switches EN/RU (EN is the indexed HTML, RU sits in data-ru)."""
    return '<%s%s data-ru="%s">%s</%s>' % (tag, attrs, e(ru, quote=True), en, tag)


def L(en, ru):
    return 'data-label="%s" data-label-ru="%s"' % (e(en), e(ru))


def name(d):
    return NAME.get(d, d.title())


def slug(d):
    return "sc-" + re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", d.lower())).strip("-")


def kind(d):
    """Filter group taken from the dance name only (no other classification)."""
    for k in ("WALTZ", "TANGO", "FOXTROT", "BLUES"):
        if k in d:
            return k.lower()
    return "other"


def t0(s):
    return "0" + s if s.startswith(":") else s


def chart_rows(changed):
    out = []
    for r in DATA["dances"]:
        d, ov = r["dance"], r["overall"]
        seqs = [o["sequences"] for o in ov]
        mn, mx = t0(r["min_seq"]), t0(r["max_seq"])
        marks = ""
        if d in NEW:
            marks += T("span", "New", "Новое", ' class="sc-new"')
        if d in changed:
            marks += '<span class="sc-dot" role="img" aria-label="Changed in 2026–27" title="Changed in 2026–27"></span>'
        if d in FLAG:
            marks += T("span", "Check", "Проверьте", ' class="sc-warn"')
        flag = T("p", e(FLAG[d][0]), FLAG[d][1], ' class="sc-flag"') if d in FLAG else ""
        lk = LINKS[d]
        flag += ('<span class="sc-links">%s%s</span>' % (
            '<a href="%s" aria-label="%s — USFS Ice Dance test page: diagram and description">%s</a>' % (lk["test"], e(lk["name"]), T("span", "Ice Dance test page", "Страница теста Ice Dance")),
            ('<a href="%s" aria-label="%s — USFS Solo Dance Series 2027">%s</a>' % (lk["solo"], e(name(d)), T("span", "Solo Dance 2027", "Solo Dance 2027"))) if lk["solo"] else ""))
        if len(ov) == 1:
            over = '<dl class="sc-ov"><dd class="sc-num">%s</dd></dl>' % e(ov[0]["max_overall"])
        else:
            over = '<dl class="sc-ov">%s</dl>' % "".join(
                '%s<dd class="sc-num">%s</dd>' % (T("dt", "%d seq." % o["sequences"], "%d посл." % o["sequences"]), e(o["max_overall"])) for o in ov)
        seq_txt = seq_ru = " / ".join(map(str, seqs))
        meas_en = "%d of %d beats" % (r["measures"], r["beats_per_measure"])
        meas_ru = "%d по %d доли" % (r["measures"], r["beats_per_measure"])
        sub_en = "%s beats · %s · sequences: %s" % (r["beats_per_seq"], meas_en, seq_txt)
        sub_ru = "%s долей · %s · последовательностей: %s" % (r["beats_per_seq"], meas_ru, seq_ru)
        out.append(
            '<tr id="%s" data-name="%s" data-type="%s" data-seq="%s" data-bpm="%d" data-beats="%d" data-measures="%s" data-min="%s" '
            'data-max-seq="%s" data-max="%s" data-search="%s">'
            '<th scope="row"><span class="sc-name">%s%s</span>%s</th>'
            '<td class="sc-c-seq sc-num" %s>%s</td>'
            '<td class="sc-c-beats sc-num" %s>%d</td>'
            '<td class="sc-c-tempo" %s><span class="sc-tempo sc-num">%d</span></td>'
            '<td class="sc-c-meas" %s>%s</td>'
            '<td class="sc-c-time sc-num" %s>%s – %s</td>'
            '<td class="sc-c-max" %s>%s</td>'
            '%s</tr>' % (
                slug(d), e(name(d)), kind(d), " ".join(map(str, seqs)), r["bpm"], r["beats_per_seq"], e(meas_en), mn, mx,
                e(ov[0]["max_overall"]), e(RU_ALIAS.get(d, "") + " " + kind(d)),
                e(name(d)), marks, flag,
                L("Sequences", "Последовательности"), T("span", seq_txt, seq_ru),
                L("Beats per sequence", "Долей в последовательности"), r["beats_per_seq"],
                L("BPM", "BPM"), r["bpm"],
                L("Measures per sequence", "Тактов в последовательности"), T("span", meas_en, meas_ru),
                L("Sequence time", "Время последовательности"), mn, mx,
                L("Max. overall", "Макс. общее"), over,
                T("td", sub_en, sub_ru, ' class="sc-sub"')))
    return "".join(out)


def build():
    n = len(DATA["dances"])
    changed = {c[0] for c in CHANGED}
    pdf = e(SRC["pdf"])
    kinds = {}
    for r in DATA["dances"]:
        kinds[kind(r["dance"])] = kinds.get(kind(r["dance"]), 0) + 1

    def chip(k, en, ru, cnt):
        return ('<button type="button" class="sc-chip" data-type="%s" aria-pressed="%s">%s <span class="sc-count">%d</span></button>'
                % (k, "true" if k == "all" else "false", T("span", en, ru), cnt))

    head = (
        '<nav class="sc-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/resources">Resources</a></li>'
        '<li aria-current="page">Skater’s Choice Timing Chart</li></ol></nav>'
        '<header class="sc-head"><span class="sc-badge">U.S. Figure Skating · Ice Dance &amp; Solo Dance · 2026–27</span>'
        '<h1>Skater’s Choice Pattern Dance Timing Chart 2026–27</h1>'
        + T("p", "Tempo, sequence time and maximum overall time for all %d pattern dances — find your dance and check your music in seconds. "
            "One U.S. Figure Skating chart for both Ice Dance and Solo Dance." % n,
            "Темп, время последовательности и максимальное общее время для всех %d Pattern Dances — найдите свой танец и проверьте музыку за секунды. "
            "Одна таблица U.S. Figure Skating для Ice Dance и Solo Dance." % n, ' class="sc-lead"') +
        '<div class="sc-meta"><span class="sc-ver">USFS chart %s · Oct 30, 2026</span>' % e(SRC["version"]) +
        T("span", "Checked against the PDF on Dec 12, 2026", "Сверено с PDF 12 дек 2026") +
        '<a href="%s" target="_blank" rel="noopener">%s</a>' % (pdf, T("span", "Official PDF ↗︎", "Официальный PDF ↗︎")) +
        '<span class="sc-lang" role="group" aria-label="Language"><button type="button" data-lang="en" aria-pressed="true">EN</button>'
        '<button type="button" data-lang="ru" aria-pressed="false" lang="ru">RU</button></span></div></header>'
        '<p class="sc-callout"><span class="sc-i" aria-hidden="true">i</span>'
        + T("span", "<b>USFS note:</b> for Juvenile – Novice qualifying partnered dance specifications, “please refer to the referee timing marks on the domestic key point diagrams”.",
            "<b>Примечание USFS:</b> для квалификационных парных танцев Juvenile – Novice смотрите отметки рефери для тайминга на домашних (USFS) Key Point diagrams.") + "</p>")

    tabs = ('<div class="sc-tabs" role="tablist" aria-label="Sections" hidden>'
            '<button type="button" class="sc-tab" role="tab" id="sc-t-chart" aria-controls="sc-p-chart" aria-selected="true">%s <span class="sc-count">%d</span></button>'
            '<button type="button" class="sc-tab" role="tab" id="sc-t-changes" aria-controls="sc-p-changes" aria-selected="false" tabindex="-1">%s <span class="sc-count">%d</span></button>'
            '<button type="button" class="sc-tab" role="tab" id="sc-t-howto" aria-controls="sc-p-howto" aria-selected="false" tabindex="-1">%s</button></div>'
            % (T("span", "Timing chart", "Таблица"), n, T("span", "What changed", "Что изменилось"), len(CHANGED) + 1,
               T("span", "How it’s timed", "Как считают")))

    seq_opts = "".join(T("option", "%d sequence%s" % (k, "" if k == 1 else "s"), "%d посл." % k, ' value="%d"' % k) for k in (1, 2, 3, 4))
    tools = (
        '<div class="sc-tools">'
        '<div class="sc-row"><label class="sc-search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg>'
        '<span style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Search dances</span>'
        '<input id="sc-q" type="search" autocomplete="off" spellcheck="false" placeholder="Dance name or tempo, e.g. waltz or 138" '
        'data-ph-ru="Название или темп, например вальс или 138"><button type="button" class="sc-clear" aria-label="Clear search" hidden>×</button></label>'
        '<select id="sc-seq" aria-label="Number of sequences">%s%s</select>'
        '<select id="sc-sort" aria-label="Sort">%s%s%s%s%s</select></div>'
        '<div class="sc-chips" role="group" aria-label="Dance type">%s</div>'
        '<div class="sc-status"><span id="sc-shown" role="status" aria-live="polite">Showing <b>%d</b> of <b>%d</b> dances</span>'
        '<span class="sc-legend"><span><span class="sc-dot" aria-hidden="true"></span>%s</span><span><span class="sc-new">New</span>%s</span></span></div>'
        '</div>') % (
        T("option", "All sequences", "Все посл.", ' value="all"'), seq_opts,
        T("option", "A–Z", "A–Z", ' value="name"'), T("option", "Tempo: slow → fast", "Темп: медленнее → быстрее", ' value="bpm-asc"'),
        T("option", "Tempo: fast → slow", "Темп: быстрее → медленнее", ' value="bpm-desc"'),
        T("option", "Sequence time: short → long", "Время посл.: короче → длиннее", ' value="time"'),
        T("option", "Overall time: short → long", "Общее время: короче → длиннее", ' value="max"'),
        chip("all", "All", "Все", n) + "".join(chip(k, en, ru, kinds.get(k, 0)) for k, en, ru in
                                             (("waltz", "Waltz", "Вальсы"), ("tango", "Tango", "Танго"), ("foxtrot", "Foxtrot", "Фокстроты"),
                                              ("blues", "Blues", "Блюзы"), ("other", "Other", "Другие"))),
        n, n, T("span", "changed in 2026–27", "изменено в 2026–27"), T("span", "added in 2026–27", "добавлено в 2026–27"))

    chart = (
        '<section role="tabpanel" id="sc-p-chart" aria-labelledby="sc-t-chart" class="sc-panel">'
        + T("h2", "Timing chart", "Таблица", ' class="sc-panel-h"') + tools +
        '<table class="sc-table"><caption>%s</caption><thead><tr>'
        '<th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th>'
        '</tr></thead><tbody id="sc-rows">%s</tbody></table>'
        '<p class="sc-empty" id="sc-empty" hidden>%s <button type="button" class="sc-btn" id="sc-reset">%s</button></p>'
        '<div class="sc-foot">%s<span class="sc-row"><a class="sc-btn" id="sc-xlsx" href="%s" download>%s</a><button type="button" class="sc-btn" id="sc-csv">%s</button></span></div></section>') % (
        T("span", "All %d dances. Where the chart allows fewer sequences, each number has its own maximum overall time." % n,
          "Все %d танцев. Если таблица допускает меньше последовательностей, для каждого числа — своё макс. общее время." % n),
        T("span", "Dance", "Танец"), T("span", "Sequences", "Посл."), T("span", "Beats", "Доли"), T("span", "Tempo (BPM)", "Темп (BPM)"),
        T("span", "Measures", "Такты"), T("span", "Sequence time", "Время посл."), T("span", "Max. overall time", "Макс. общее время"),
        chart_rows(changed),
        T("span", "No dances match. Try another name or tempo.", "Ничего не найдено. Попробуйте другое название или темп."),
        T("span", "Show all", "Показать все"),
        T("span", "Times: m:ss.s (sequence) · m:ss (overall) · <a href=\"%s#page=1\" target=\"_blank\" rel=\"noopener\">PDF pp. 1–2</a>" % pdf,
          "Время: м:сс.с (последовательность) · м:сс (общее) · <a href=\"%s#page=1\" target=\"_blank\" rel=\"noopener\">PDF стр. 1–2</a>" % pdf),
        XLSX, T("span", "Excel (all dances, 1 page)", "Excel (все танцы, 1 стр.)"), T("span", "CSV (shown rows)", "CSV (показанные строки)"))

    crow = "".join(
        '<tr><th scope="row">%s</th>%s<td class="sc-c-was sc-num" %s>%s</td><td class="sc-c-now sc-num" %s>%s</td></tr>' % (
            e(name(d)), T("td", e(w[0]), w[1], ' class="sc-c-what" ' + L("Changed", "Что")), L("Previous page", "Было"), e(a),
            L("Chart v2.0", "Таблица v2.0"), e(b)) for d, w, a, b in CHANGED)
    changes = (
        '<section role="tabpanel" id="sc-p-changes" aria-labelledby="sc-t-changes" class="sc-panel">'
        + T("h2", "What changed on this page", "Что изменилось на странице", ' class="sc-panel-h"') +
        T("p", "On December 12, 2026 this page moved to the 2026–27 chart (v2.0, October 30, 2026). Compared with our previous table:",
          "12 декабря 2026 страница переведена на таблицу 2026–27 (v2.0, 30 октября 2026). По сравнению с нашей прежней таблицей:") +
        '<ul class="sc-list">' +
        T("li", "<b>Golden Waltz</b> added — 186 BPM, 2 sequences, 2:25.", "Добавлен <b>Golden Waltz</b> — 186 BPM, 2 последовательности, 2:25.") +
        T("li", "Every dance that allows fewer sequences now shows the maximum time for each number, as in the chart.",
          "Для танцев, где допускается меньше последовательностей, теперь указано время для каждого варианта, как в таблице.") +
        T("li", "Measures follow the chart’s count (e.g. 16 of 6 beats instead of 32 of 3); tempo and beats are unchanged.",
          "Такты — по счёту таблицы (например, 16 по 6 долей вместо 32 по 3); темп и число долей не изменились.") +
        T("li", "The old line “Not to be used for Senior RD. Refer to ISU Communication 2393.” is removed — it is not in the 2026–27 chart.",
          "Убрана старая строка «Not to be used for Senior RD. Refer to ISU Communication 2393.» — её нет в таблице 2026–27.") +
        '</ul><table class="sc-table sc-changes" style="margin-top:14px"><caption>%s</caption><thead><tr><th scope="col">%s</th><th scope="col">%s</th>'
        '<th scope="col">%s</th><th scope="col">%s</th></tr></thead><tbody>%s</tbody></table></section>') % (
        T("span", "Values that changed (%d dances)" % len(CHANGED), "Изменённые значения (%d танцев)" % len(CHANGED)),
        T("span", "Dance", "Танец"), T("span", "What", "Что"), T("span", "Previous page", "Было"), T("span", "Chart v2.0", "Таблица v2.0"), crow)

    steps = [
        ("Find the window", "Найдите окно",
         "Take the measures per sequence and the allowed sequence-time window from the chart or the Key Point diagram.",
         "Возьмите число тактов в последовательности и допустимое окно времени из таблицы или Key Point diagram."),
        ("Time one sequence", "Засеките одну последовательность",
         "Start on beat one of a measure, count the measures of one sequence, stop on beat one of the next measure (4 measures of 4 beats: 1-2-3-4, 2-2-3-4, 3-2-3-4, 4-2-3-4, stop on “5”).",
         "Старт на первой доле такта, отсчитайте такты одной последовательности, стоп на первой доле следующего такта (4 такта по 4 доли: 1-2-3-4, 2-2-3-4, 3-2-3-4, 4-2-3-4, стоп на «5»)."),
        ("Compare", "Сравните",
         "Compare the time with the window. Time the first sequence, so the check can be repeated if the timing seems off.",
         "Сравните время с окном. Засекайте первую последовательность — тогда проверку можно повторить, если темп вызывает сомнения."),
        ("Close call", "Если почти совпало",
         "If the timing is very close, the benefit goes to the athlete(s). The event referee may give a coach BPM feedback.",
         "Если время очень близко к границе, решение в пользу спортсмена. Рефери соревнования может сообщить тренеру о BPM."),
    ]
    howto = (
        '<section role="tabpanel" id="sc-p-howto" aria-labelledby="sc-t-howto" class="sc-panel">'
        + T("h2", "How the referee checks the tempo", "Как рефери проверяет темп", ' class="sc-panel-h"') +
        '<ol class="sc-steps">%s</ol>'
        '<p class="sc-studio"><span class="sc-tag">Krigor Studio</span>%s</p></section>') % (
        "".join("<li>%s%s</li>" % (T("b", e(a), b), T("span", e(c), d)) for a, b, c, d in steps),
        T("span", "Summary of the “BPM timing procedure” printed under the chart (<a href=\"%s#page=2\" target=\"_blank\" rel=\"noopener\">PDF p. 2</a>); the PDF prevails." % pdf,
          "Пересказ «BPM timing procedure» под таблицей (<a href=\"%s#page=2\" target=\"_blank\" rel=\"noopener\">PDF стр. 2</a>); приоритет у PDF." % pdf))

    source = (
        '<div class="sc-source"><p class="sc-stamp">%s</p><p>%s</p></div>') % (
        T("span", "Checked against the official U.S. Figure Skating PDF <b>2026–2027 Skater’s Choice Pattern Dance Timing Chart %s</b> (October 30, 2026) on December 12, 2026. "
          "Published on the <a href=\"%s\" target=\"_blank\" rel=\"noopener\">USFS Ice Dance &amp; Solo Dance rules and resources page</a>." % (e(SRC["version"]), e(SRC["page"])),
          "Сверено с официальным PDF U.S. Figure Skating <b>2026–2027 Skater’s Choice Pattern Dance Timing Chart %s</b> (30 октября 2026) 12 декабря 2026. "
          "Документ опубликован на <a href=\"%s\" target=\"_blank\" rel=\"noopener\">странице USFS Ice Dance &amp; Solo Dance</a>." % (e(SRC["version"]), e(SRC["page"]))),
        T("span", "Unofficial reference by Krigor Studio. The USFS PDF always prevails. Krigor Studio is not affiliated with or endorsed by U.S. Figure Skating.",
          "Неофициальный справочник Krigor Studio. Приоритет всегда у PDF USFS. Krigor Studio не связана с U.S. Figure Skating."))

    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "TechArticle", "headline": "Skater’s Choice Pattern Dance Timing Chart 2026–27", "url": URL, "inLanguage": "en",
         "description": "Tempo, beats, sequence time and maximum overall time for all %d dances of the USFS Skater’s Choice "
                        "Pattern Dance Timing Chart 2026–27 (v2.0, October 30, 2026)." % n,
         "dateModified": SRC["checked"], "isBasedOn": SRC["pdf"],
         "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": "https://krigorstudio.com/"},
         "about": ["Ice dance", "Solo ice dance", "Pattern dance", "Figure skating music tempo"]},
        {"@type": "Dataset", "name": "Skater’s Choice Pattern Dance Timing Chart 2026–27", "url": URL,
         "description": "Timing chart for %d USFS pattern dances: sequences, beats per sequence, tempo, measures, sequence time window and maximum overall time." % n,
         "isBasedOn": SRC["pdf"], "creator": {"@type": "Organization", "name": "U.S. Figure Skating"}, "dateModified": SRC["checked"],
         "variableMeasured": ["Tempo (BPM)", "Beats per sequence", "Measures per sequence", "Sequence time", "Maximum overall time"]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://krigorstudio.com/"},
            {"@type": "ListItem", "position": 2, "name": "Resources", "item": "https://krigorstudio.com/resources"},
            {"@type": "ListItem", "position": 3, "name": "Skater’s Choice Timing Chart", "item": URL}]}]}

    css = open(os.path.join(HERE, "sc.css"), encoding="utf-8").read()
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s*\n\s*", "", css)
    js = open(os.path.join(HERE, "sc.js"), encoding="utf-8").read()
    body = ('<style>%s</style>' % css +
            '<div class="ks-rules-hub ks-sc" data-rules-hub data-ks-sc data-ks-section="skaters-choice" data-page="skaters-choice" data-pdf="%s" lang="en">' % pdf
            + head + '<div class="sc-box">' + tabs + chart + changes + howto + "</div>" + source + "</div>\n"
            '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n"
            "<script>" + js + "</script>\n")
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "body.html"), "w", encoding="utf-8").write(body)
    seo = {"slug": "timing-chart-for-skaters-choice",
           "seo_title": "Skater’s Choice Timing Chart 2026–27 (USFS) — Tempo & Sequence Times",
           "seo_description": "USFS Skater’s Choice pattern dance timing chart 2026–27 (v2.0, Oct 30, 2026): tempo, beats, "
                              "sequence time and maximum overall time for all %d dances, checked against the official PDF." % n}
    json.dump(seo, open(os.path.join(OUT, "seo.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("body.html", len(body), "dances", n, "types", kinds)


if __name__ == "__main__":
    build()
