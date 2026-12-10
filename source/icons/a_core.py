from kit import *
import math
C = "Interface"

@icon("home", C, "house start")
def _():
    return [rpoly([(3, 9.6), (12, 2.75), (21, 9.6), (21, 21), (3, 21)], [2, 1.5, 2, 2.5, 2.5]).f,
            P("M9.5 21v-4.5a2.5 2.5 0 0 1 5 0V21").oo, P("M9.5 23.5V16.5a2.5 2.5 0 0 1 5 0V23.5Z").h.fo]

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
    return [rpoly(star_pts(12, 12.8, 11, 0.48), [1.4, 0.6] * 5).f]

@icon("bell", C, "notification alert")
def _():
    return [P("M4.5 17.5C5.9 16.3 6.5 14.6 6.5 12.5V10a5.5 5.5 0 0 1 11 0v2.5c0 2.1.6 3.8 2 5Z").f,
            P("M9.75 20.5a2.5 2.5 0 0 0 4.5 0"), line(12, 2.75, 12, 4.5)]

@icon("user", C, "person account profile")
def _():
    return [circ(12, 7.25, 4.25).f, body("M4.5 21v-.75A5.75 5.75 0 0 1 10.25 14.5h3.5A5.75 5.75 0 0 1 19.5 20.25V21")]

@icon("users", C, "people group team")
def _():
    # Head sits right at natural 3.0 neck gap above shoulders (exact G1 tangent shoulders, matching `user`!)
    return [circ(9, 8.0, 3.75).f, body("M2.75 20.5v-.75A5 5 0 0 1 7.75 14.75h2.5a5 5 0 0 1 5 5v.75"),
            P("M15.5 4.55a3.75 3.75 0 0 1 0 6.9"), P("M18.25 14.967A5 5 0 0 1 21.25 19.55V20.5")]

def gear(cx=12, cy=12, R=10, r=7.4, teeth=8, tw=11, vw=12):
    pts = []
    step = 360 / teeth
    for i in range(teeth):
        a = -90 + i * step
        for ang, rad in ((a - tw - (vw - tw), r), (a - tw + 3, R), (a + tw - 3, R), (a + tw + (vw - tw), r)):
            pts.append((cx + rad * math.cos(math.radians(ang)), cy + rad * math.sin(math.radians(ang))))
    return pts

@icon("settings", C, "gear cog preferences")
def _():
    return [rpoly(gear(), [1.2, 0.9, 0.9, 1.2] * 8).f, circ(12, 12, 3).k]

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
def _(): return [rpoly([(12, 2), (22, 20), (2, 20)], 2.2).f, line(12, 8.75, 12, 13).k, dot(12, 16.25).k]

@icon("check-circle", C, "success done")
def _(): return [circ(12, 12, 10).f, pl(8, 12.25, 10.75, 15, 16, 9.5).k]

@icon("x-circle", C, "error close")
def _(): return [circ(12, 12, 10).f, line(9, 9, 15, 15).k, line(15, 9, 9, 15).k]

@icon("arrow-right", "Arrows")
def _(): return [line(4, 12, 20, 12), pl(13.5, 5.5, 20, 12, 13.5, 18.5)]

@icon("chevron-right", "Arrows")
def _(): return [pl(9, 5.5, 15.5, 12, 9, 18.5)]

@icon("refresh-cw", C, "reload sync")
def _(): return [arc_arrow(12, 12, 8.5, 25, 330, 4.25)]

@icon("download", C)
def _(): return [P("M3.5 15v2.5A3 3 0 0 0 6.5 20.5h11a3 3 0 0 0 3-3V15"), line(12, 3.5, 12, 15), pl(7, 10, 12, 15, 17, 10)]
