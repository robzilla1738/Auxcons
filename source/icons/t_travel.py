"""Locations, destinations, transport and landmarks."""

from kit import P, T, circ, dot, line, pl, rect, reg, rpoly
from icons._shared import CI
from icons._marks import mark
from icons.i_places import PIN

C = "Weather, Places & Time"


def add(name, tags, *parts):
    reg(name, C, parts, tags)


for action, tags in {
    "minus": "remove",
    "check": "arrived selected",
    "x": "delete unavailable",
    "heart": "favorite saved",
}.items():
    add("map-pin-" + action, "location marker address " + tags, P(PIN).f, mark(action, 12, 10, 1, True))
add("map-pin-off", "location disabled hide", P(PIN).f, line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O)
add(
    "map-pin-house",
    "home residence address",
    P(PIN).f,
    rpoly([(8.5, 9), (12, 6), (15.5, 9), (15.5, 13), (8.5, 13)], 1).k,
)
add(
    "map-pinned",
    "atlas place location destination",
    T(P(PIN), 0, -3.75, 0.62).f,
    dot(12, 7).k,
    rpoly([(5, 13), (2, 21), (22, 21), (19, 13)], 1.5, closed=False),
)
add(
    "milestone",
    "road marker progress sign distance",
    rpoly([(3, 4), (16, 4), (21, 9.5), (16, 15), (3, 15)], 2).f,
    line(12, 15, 12, 22),
    line(7.5, 9.5, 13, 9.5).k,
)
add(
    "navigation-circle",
    "gps direction pointer destination",
    CI().f,
    rpoly([(12, 5), (17.25, 17), (12, 14.75), (6.75, 17)], 0.85).k.R,
)
add(
    "road",
    "highway directions street drive",
    line(7, 3, 2.5, 21),
    line(17, 3, 21.5, 21),
    line(12, 4, 12, 6),
    line(12, 10.5, 12, 13),
    line(12, 17.5, 12, 21),
)
add(
    "traffic-cone",
    "road work warning caution",
    rpoly([(4.5, 20.5), (10, 3), (14, 3), (19.5, 20.5)], [0, 1.5, 1.5, 0]).f,
    line(2, 20.5, 22, 20.5),
    line(8.114, 9, 15.886, 9).oo,
    line(6.386, 14.5, 17.614, 14.5).oo,
    line(5, 9, 19, 9).k.fo,
    line(4, 14.5, 20, 14.5).k.fo,
)
add(
    "traffic-light",
    "stop signal intersection city",
    rect(6.5, 2, 11, 20, 4).f,
    [dot(12, y).k for y in (6.5, 12, 17.5)],
    [pl(6.5, y, 3, y - 1.25) for y in (7, 12, 17)],
    [pl(17.5, y, 21, y - 1.25) for y in (7, 12, 17)],
)
add(
    "steering-wheel",
    "vehicle driver car",
    CI().f,
    circ(12, 12, 3.25).k,
    [T(line(12, 15.25, 12, 22), rot=a).oo for a in (0, 105, 255)],
    [T(line(12, 15.25, 12, 19.75), rot=a).k.fo for a in (0, 105, 255)],
)
add(
    "car-side",
    "auto vehicle drive transport",
    P("M4 16.5H2V11.5L6.5 5H14.5L18 10L21 11Q22 11.333 22 12.5V16.5H20").oo,
    P("M2 13V11.5L6.5 5H14.5L18 10L21 11Q22 11.333 22 12.5V13L18.5 16.5H5.5Z").f.fo,
    line(9, 16.5, 15, 16.5).oo,
    line(7.5, 9.5, 13.25, 9.5).oo,
    line(8, 9, 13, 9).k.fo,
    [[circ(x, 16.5, 2.5).oo, circ(x, 16.5, 4.75).h.fo, circ(x, 16.5, 2.5).f.fo] for x in (6.5, 17.5)],
)
add(
    "sailboat",
    "ship sailing yacht sea",
    rpoly([(2.5, 16.5), (21.5, 16.5), (17.5, 21), (6.5, 21)], 1.25).f,
    rpoly([(11, 2), (11, 13), (2.5, 13)], 0.75).f,
    rpoly([(15, 5), (21, 13), (15, 13)], 0.75).f,
)
add(
    "tram-front",
    "streetcar subway rail transit",
    rect(4.5, 6.5, 15, 13, 3.25).f,
    line(4.5, 12, 19.5, 12).oo,
    line(7, 12, 17, 12).k.fo,
    dot(8.5, 15.75).k,
    dot(15.5, 15.75).k,
    line(12, 2.5, 12, 6.5),
    line(8, 2.5, 16, 2.5),
    line(8, 19.5, 6.5, 22),
    line(16, 19.5, 17.5, 22),
)


