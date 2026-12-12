"""List, filtering, selection and system controls."""

from kit import P, arc, circ, dot, line, pl, reg, rpoly
from icons._marks import mark
from icons._shared import CI, SQ

C = "Interface"


def grip_dot(x, y):
    element = circ(x, y, 1).f
    element._svg = f'<circle cx="{x}" cy="{y}" r="1" fill="currentColor"/>'
    return element


for name, rows in (("grip-horizontal", (9, 15)), ("grip", (5.5, 12, 18.5))):
    reg(name, C, [grip_dot(x, y) for y in rows for x in (5.5, 12, 18.5)], "reorder dots move drag handle")
for name, base in (("square", SQ()), ("circle", CI())):
    reg(
        name + "-more-vertical", C, [base.f, [dot(12, y).k for y in (7.5, 12, 16.5)]], "menu options ellipsis"
    )

for action, tip, edge in (("fold", 3, 6), ("unfold", 6, 3)):
    reg(
        "menu-" + action,
        C,
        [line(3, 5, 21, 5), line(10, 12, 21, 12), line(3, 19, 21, 19), pl(edge, 9, tip, 12, edge, 15)],
        "navigation sidebar drawer toggle",
    )
for symbol in ("plus", "minus", "check", "x"):
    reg(
        "list-" + symbol,
        C,
        [line(3, 5.5, 21, 5.5), line(3, 12, 11, 12), line(3, 18.5, 9, 18.5), mark(symbol, 17.5, 17, 1.15)],
        "items row task edit",
    )
reg("list-filter", C, [line(3, 6, 21, 6), line(6, 12, 18, 12), line(9, 18, 15, 18)], "sort refine narrow")

funnel = rpoly(
    [(1, 3.5), (21, 3.5), (12, 13), (12, 20.5), (8, 20.5), (8, 13)], [1.75, 1.75, 1.25, 1.25, 1.25, 1.25]
).f
reg("filter-x", C, [funnel, mark("x", 18.75, 17.5)], "funnel refine query")
reg(
    "filter-off",
    C,
    [
        rpoly(
            [(1, 4), (23, 4), (14, 13), (14, 20.5), (10, 20.5), (10, 13)],
            [1.75, 1.75, 1.25, 1.25, 1.25, 1.25],
        ).f,
        line(3, 3, 21, 21).G.R.fo,
        line(3, 3, 21, 21).O,
    ],
    "funnel clear reset",
)

bin_body = [(5, 6.5), (6.25, 21.25), (17.75, 21.25), (19, 6.5)]
trash = [
    rpoly(bin_body, 3, closed=False).oo,
    rpoly(bin_body, [0, 3, 3, 0]).f.fo,
    line(2, 6.5, 22, 6.5),
    P("M8.75 6.5V5a2 2 0 0 1 2-2h2.5a2 2 0 0 1 2 2v1.5"),
]
reg("trash-restore", C, trash + mark("up", 12, 14, cut=True), "bin delete remove recover")
reg(
    "power-off",
    C,
    [arc(12, 13, 8.5, -58, 210), line(12, 2.75, 12, 7.5), line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O],
    "shutdown disconnected disable",
)


reg(
    "flag-checkered",
    C,
    [
        line(4.5, 3.5, 4.5, 21.5),
        rpoly([(4.5, 3.5), (20, 3.5), (20, 14.5), (4.5, 14.5)], [0, 2, 2, 0]).f,
        line(12.25, 3.5, 12.25, 14.5).oo,
        line(4.5, 9, 20, 9).oo,
        P("M12.25 5.5H18V9H12.25Z").h.fo,
        P("M6.5 9H12.25V12.5H6.5Z").h.fo,
    ],
    "finish complete goal race milestone",
)
