"""Additional people, messaging, body/hand, and face icons."""
from kit import *
from icons._shared import *
import math
import pathops as po

CI = lambda: circ(12, 12, 10)

def _f3(v): return "%g" % round(v, 3)

def _pt(cx, cy, r, a):
    return (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))

def _shape_op(a, b, op=po.PathOp.DIFFERENCE):
    r = po.op(to_path(a.d), to_path(b.d), op, fix_winding=True)
    r.convertConicsToQuads()
    return El(path_d(r, 3), closed=True)

def _gear_pts(cx, cy, R, r, teeth=6, tip=13, root=16):
    pts = []
    step = 360 / teeth
    for i in range(teeth):
        a = -90 + i * step
        for ang, rad in ((a - root, r), (a - tip, R), (a + tip, R), (a + root, r)):
            pts.append(_pt(cx, cy, rad, ang))
    return pts

def _cog_mod(cx=17.75, cy=17.75):
    c = rpoly(_gear_pts(cx, cy, 4, 2.85, 6), [0.4, 0.3, 0.3, 0.4] * 6)
    d_o = circ(cx, cy, 0.9)
    d_o._svg = '<circle cx="%g" cy="%g" r="0.95" fill="currentColor" stroke="none"/>' % (cx, cy)
    return [c.f, d_o.oo, dot(cx, cy).k.fo]

# Full-proportion person matching `user`, `users`, and d_comms `user-*` (head r=3.75 at cy=8.0, 12.5-wide shoulders
# top at y=14.75 -> exact 3.0 neck gap & natural proportions; badge sits cleanly at right with zero arm bite!)
def _user_base(cx=8.5):
    head = circ(cx, 8.0, 3.75)
    body_o = P("M%g 20.5v-.75a5 5 0 0 1 5-5h2.5a5 5 0 0 1 5 5v.75" % (cx - 6.25))
    body_f = P(body_o.d + "Z")
    return [head.f, body_o.oo, body_f.f.fo]

# ---------------------------------------------------------------- people
@icon("user-cog", "Communication", "account settings profile admin user-round-cog")
def _():
    c = rpoly(_gear_pts(18.25, 12.0, 3.5, 2.45, 6), [0.35, 0.25, 0.25, 0.35] * 6)
    d_o = circ(18.25, 12.0, 0.85)
    d_o._svg = '<circle cx="18.25" cy="12" r="0.85" fill="currentColor" stroke="none"/>'
    return _user_base(8.25) + [c.f, d_o.oo, dot(18.25, 12.0).k.fo]

@icon("user-pen", "Communication", "edit profile account user rename")
def _():
    pen = T(T(P("M0.75 12 5.75 9H20.5a3 3 0 0 1 0 6H5.75Z"), rot=-45), 5.65, -1.35, 0.42)
    return _user_base(8.25) + [pen.f]

@icon("hat-glasses", "Communication", "incognito private detective spy anonymous")
def _():
    crown = rpoly([(6.25, 10.25), (7.75, 4), (12, 5.25), (16.25, 4), (17.75, 10.25)], [0, 1.25, 1, 1.25, 0])
    # Exact lens intersections at y=16.5: 7 + sqrt(3.25^2 - 0.5^2) = 10.211
    return [crown.f, line(2.5, 10.25, 21.5, 10.25),
            circ(7, 17, 3.25).f, circ(17, 17, 3.25).f,
            P("M10.211 16.5a1.85 1.85 0 0 1 3.578 0")]

@icon("person-standing", "Communication", "human figure body standing accessibility")
def _():
    return [circ(12, 4.75, 2.25).f,
            line(5.5, 10, 18.5, 10), line(12, 10, 12, 15),
            pl(8, 21.5, 12, 15, 16, 21.5)]

# ---------------------------------------------------------------- messaging variants
BSQ = [(3, 3.5), (21, 3.5), (21, 17), (9, 17), (3, 21.5)]
BSQ_R = [2.5, 2.5, 2.5, 1, 1]
def _bsq(): return rpoly(BSQ, BSQ_R)

def _bci():
    cx, cy, r = 12.25, 11.5, 9.25
    a = _pt(cx, cy, r, 112); b = _pt(cx, cy, r, 157)
    return P("M%g %gA%g %g 0 1 0 %g %gL2.75 21.25Z" % (a[0], a[1], r, r, b[0], b[1]))

HEART = ("M16.5 3.75C19.15 3.75 21.25 5.9 21.25 8.6C21.25 14.25 13.75 19.25 12 20.25"
         "C10.25 19.25 2.75 14.25 2.75 8.6C2.75 5.9 4.85 3.75 7.5 3.75C9.5 3.75 11.15 4.9 12 6.6"
         "C12.85 4.9 14.5 3.75 16.5 3.75Z")

