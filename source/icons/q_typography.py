"""Typography, composition, proofreading and editor tools."""

from kit import *
from icons._shared import *

C = "Files & Editing"

# Tabular numerals keep heading levels stable when changing a selection.
DIGITS = (
    "M15 10l2.5-2v9M15 17h5",
    "M14.5 10.5a2.75 2.75 0 0 1 5.5 0c0 1.5-1 2.75-5.5 6.5H20",
    "M14.5 8H20l-4 4h1.5a2.5 2.5 0 0 1 0 5H15",
    "M18 8l-4 6h7M19 12v5",
    "M20 8h-5v4h2.5a2.5 2.5 0 0 1 0 5H15",
    "M19 7.5Q14.5 10 14.5 14.5M20 14.5a2.75 2.75 0 1 1-5.5 0a2.75 2.75 0 1 1 5.5 0Z",
)
for i, d in enumerate(DIGITS, 1):
    reg(
        f"heading-{i}",
        C,
        [line(3, 5, 3, 19), line(10.5, 5, 10.5, 19), line(3, 12, 10.5, 12), P(d)],
        f"h{i} title level markdown",
    )


def cap(x, top=5, bottom=19, width=8):
    y = top + (bottom - top) * 0.62
    return [
        pl(x, bottom, x + width / 2, top, x + width, bottom),
        line(x + width * 0.19, y, x + width * 0.81, y),
    ]


def tee(x=12, y=5, width=12, height=14):
    return [
        pl(x - width / 2, y + 2, x - width / 2, y, x + width / 2, y, x + width / 2, y + 2),
        line(x, y, x, y + height),
    ]


reg("case-upper", C, cap(2, 6, 18) + cap(14, 6, 18), "uppercase caps text typography")
reg(
    "case-lower",
    C,
    [circ(x, 13, 4) for x in (6, 18)] + [line(x, 9, x, 17) for x in (10, 22)],
    "lowercase text typography",
)
reg("small-caps", C, cap(2, 5, 19, 9) + cap(14, 9, 19), "uppercase typography title")
reg("text-size", C, tee(8, 5, 12) + tee(18, 10, 8, 9), "font scale size")
reg("text-color", C, cap(6, 3, 16, 12) + [line(4, 20.5, 20, 20.5)], "font foreground paint")
reg(
    "text-quote",
    C,
    [line(3, 4, 3, 20), line(8, 6, 21, 6), line(8, 12, 21, 12), line(8, 18, 16, 18)],
    "blockquote markdown citation",
)
reg(
    "text-truncate",
    C,
    [line(3, 6, 21, 6), line(3, 12, 21, 12), line(3, 18, 8, 18)] + [dot(x, 18) for x in (12.5, 16.75, 21)],
    "overflow ellipsis clip",
)
reg(
    "text-columns",
    C,
    [line(x, y, x + length, y) for x in (2.5, 14.5) for y, length in ((5, 7), (10, 7), (15, 7), (20, 4))],
    "article layout newspaper",
)
for direction, rotate in (("ltr", 0), ("rtl", 180)):
    arrow = [line(3, 18, 21, 18), pl(17.5, 14.5, 21, 18, 17.5, 21.5)]
    text = [P("M12 12V3H8a3 3 0 0 0 0 6h4Z").f, pl(12, 3, 16, 3, 16, 11)]
    reg("text-direction-" + direction, C, text + T(arrow, rot=rotate, cy=18), "writing direction paragraph")
for action, mark in (("increase", b_plus(18, 11)), ("decrease", b_minus(18, 11))):
    reg("font-size-" + action, C, cap(2.5, 5, 19, 10) + mark, "text zoom size scale")

reg("spell-check", C, cap(3, 3, 15, 10) + [pl(12, 18, 15, 21, 21.5, 13)], "spelling proofread correct")
reg("remove-formatting", C, tee(10, 4, 14, 15) + b_x(18, 17.5, 3), "clear text reset style")
reg(
    "page-break",
    C,
    [P("M4 3v2a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V3"), P("M4 21v-2a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3v2")]
    + [line(x, 12, x + 3, 12) for x in (3, 10.5, 18)],
    "print separator pagination",
)
reg(
    "backspace",
    C,
    [rpoly([(2, 12), (8, 5), (22, 5), (22, 19), (8, 19)], [1.5, 2, 3, 3, 2]).f]
    + [p.k for p in b_x(14, 12, 2.75)],
    "delete key erase left",
)
reg(
    "text-search",
    C,
    [
        line(3, 5, 21, 5),
        line(3, 11, 9, 11),
        line(3, 17, 7, 17),
        circ(15.5, 14.5, 4).f,
        line(18.328, 17.328, 21.5, 20.5),
    ],
    "find document lookup",
)
