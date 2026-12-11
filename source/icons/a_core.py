from kit import *
from icons._shared import wave_gear, user_torso
import math
C = "Interface"

@icon("home", C, "house start")
def _():
    return [rpoly([(3, 9.75), (12, 2.75), (21, 9.75), (21, 21), (3, 21)], [2.25, 2.25, 2.25, 3.25, 3.25]).f,
            P("M9.25 21v-4.5a2.75 2.75 0 0 1 5.5 0V21").oo,
            P("M9.25 23.5V16.5a2.75 2.75 0 0 1 5.5 0V23.5Z").h.fo]

LENS_EDGE = 10.5 + 7.5 / math.sqrt(2)   # handle starts exactly on the lens ring (45 deg point of r7.5)

@icon("search", C, "find magnifier")
def _():
    return [circ(10.5, 10.5, 7.5).f, line(LENS_EDGE, LENS_EDGE, 21, 21), arc(10.5, 10.5, 4.25, 195, 255).k]

@icon("heart", C, "like love favorite")
def _():
    return [P("M16.5 3.75C19.15 3.75 21.25 5.9 21.25 8.6C21.25 14.25 13.75 19.25 12 20.25"
              "C10.25 19.25 2.75 14.25 2.75 8.6C2.75 5.9 4.85 3.75 7.5 3.75C9.5 3.75 11.15 4.9 12 6.6"
              "C12.85 4.9 14.5 3.75 16.5 3.75Z").f]

def star_pts(cx, cy, R, ratio=0.5, n=5):
    pts = []
    for i in range(n * 2):
        a = math.radians(-90 + i * 180 / n)
        r = R if i % 2 == 0 else R * ratio
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

@icon("star", C, "favorite rating")
def _():
    return [rpoly(star_pts(12, 12.8, 11, 0.48), [1.5, 0.7] * 5).f]

@icon("bell", C, "notification alert")
def _():
    return [P("M4.5 17.5C5.9 16.3 6.5 14.6 6.5 12.5V10a5.5 5.5 0 0 1 11 0v2.5c0 2.1.6 3.8 2 5Z").f,
            P("M9.75 20.5a2.5 2.5 0 0 0 4.5 0"), line(12, 2.75, 12, 4.5)]

@icon("user", C, "person account profile")
def _():
    return [circ(12, 7.25, 4.25).f] + user_torso(4.5, 19.5, 14.5, 21.0, 5.75, 1.75)

@icon("users", C, "people group team")
def _():
    # Outline: crisp trimmed secondary arcs. Filled: solid secondary person tucked behind front person's .F halo (Sheet 2!)
    back_f = [circ(15.5, 8.25, 3.25).f.fo,
              rpoly([(12.5, 14.75), (21.25, 14.75), (21.25, 20.5), (12.5, 20.5)], [3.0, 4.25, 1.65, 1.0]).f.fo]
    front_o = [circ(9, 8.0, 3.75).oo, P("M2.75 20.5v-.75A5 5 0 0 1 7.75 14.75h2.5a5 5 0 0 1 5 5v.75").oo,
               P("M15.5 4.55a3.75 3.75 0 0 1 0 6.9").oo, P("M18.25 14.967A5 5 0 0 1 21.25 19.55V20.5").oo]
    front_f = [circ(9, 8.0, 3.75).F.R.fo,
               rpoly([(2.75, 14.75), (15.25, 14.75), (15.25, 20.5), (2.75, 20.5)], [5.0, 5.0, 1.65, 1.65]).F.R.fo]
    return front_o + back_f + front_f

@icon("settings", C, "gear cog preferences")
def _():
    return [wave_gear(12, 12, R_mid=8.85, amp=1.15, lobes=6).f, circ(12, 12, 3.1).k]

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
def _(): return [circ(12, 12, 10).f, line(12, 11, 12, 16.5).k, dot(12, 7.75).k]

@icon("help-circle", C, "question support")
def _(): return [circ(12, 12, 10).f, P("M9.35 9.4a2.75 2.75 0 1 1 3.8 2.55c-.7.3-1.15.95-1.15 1.7v.6").k, dot(12, 17.5).k]

@icon("alert-triangle", C, "warning caution")
def _(): return [rpoly([(12, 2.25), (22, 20), (2, 20)], 2.6).f, line(12, 9, 12, 13.25).k, dot(12, 16.5).k]

@icon("check-circle", C, "success done")
def _(): return [circ(12, 12, 10).f, pl(8, 12.25, 10.75, 15, 16, 9.5).k]

@icon("x-circle", C, "error close")
def _(): return [circ(12, 12, 10).f, line(9, 9, 15, 15).k, line(15, 9, 9, 15).k]

@icon("arrow-right", "Arrows")
def _(): return [line(4, 12, 20, 12), pl(13.5, 5.5, 20, 12, 13.5, 18.5)]

@icon("chevron-right", "Arrows")
def _(): return [pl(9, 5.5, 15.5, 12, 9, 18.5)]

@icon("refresh-cw", C, "reload sync")
def _(): return T(arc_arrow(12, 12, 8.0, 28, 330, 5.4), 0.45, 0.5)

@icon("download", C)
def _(): return [P("M3.25 12.75v4.25A3.5 3.5 0 0 0 6.75 20.5h10.5a3.5 3.5 0 0 0 3.5-3.5v-4.25"), line(12, 3.25, 12, 15.25), pl(6.75, 10, 12, 15.25, 17.25, 10)]