def jet(angle):
    plane = rpoly(
        [(2, 9), (4, 9), (7, 12), (11, 12), (8, 5), (11, 5), (16, 12), (20, 12), (22, 14), (22, 16), (5, 16)],
        [1, 1, 1, 0.5, 1, 1, 1, 1, 1, 1, 1],
    ).f
    return [T(plane, dy=-1.5, sx=0.94, rot=angle), line(3, 21, 21, 21)]


add("plane-takeoff", "departure airport flight travel", jet(-23))
add("plane-landing", "arrival airport flight travel", jet(18))
add(
    "passport",
    "booklet international id travel",
    rect(4, 2, 16, 20, 3.25).f,
    circ(12, 9.5, 3.75).k,
    line(9, 17.5, 15, 17.5).k,
)
add(
    "backpack",
    "school bag hiking camping",
    rect(4, 5.5, 16, 16, 5).f,
    P("M9 5.5V5A3 3 0 0 1 15 5V5.5"),
    rect(7.5, 13, 9, 5, 1.5).k,
    line(10.75, 9.25, 13.25, 9.25).k,
)
add(
    "bed-double",
    "hotel room booking lodging",
    P("M4 12V6A2 2 0 0 1 6 4H18A2 2 0 0 1 20 6V12"),
    line(12, 4, 12, 12),
    rect(2, 12, 20, 6, 2.25).f,
    line(5, 18, 5, 21),
    line(19, 18, 19, 21),
)
add(
    "hotel",
    "lodging travel accommodation",
    rect(5, 2.5, 14, 19, 2.75).f,
    line(2, 21.5, 22, 21.5),
    [dot(x, y).k for x in (9.25, 14.75) for y in (7, 11.5)],
    P("M10 21.5V16H14V21.5").oo,
    rect(10, 16, 4, 8, 0.75).h.fo,
)
add(
    "castle",
    "fort tower historical landmark",
    rpoly(
        [
            (3, 3),
            (7, 3),
            (7, 7.5),
            (10, 7.5),
            (10, 3),
            (14, 3),
            (14, 7.5),
            (17, 7.5),
            (17, 3),
            (21, 3),
            (21, 12),
            (18.5, 14.5),
            (18.5, 21),
            (5.5, 21),
            (5.5, 14.5),
            (3, 12),
        ],
        0.85,
    ).f,
    P("M10 21V17a2 2 0 0 1 4 0v4").oo,
    P("M10 23V17a2 2 0 0 1 4 0v6Z").h.fo,
)
add(
    "church",
    "chapel faith worship landmark",
    line(12, 2, 12, 9),
    line(9, 4.75, 15, 4.75),
    rpoly([(4, 14), (12, 9), (20, 14), (20, 21), (4, 21)], [1.5, 0, 1.5, 1.5, 1.5]).f,
    P("M10 21V17a2 2 0 0 1 4 0v4").oo,
    P("M10 23V17a2 2 0 0 1 4 0v6Z").h.fo,
)
add(
    "bridge",
    "road river crossing city",
    line(2, 14.5, 22, 14.5),
    [line(x, 4.5, x, 20) for x in (6, 18)],
    P("M2 10Q6 10 6 4.5C6 12.5 18 12.5 18 4.5Q18 10 22 10"),
)
add(
    "tree-deciduous",
    "park broadleaf nature",
    P("M8 16a5.5 5.5 0 0 1-2.5-10.4a8 8 0 0 1 13 0A5.5 5.5 0 0 1 16 16Z").f,
    line(12, 12, 12, 21.5).oo,
    line(12, 16, 12, 21.5).fo,
)
