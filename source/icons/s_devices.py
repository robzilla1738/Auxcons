"""Screens, controls, and computer peripherals."""

from kit import P, T, circ, dot, line, pl, rect, reg, rpoly
from icons._shared import screen
from icons._marks import mark


def device(name, tags, *parts):
    reg(name, "Devices & Data", parts, tags)


def stand():
    return [line(12, 17, 12, 21), line(7.5, 21, 16.5, 21)]


def monitor(name, tags, *parts):
    device("monitor-" + name, "display desktop screen " + tags, screen().f, parts, stand())


for name, tags in [("up", "send upload"), ("play", "presentation video")]:
    monitor(name, tags, mark("chart" if name == "smart" else name, 12, 10.25, cut=True))

monitor(
    "code",
    "developer programming",
    pl(9.75, 7, 6.5, 10.25, 9.75, 13.5).k,
    pl(14.25, 7, 17.5, 10.25, 14.25, 13.5).k,
)

device(
    "monitor-off",
    "display sleep disabled disconnected",
    screen().f,
    stand(),
    line(3, 3, 21, 21).G.R.fo,
    line(3, 3, 21, 21).O,
)
device(
    "monitors",
    "dual display extend desktop",
    [[rect(x, 5, 8, 11, 2).f, line(x + 4, 16, x + 4, 19.5), line(x + 2, 19.5, x + 6, 19.5)] for x in (2, 14)],
)
device(
    "computer",
    "desktop workstation tower pc",
    rect(2, 5, 10, 11, 2.5).f,
    line(7, 16, 7, 20),
    line(3.5, 20, 10.5, 20),
    rect(15.5, 4, 6.5, 16, 2).f,
    line(18.75, 8, 18.75, 10.5).k,
)
device(
    "pc-tower",
    "desktop workstation computer case",
    rect(5, 2, 14, 20, 3).f,
    line(9, 6.5, 15, 6.5).k,
    line(9, 10, 15, 10).k,
    dot(12, 17).k,
)

display = P("M4 16V7a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3v9")
device(
    "laptop-code",
    "computer screen developer programming",
    display.oo,
    P(display.d + "Z").f.fo,
    [pl(10, 7, 7, 10, 10, 13).k, pl(14, 7, 17, 10, 14, 13).k],
    P("M2 16H22a4 4 0 0 1-4 4H6a4 4 0 0 1-4-4Z").f,
    line(6, 16, 18, 16).k.fo,
)


def mobile(*parts):
    return [rect(5, 2, 14, 20, 3.25).f, line(10.5, 18.5, 13.5, 18.5).k, *parts]


for name, tags, symbol in [
    ("charging", "battery power cable", [pl(13, 6, 9.5, 10, 14.5, 10, 11, 14).k.R]),
    ("check", "trusted verified", mark("check", 12, 10, cut=True)),
]:
    device("smartphone-" + name, "mobile phone " + tags, mobile(symbol))

device("smartphone-landscape", "mobile phone rotate horizontal", T(mobile(), rot=90))
device(
    "smartphone-off",
    "mobile phone disabled",
    rect(5.5, 2, 13, 20, 3.25).f,
    line(3, 3, 21, 21).G.R.fo,
    line(3, 3, 21, 21).O,
)
device(
    "tablet-pen",
    "drawing stylus graphics digitizer",
    rect(2, 4, 12, 16, 3).f,
    rpoly([(18, 4), (22, 4), (22, 16), (20, 21), (18, 16)], [2, 2, 1, 0.6, 1]).f,
)

device(
    "vr-headset",
    "virtual reality goggles mixed ar spatial",
    P(
        "M2 9a3 3 0 0 1 3-3h14a3 3 0 0 1 3 3v6a3 3 0 0 1-3 3h-2"
        "C14.5 18 14 14 12 14S9.5 18 7 18H5a3 3 0 0 1-3-3Z"
    ).f,
    dot(7, 11.5).k,
    dot(17, 11.5).k,
)

device(
    "touchpad",
    "trackpad laptop click",
    rect(2, 4.5, 20, 15, 3).f,
    line(2, 14, 22, 14).oo,
    line(1, 14, 23, 14).k.fo,
    line(12, 14, 12, 19.5).oo,
    line(12, 14, 12, 21).k.fo,
)
device(
    "webcam",
    "meeting camera stream",
    rect(2.5, 4, 19, 12.5, 5).f,
    circ(12, 10.25, 2.75).k,
    line(7, 20, 17, 20),
)
device(
    "scanner",
    "flatbed scan document hardware",
    rect(2, 12, 20, 8, 3).f,
    dot(17.5, 16).k,
    line(6.5, 16, 10, 16).k,
    line(4, 8.5, 20, 4),
)
device(
    "usb-drive",
    "flash thumb stick portable storage",
    rect(6, 8, 12, 14, 2).f,
    pl(8, 8, 8, 2, 16, 2, 16, 8),
    line(10, 18, 14, 18).k,
)
device(
    "sim-card",
    "mobile network cellular esim",
    rpoly([(5, 2), (14, 2), (19, 7), (19, 22), (5, 22)], 2.5).f,
    rect(8.5, 11, 7, 7.5, 1.5).k,
    line(12, 11, 12, 18.5).k,
)
