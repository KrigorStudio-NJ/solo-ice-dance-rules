import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import U
H1 = "Appendix A — примеры разных и сложных позиций"
HEADINGS = {}
ITEMS = {
 "appa-p1": "<p>" + U("Примечание: позиция 135 (или Fan) теперь засчитывается как при скольжении назад, так и вперёд.") + "</p>",
 "appa-p2": "<p>135 или Fan       Charlotte</p>",
 "appa-p3": "<p>(Такая позиция верха корпуса тоже засчитывается как feature)</p>",
 "appa-p4": "<p>        Может также считаться шпагатом (split).</p>",
}
CELLS = []
PLAIN = {
 "appa-p1": "Новое: позиция «135» (Fan) засчитывается и при движении вперёд, и назад.",
}
PLAIN_SECTIONS = {}
