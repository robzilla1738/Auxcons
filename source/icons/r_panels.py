"""Resizable panels, page arrangements and window chrome."""

from kit import P, T, dot, line, pl, rect, reg
from icons._shared import SQ
from icons._marks import mark

C = "Design & UI"


def divider(x1, y1, x2, y2, start=2, end=2):
    """Only inset an end that meets the outer frame."""
    dx, dy = int(x2 > x1), int(y2 > y1)
    return [
        line(x1, y1, x2, y2).oo,
        line(x1 + dx * start, y1 + dy * start, x2 - dx * end, y2 - dy * end).k.fo,
    ]


def row(y):
    return divider(3, y, 21, y)


def column(x):
    return divider(x, 3, x, 21)


def tiles(*boxes):
    return [rect(*box, 2.25).f for box in boxes]


def rotate(pattern, names, parts, tags):
    for i, side in enumerate(names):
        reg(pattern.format(side), C, T(parts, rot=90 * i), tags)


for action, x, dx in (("open", 16.5, -3), ("close", 13.5, 3)):
    rotate(
        "panel-{}-" + action,
        ("left", "top", "right", "bottom"),
        [SQ().f, column(9), pl(x + dx, 9, x, 12, x + dx, 15).k],
        "layout sidebar drawer toggle " + ("expand" if action == "open" else "collapse"),
    )


reg("rows-3", C, [SQ().f, row(9), row(15)], "table horizontal layout")
reg("grid-2x2", C, [SQ().f, row(12), column(12)], "quadrants layout table")
reg("grid-2x3", C, [SQ().f, row(9), row(15), column(12)], "table rows layout")
reg("grid-3x2", C, [SQ().f, column(9), column(15), row(12)], "table columns layout")

reg(
    "layout-masonry",
    C,
    tiles((2, 3, 4, 11), (2, 17.5, 4, 3.5), (10, 3, 4, 18), (18, 3, 4, 3.5), (18, 10, 4, 11)),
    "mosaic tiles waterfall",
)
reg(
    "layout-sidebar-menu",
    C,
    [SQ().f, column(10.5), [dot(6.75, y).k for y in (7, 12, 17)]],
    "sidebar navigation drawer",
)
reg(
    "layout-media",
    C,
    [rect(3, 3, 18, 10, 2.75).f, line(3, 17, 21, 17), line(3, 21, 14, 21)],
    "hero card content preview",
)

for name, symbol, tags in (("plus", "plus", "new tab add browser"), ("x", "x", "close dismiss quit")):
    reg(
        "window-" + name,
        C,
        [SQ().f, row(8.5), mark(symbol, 12, 14.75, 0.8 if symbol == "search" else 0.95, cut=True)],
        tags,
    )

reg(
    "window-maximize",
    C,
    [line(3, 21, 21, 21), rect(3, 3, 18, 14, 3).f, divider(3, 8, 21, 8)],
    "browser restore enlarge",
)
reg("window-minimize", C, [line(3, 21, 21, 21), rect(7, 7, 10, 10, 2.5).f], "browser dock hide")
reg(
    "window-restore",
    C,
    [
        P("M7 7V6A3 3 0 0 1 10 3H18A3 3 0 0 1 21 6V14A3 3 0 0 1 18 17H17").oo,
        rect(7, 3, 14, 14, 3).f.fo,
        rect(3, 7, 14, 14, 3).F.R,
        divider(3, 12, 17, 12),
    ],
    "browser stack switch",
)
reg(
    "picture-in-picture",
    C,
    [rect(2, 4, 20, 16, 3.25).f, rect(11, 11, 7.5, 5.5, 1.5).oo, rect(11, 11, 7.5, 5.5, 1.5).h.fo],
    "pip inset overlay floating pane",
)