@icon("message-circle-heart", "Communication", "chat love feedback favorite heart bubble")
def _():
    h = T(P(HEART), 0.25, -0.35, 0.44)
    return [_bci().f, h.oo, T(h).h.fo, T(h).k.fo]

@icon("message-circle-more", "Communication", "chat typing bubble ellipsis dots round")
def _():
    return [_bci().f, dot(8.25, 11.5).k, dot(12.25, 11.5).k, dot(16.25, 11.5).k]

@icon("message-circle-warning", "Communication", "chat alert error notice bubble")
def _():
    return [_bci().f, line(12.25, 7.25, 12.25, 12).k, dot(12.25, 15.25).k]

@icon("message-circle-question", "Communication", "chat help support faq ask bubble")
def _():
    q = T(P("M9.35 9.4a2.75 2.75 0 1 1 3.8 2.55c-.7.3-1.15.95-1.15 2.05"), 0.25, -0.8, 0.85)
    return [_bci().f, q.k, dot(12.25, 16.25).k]

@icon("message-square-text", "Communication", "chat comment note lines message")
def _():
    return [_bsq().f, line(7.5, 8.25, 16.5, 8.25).k, line(7.5, 12.25, 13.5, 12.25).k]

@icon("message-square-warning", "Communication", "chat alert warning notice message")
def _():
    return [_bsq().f, line(12, 6.5, 12, 10.5).k, dot(12, 13.75).k]

# ---------------------------------------------------------------- hand & ear
# Upright open palm hand sharing the exact sleek proportions of d_comms `hand-wave`.
from icons.d_comms import _hand as _sleek_hand

@icon("hand", "Communication", "stop palm open hand hold gesture")
def _():
    return T(_sleek_hand(), 0.25, 0.0, 0.96)

@icon("ear", "Life & Objects", "hearing audio listen sound accessibility")
def _():
    # Outer ear helix curving down into soft earlobe + inner antihelix fold
    outer = P("M6.5 9.5A6.25 6.25 0 0 1 19 9.5C19 13 16.5 14.5 15.5 16.75C14.75 18.5 14 21.5 11.25 21.5"
              "A3.25 3.25 0 0 1 8 18.25")
    inner = P("M9.5 9.5A3.25 3.25 0 0 1 16 9.5C16 11.5 14 12.75 13 14.5")
    return [outer, inner]

# ---------------------------------------------------------------- faces (matching smile & frown in b_interface)
@icon("face-expressionless", "Interface", "emoji neutral blank expressionless face")
def _():
    return [CI().f, line(7.5, 9.5, 10.25, 9.5).k, line(13.75, 9.5, 16.5, 9.5).k, line(8.25, 15, 15.75, 15).k]

@icon("face-grinning", "Interface", "emoji happy laugh grin smile face")
def _():
    mouth = P("M7.5 13.5H16.5A4.5 4.5 0 0 1 7.5 13.5Z")
    return [CI().f, dot(9, 9.5).k, dot(15, 9.5).k, mouth.oo, T(mouth).h.fo, T(mouth).k.fo]

@icon("face-neutral", "Interface", "emoji meh neutral straight face")
def _():
    return [CI().f, dot(9, 9.5).k, dot(15, 9.5).k, line(8.25, 15, 15.75, 15).k]

@icon("face-slightly-frowning", "Interface", "emoji sad mild frown face")
def _():
    return [CI().f, dot(9, 9.5).k, dot(15, 9.5).k, P("M8.5 16a6.5 6.5 0 0 1 7 0").k]

@icon("face-slightly-smiling", "Interface", "emoji mild smile friendly face")
def _():
    return [CI().f, dot(9, 9.5).k, dot(15, 9.5).k, P("M8.5 14.5a6.5 6.5 0 0 0 7 0").k]

@icon("face-slightly-smiling-plus", "Interface", "emoji add reaction smile plus face")
def _():
    # Face circle trimmed at top-right for '+' reaction badge with generous clearance around right eye
    co = arc(12, 12, 10, 0, 270).oo
    cf = _shape_op(CI(), circ(18.75, 5.25, 5.15)).f.fo
    return [co, cf, dot(9, 10.25).k, dot(15, 10.25).k, P("M8.5 15a6.5 6.5 0 0 0 7 0").k,
            line(18.75, 2.75, 18.75, 7.75), line(16.25, 5.25, 21.25, 5.25)]
