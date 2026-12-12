"""Power, connectivity, and cloud services."""

from kit import T, arc, circ, dot, line, pl, rect, reg
from icons._marks import mark
from icons._shared import cloud_el


def connection(name, tags, *parts):
    reg(name, "Devices & Data", parts, tags)


def solid(shape):
    shape._svg = f'<path d="{shape.d}" fill="currentColor"/>'
    return shape.f


def battery(*parts):
    return [rect(2, 6, 17, 12, 3).f, line(22, 10, 22, 14), *parts]


connection(
    "battery-medium",
    "power remaining charge level",
    battery(rect(3.5, 7.5, 14, 9, 1.5).h.fo, solid(rect(5.75, 9.5, 5, 5, 1))),
)

connection(
    "battery-warning", "power cell empty critical", battery(line(10.5, 9, 10.5, 11.25).k, dot(10.5, 14.5).k)
)
connection(
    "battery-off", "power charge unavailable", battery(line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O)
)
connection(
    "unplug",
    "disconnected cable power",
    T(
        [rect(6, 2.75, 12, 5, 2).f, rect(6, 16, 12, 5.25, 2).f, line(9, 11, 9, 16), line(15, 11, 15, 16)],
        rot=45,
    ),
)
connection(
    "wireless-charging",
    "inductive battery power",
    pl(13.5, 4, 7.5, 12, 16.5, 12, 10.5, 20),
    arc(12, 12, 10, 145, 215),
    arc(12, 12, 10, -35, 35),
)

for level, count in (("low", 1), ("medium", 2), ("high", 3)):
    bars = [
        line(x, 19, x, 15 - 4 * i) if i < count else dot(x, 19) for i, x in enumerate((4.5, 9.5, 14.5, 19.5))
    ]
    connection("signal-" + level, "cellular bars service reception", bars)

connection(
    "signal-off",
    "cellular disconnected failed",
    line(4.5, 20, 4.5, 15),
    line(9.5, 20, 9.5, 14),
    line(14.5, 7, 14.5, 10),
    line(19.5, 4, 19.5, 15),
    line(3, 3, 21, 21),
)
connection(
    "hotspot",
    "mobile tether internet access",
    circ(12, 12, 2.5).f,
    arc(12, 12, 6, 125, 415),
    arc(12, 12, 10, 125, 415),
)
connection(
    "wifi-low",
    "network strength weak",
    arc(12, 18.5, 6, 225, 315),
    solid(circ(12, 18.5, 1)),
    [arc(12, 18.5, 13.5, start, start + 9) for start in (225, 252, 279, 306)],
)
connection(
    "wifi-high",
    "network quality strong",
    arc(12, 18.5, 13.5, 225, 315),
    arc(12, 18.5, 8, 225, 315),
    solid(circ(12, 18.5, 1.5)),
)

for label, symbol, tags in [("warning", "alert", "limited internet"), ("lock", "lock", "protected network")]:
    connection(
        "wifi-" + label,
        "wireless " + tags,
        arc(12, 18, 14, 225, 315),
        arc(12, 18, 10, 225, 315),
        mark(symbol, 12, 17),
    )

rune = pl(7, 7.5, 17, 16.5, 12, 21.5, 12, 2.5, 17, 7.5, 7, 16.5)
connection("bluetooth-connected", "paired device wireless", rune, dot(3.5, 12), dot(20.5, 12))
connection(
    "bluetooth-off",
    "wireless disabled disconnected",
    pl(12, 7.5, 12, 2.5, 17, 7.5, 15, 9.5),
    pl(7, 16.5, 9.5, 14),
    pl(12, 16.5, 12, 21.5, 14.5, 19),
    line(3, 3, 21, 21),
)

connection(
    "circuit-board",
    "pcb electronic hardware motherboard",
    rect(3, 3, 18, 18, 4).f,
    circ(9, 9, 2.25).k,
    circ(15, 15, 2.25).k,
    line(9, 11.25, 9, 17).k,
    line(15, 7, 15, 12.75).k,
)

for name, symbol, tags in [
    ("check", "check", "synced saved backup"),
    ("x", "x", "failed sync"),
    ("alert", "alert", "error storage warning"),
    ("plus", "plus", "create add storage"),
]:
    connection("cloud-" + name, "computing online " + tags, cloud_el().f, mark(symbol, 12, 12.75, cut=True))
