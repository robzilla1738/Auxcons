"""Chart types, summary metrics, and analysis."""

from kit import P, T, circ, dot, line, rect, reg, rpoly


def chart(name, tags, *parts):
    reg(name, "Devices & Data", parts, "chart graph data " + tags)


def bars(ranges):
    return [rect(x - 2, top, 4, bottom - top, 1.5).f for x, (top, bottom) in zip((4.5, 12, 19.5), ranges)]


def axis():
    return rpoly([(3, 3), (3, 21), (21, 21)], 2.5, closed=False)


chart("chart-waterfall", "range floating bridge variance", bars([(14, 21), (7, 14), (3, 10)]))
chart(
    "chart-column-stacked",
    "segments stacked",
    bars([(10, 21), (3, 21), (6, 21)]),
    [
        [line(x - 2, y, x + 2, y).oo, line(x - 3.5, y, x + 3.5, y).k.fo]
        for x, y in ((4.5, 15), (12, 11), (19.5, 16))
    ],
)
chart(
    "chart-bar-stacked",
    "horizontal grouped categories",
    T(bars([(3, 21), (3, 21), (3, 21)]), rot=90),
    [
        [line(x, y - 2, x, y + 2).oo, line(x, y - 3.5, x, y + 3.5).k.fo]
        for x, y in ((9, 4.5), (16, 12), (12, 19.5))
    ],
)
chart(
    "chart-gantt",
    "timeline planning tasks project",
    axis(),
    line(7, 5, 14, 5),
    line(11, 11, 20, 11),
    line(7, 17, 12, 17),
)
chart("chart-spline", "curved growth trend", axis(), P("M7 16C10 16 9 9 12 9S14.5 13 17 13S18 5 21 5"))
chart(
    "chart-step",
    "stairs cumulative growth",
    axis(),
    rpoly([(7, 16.5), (11, 16.5), (11, 11), (16, 11), (16, 5.5), (21, 5.5)], 1, closed=False),
)
chart("chart-bubble", "scatter cluster proportional", circ(8, 8, 5).f, circ(18, 16, 4).f, circ(6, 19, 2.5).f)
chart(
    "chart-histogram",
    "frequency bins distribution",
    line(2, 21, 22, 21),
    [line(x, y, x, 21) for x, y in ((4, 14), (8, 8), (12, 3), (16, 10), (20, 16))],
)
chart(
    "chart-donut",
    "pie ring proportion",
    circ(12, 12, 9.5).f,
    circ(12, 12, 4.5).oo,
    circ(12, 12, 4).h.fo,
    line(12, 2.5, 12, 7.5).oo,
    line(16.5, 12, 21.5, 12).oo,
    line(12, 1, 12, 9).k.fo,
    line(15, 12, 23, 12).k.fo,
)
chart(
    "chart-heatmap",
    "cells matrix grid intensity",
    [
        rect(x - 2, y - 2, 4, 4, 1.25).f if x <= y else dot(x, y)
        for x in (4.5, 12, 19.5)
        for y in (4.5, 12, 19.5)
    ],
)
chart(
    "chart-treemap",
    "hierarchy area comparison",
    rect(2.5, 4, 8, 16, 2.25).f,
    rect(14, 4, 7.5, 7.5, 2).f,
    rect(14, 15, 7.5, 5, 1.75).f,
)
chart("chart-venn", "sets intersection overlap", circ(8.5, 12, 6.5).f, circ(15.5, 12, 6.5).F.R)
chart(
    "chart-bell-curve",
    "normal distribution probability statistics",
    line(2, 20, 22, 20),
    P("M2 16C8.5 16 7 4 12 4S15.5 16 22 16"),
)
chart(
    "chart-timeline",
    "milestones events",
    line(2, 12, 22, 12),
    line(5, 7, 5, 12),
    line(12, 12, 12, 17),
    line(19, 7, 19, 12),
    circ(5, 4.5, 2.5).f,
    circ(12, 19.5, 2.5).f,
    circ(19, 4.5, 2.5).f,
)
