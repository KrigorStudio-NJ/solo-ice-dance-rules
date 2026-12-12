"""Excel version of the Skater's Choice chart: dist/skaters-choice-timing-chart-2026-27.xlsx

One printed page (landscape, fit to 1 x 1), frozen header, filters, Arial. Every value comes from the verified
data/skaters-choice/2026-27.json. Times are stored as text exactly as on the page (0:28.8, 1:35), so no program can
turn them into clock times. The source is a merged note under the table, so it does not widen any column.
Usage: python3 build/skaters-choice/xlsx.py
"""
import json
import os

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = json.load(open(os.path.join(ROOT, "data", "skaters-choice", "2026-27.json"), encoding="utf-8"))
SRC = DATA["source"]
OUT = os.path.join(HERE, "dist", "skaters-choice-timing-chart-2026-27.xlsx")
NAME = {"CHA CHA": "Cha Cha", "CHA CHA CONGELADO": "Cha Cha Congelado", "TEA-TIME FOXTROT": "Tea-Time Foxtrot",
        "WILLOW WALTZ (U.S.)": "Willow Waltz (U.S.)"}

HEAD = ["Dance", "Sequences", "Beats per sequence", "Tempo (BPM)", "Measures per sequence", "Min. sequence time",
        "Max. sequence time", "Max. overall 4 seq.", "Max. overall 3 seq.", "Max. overall 2 seq.", "Max. overall 1 seq."]
WIDTH = [22, 11, 11, 9, 13, 11, 11, 11, 11, 11, 11]


def t0(s):
    return "0" + s if s.startswith(":") else s


def build():
    wb = Workbook()
    ws = wb.active
    ws.title = "Skater's Choice 2026-27"
    f = lambda **k: Font(name="Arial", **k)
    thin = Side(style="thin", color="D5DCDC")
    ws["A1"] = "Skater’s Choice Pattern Dance Timing Chart 2026–27"
    ws["A1"].font = f(size=14, bold=True)
    ws["A2"] = "U.S. Figure Skating · Ice Dance & Solo Dance · chart %s (Final, October 30, 2026)" % SRC["version"]
    ws["A2"].font = f(size=10, color="4F5759")
    hr = 4
    for c, (h, w) in enumerate(zip(HEAD, WIDTH), 1):
        cell = ws.cell(row=hr, column=c, value=h)
        cell.font = f(size=10, bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="0F6E6A")
        cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if c == 1 else "center")
        ws.column_dimensions[get_column_letter(c)].width = w
    ws.row_dimensions[hr].height = 44
    for i, r in enumerate(DATA["dances"]):
        over = {o["sequences"]: o["max_overall"] for o in r["overall"]}
        vals = [NAME.get(r["dance"], r["dance"].title()), " or ".join(str(o["sequences"]) for o in r["overall"]),
                r["beats_per_seq"], r["bpm"], "%d of %d beats" % (r["measures"], r["beats_per_measure"]),
                t0(r["min_seq"]), t0(r["max_seq"])] + [over.get(n, "") for n in (4, 3, 2, 1)]
        row = hr + 1 + i
        for c, v in enumerate(vals, 1):
            cell = ws.cell(row=row, column=c, value=v)
            cell.font = f(size=10, bold=(c == 1))
            cell.alignment = Alignment(horizontal="left" if c == 1 else "center", vertical="center")
            cell.border = Border(bottom=thin)
            if isinstance(v, str):
                cell.number_format = "@"
            if i % 2:
                cell.fill = PatternFill("solid", fgColor="F4F7F7")
        if r["dance"] == "AUSTRIAN WALTZ":
            ws.cell(row=row, column=3).comment = Comment(
                "As printed in the USFS chart: 147 beats per sequence, although 24 measures of 6 beats = 144. "
                "The window 0:48.2–0:49.8 fits 147 beats at 180 BPM (0:49.0).", "Krigor Studio")
    last = hr + len(DATA["dances"])
    ws.auto_filter.ref = "A%d:K%d" % (hr, last)
    ws.freeze_panes = "B%d" % (hr + 1)
    notes = [
        "Times: m:ss.s for one sequence, m:ss for the maximum overall time. An empty overall cell means the chart has no time for that number of sequences.",
        "USFS note: for Juvenile – Novice qualifying partnered dance specifications, please refer to the referee timing marks on the domestic key point diagrams.",
        "Source: U.S. Figure Skating, 2026–2027 Skater’s Choice Pattern Dance Timing Chart %s (October 30, 2026), %s" % (SRC["version"], SRC["pdf"]),
        "Checked against the official PDF on December 12, 2026 · Krigor Studio, krigorstudio.com/timing-chart-for-skaters-choice · The USFS PDF always prevails.",
    ]
    for k, text in enumerate(notes):
        row = last + 2 + k
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=len(HEAD))
        c = ws.cell(row=row, column=1, value=text)
        c.font = f(size=8, color="4F5759")
        c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.row_dimensions[row].height = 22
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_LETTER
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_options.horizontalCentered = True
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.page_margins.top = ws.page_margins.bottom = 0.4
    ws.print_title_rows = "%d:%d" % (hr, hr)
    wb.properties.title = "Skater’s Choice Pattern Dance Timing Chart 2026–27"
    wb.properties.creator = "Krigor Studio"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    wb.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()
