"""Helpers for building translated table-cell HTML that mirrors the source markup."""
U = lambda t: '<span class="ks-rules-u">%s</span>' % t
P = lambda *ps: "".join('<div class="ks-rules-p"><p>%s</p></div>' % x for x in ps)

def OL(*items):
    """lettered list: OL(("a)", "text"), ...)"""
    return '<ul class="ks-rules-list">' + "".join(
        '<li class="ks-rules-li" data-level="0"><span aria-hidden="false" class="ks-rules-label">%s</span><div class="ks-rules-body">%s</div></li>' % (l, t) for l, t in items) + '</ul>'

def UL(*items):
    return '<ul class="ks-rules-list">' + "".join(
        '<li class="ks-rules-li ks-rules-bullet" data-level="0"><span aria-hidden="true" class="ks-rules-label">•</span><div class="ks-rules-body">%s</div></li>' % t for t in items) + '</ul>'

LEVELS = [P("<strong>Basic Level</strong>")] + [P("<strong>Level %d</strong>" % i) for i in range(1, 5)]
