from kit import *
from icons._shared import (HEART, arrow_right, bell, chevron_right, foreground_user, gear,
                           magnifier, refresh, star, transfer, triangle, user_torso)
C = "Interface"

@icon("home", C, "house start")
def _():
    house = rpoly([(3, 9.5), (12, 2.25), (21, 9.5), (21, 20.5), (3, 20.5)],
                  [2.5, 2.25, 2.5, 3, 3])
    return [house.f, P("M9 20.5V16a3 3 0 0 1 6 0v4.5").oo,
            P("M9 23V16a3 3 0 0 1 6 0v7Z").h.fo]


@icon("search", C, "find magnifier")
def _():
    return magnifier() + [arc(10.5, 10.5, 4.25, 195, 255).k.fo]

@icon("heart", C, "like love favorite")
def _():
    return [P(HEART).f]

@icon("star", C, "favorite rating")
def _(): return [star().f]

@icon("bell", C, "notification alert")
def _(): return bell()

@icon("user", C, "person account profile")
def _():
    return [circ(12, 7.25, 4.25).f] + user_torso(4.5, 19.5, 14.5, 21.0, 5.75, 1.75)

@icon("users", C, "people group team")
def _():
    back = [P("M15.5 4.55a3.75 3.75 0 0 1 0 6.9").oo,
            P("M18.25 14.967A5 5 0 0 1 21.25 19.55V20.5").oo,
            circ(15.5, 8.25, 3.25).f.fo,
            rect(12.5, 14.75, 8.75, 5.75, 2.75).f.fo]
    front = user_torso(2.75, 15.25, 14.75, 20.5, 5, 1.65)
    return back + foreground_user(circ(9, 8, 3.75), front)


@icon("settings", C, "gear cog preferences")
def _():
    return [gear().f, circ(12, 12, 3.25).oo, circ(12, 12, 3.25).h.fo]

@icon("menu", C, "hamburger nav lines")
def _(): return [line(4, 6, 20, 6), line(4, 12, 20, 12), line(4, 18, 20, 18)]

@icon("x", C, "close cancel remove")
def _(): return [line(6, 6, 18, 18), line(18, 6, 6, 18)]

@icon("check", C, "done confirm tick")
def _(): return [pl(4.5, 12.5, 9.5, 17.5, 19.5, 6.5)]

@icon("plus", C, "add new create")
def _(): return [line(12, 5, 12, 19), line(5, 12, 19, 12)]

@icon("minus", C, "remove subtract")
def _(): return [line(5, 12, 19, 12)]

@icon("info", C, "information about")
def _(): return [circ(12, 12, 10).f, line(12, 11.25, 12, 17.25).k, dot(12, 6.75).k]

@icon("help-circle", C, "question support")
def _(): return [circ(12, 12, 10).f, P("M9.35 9.4a2.75 2.75 0 1 1 3.8 2.55c-.7.3-1.15.95-1.15 1.7v.35").k, dot(12, 17.75).k]

@icon("alert-triangle", C, "warning caution")
def _(): return [triangle(), line(12, 8.5, 12, 12.75).k, dot(12, 16.25).k]

@icon("check-circle", C, "success done")
def _(): return [circ(12, 12, 10).f, pl(8, 12.25, 10.75, 15, 16, 9.5).k]

@icon("x-circle", C, "error close")
def _(): return [circ(12, 12, 10).f, line(9, 9, 15, 15).k, line(15, 9, 9, 15).k]

@icon("arrow-right", "Arrows")
def _(): return arrow_right()

@icon("chevron-right", "Arrows")
def _(): return chevron_right()

@icon("refresh-cw", C, "reload sync")
def _(): return refresh()

@icon("download", C)
def _(): return transfer(3, 15)
