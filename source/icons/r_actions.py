"""Status, notification, search, and saved-item actions."""

from kit import P, T, arc, circ, dot, line, pl, reg, rpoly
from icons._marks import mark
from icons._shared import CI, HEART, SQ, bell, magnifier, star

C = "Interface"


def muted(name, parts, tags):
    reg(name + "-off", C, parts + [line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O], tags + " disabled hide")


def actions(base, parts, symbols, x, y, tags, scale=1):
    for symbol in symbols.split():
        reg(base + "-" + symbol, C, parts + mark(symbol, x, y, scale, cut=True), tags)


house = rpoly([(3, 9.5), (12, 2.25), (21, 9.5), (21, 20.5), (3, 20.5)], [2.5, 2.25, 2.5, 3, 3]).f
reg("house", C, [house], "home start property building")
actions("home", [house], "plus heart", 12, 13.25, "house property workspace")
reg(
    "home-user",
    C,
    [house, circ(12, 10, 2).oo, circ(12, 10, 2.25).h.fo, P("M8 17Q12 13 16 17").k],
    "house personal account profile",
)

bookmark = rpoly([(5, 3), (19, 3), (19, 21.75), (12, 17.5), (5, 21.75)], [3, 3, 1.25, 1.25, 1.25]).f
actions("bookmark", [bookmark], "plus minus x heart", 12, 10.25, "favorite save reading list", 0.95)
muted("bookmark", [bookmark], "unsave remove reading list")
reg(
    "bookmarks",
    C,
    [
        P("M5 17V6A3 3 0 0 1 8 3H15"),
        rpoly([(9, 7), (20, 7), (20, 22), (14.5, 18.5), (9, 22)], [2.5, 2.5, 1, 1, 1]).f,
    ],
    "saved favorites collection",
)

actions("bell", bell(), "plus check x", 12, 10.5, "notification reminder alarm")
reg(
    "bell-snooze",
    C,
    bell() + [pl(9.5, 8, 14.5, 8, 9.5, 13, 14.5, 13).k.R],
    "notification sleep snooze silence",
)
reg(
    "bell-dot",
    C,
    [
        P(
            "M12.5 3.019A6.5 6.5 0 0 0 5.5 9.5C5.5 12 5 13.25 4.25 14.75"
            "C3.5 16.25 4 17.5 6 17.5H18C20 17.5 20.5 16.25 19.75 14.75"
            "Q19 13.25 18.75 12"
        ).oo,
        bell()[0].f.fo,
        bell()[1],
        circ(18.75, 5.5, 3).F,
    ],
    "unread notification new alert",
)

actions("search", magnifier(), "check x text", 10.5, 10.5, "find magnify results")
reg(
    "search-filter",
    C,
    [
        line(3, 5, 21, 5),
        line(3, 11, 8, 11),
        line(3, 17, 7, 17),
        circ(15.5, 14.5, 4.5).f,
        line(18.682, 17.682, 22, 21),
    ],
    "find refine results filter",
)
reg(
    "search-history", C, magnifier() + [pl(10.5, 6.25, 10.5, 10.5, 13.5, 12.5).k], "inspect recent find clock"
)

actions("heart", [P(HEART).f], "plus minus", 12, 12.5, "love favorite like wishlist")
reg(
    "heart-crack",
    C,
    [
        P(HEART).f,
        pl(12, 6.5, 9.5, 10, 13.5, 12, 11.5, 15.5).oo,
        pl(13.25, 4.75, 9.5, 10, 13.5, 12, 11.5, 15.5).k.R.fo,
    ],
    "broken love breakup dislike",
)
muted("heart", [P(HEART).f], "unlike unfavorite remove")
muted("star", [star().f], "unfavorite rating remove")

reg(
    "eye-closed",
    C,
    [
        arc(12, 3, 11, 30, 150),
        line(12, 14, 12, 18),
        line(6.5, 12.526, 4.5, 15.99),
        line(17.5, 12.526, 19.5, 15.99),
    ],
    "hidden eyelashes privacy view",
)

for name, base in (("square", SQ()), ("circle", CI())):
    actions(name, [base.f], "more", 12, 12, "button options favorite", 1.25)
reg("square-info", C, [SQ().f, dot(12, 7.5).k, line(12, 11.25, 12, 16.5).k], "details information about")
reg("square-alert", C, [SQ().f, dot(12, 16.5).k, line(12, 7.5, 12, 12.75).k], "warning error notification")
reg(
    "square-help",
    C,
    [SQ().f, P("M9.25 9a2.75 2.75 0 1 1 4 2.45Q12 12.088 12 13.75").k, dot(12, 17.5).k],
    "support question unknown",
)
reg("circle-dotted", C, [T(dot(12, 2.5), rot=i * 24) for i in range(15)], "pending progress status wait")
