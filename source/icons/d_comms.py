from kit import *
from icons._shared import *
import math
import pathops as po
C = "Communication"

# ================================================================ helpers
def bigdot(x, y, r=1.0):
    """Solid round dot (outline draws it filled too)."""
    e = circ(x, y, r).f
    e._svg = '<circle cx="%s" cy="%s" r="%s" fill="currentColor"/>' % tuple(map(lambda v: ("%g" % v), (x, y, r)))
    return e

# arrowheads: same system as c_arrows (legs 45 deg off the shaft; small = 3.5 x 3.5, diagonal 5)
def ah(x, y, ux, uy):
    if ux and uy:
        return pl(x - ux * 5, y, x, y, x, y - uy * 5)
    o = 3.5; px, py = -uy, ux
    return pl(x - ux * o + px * o, y - uy * o + py * o, x, y, x - ux * o - px * o, y - uy * o - py * o)

def _f3(v): return "%g" % round(v, 3)

def _pt(cx, cy, r, a):
    return (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))

def _poly(el, n=64):
    """Centerline of an element flattened to a list of sub-polylines (for exact join points)."""
    out = []; cur = None
    for verb, pts in to_path(el.d):
        v = verb.name
        if v == "MOVE":
            cur = pts[0]; out.append([cur])
        elif v == "LINE":
            cur = pts[0]; out[-1].append(cur)
        elif v in ("QUAD", "CUBIC"):
            seg = [cur] + list(pts)
            for k in range(1, n + 1):
                t = k / n; u = 1 - t
                if v == "QUAD":
                    q = tuple(u*u*seg[0][i] + 2*u*t*seg[1][i] + t*t*seg[2][i] for i in (0, 1))
                else:
                    q = tuple(u**3*seg[0][i] + 3*u*u*t*seg[1][i] + 3*u*t*t*seg[2][i] + t**3*seg[3][i] for i in (0, 1))
                out[-1].append(q)
            cur = pts[-1]
        elif v == "CLOSE":
            out[-1].append(out[-1][0])
    return out

def _hit(el, p0, p1):
    """Point where the line p0->p1 (extended) crosses el's centerline, the crossing nearest p1.
    Used to land a stroke end exactly on another stroke's centerline (T / L joins)."""
    (x0, y0), (x1, y1) = p0, p1
    dx, dy = x1 - x0, y1 - y0
    best = None
    for pl_ in _poly(el):
        for (ax, ay), (bx, by) in zip(pl_, pl_[1:]):
            ex, ey = bx - ax, by - ay
            den = dx * ey - dy * ex
            if abs(den) < 1e-12: continue
            t = ((ax - x0) * ey - (ay - y0) * ex) / den
            u = ((ax - x0) * dy - (ay - y0) * dx) / den
            if -1e-9 <= u <= 1 + 1e-9:
                q = (x0 + t * dx, y0 + t * dy)
                dd = math.hypot(q[0] - x1, q[1] - y1)
                if best is None or dd < best[0]: best = (dd, q)
    return (round(best[1][0], 3), round(best[1][1], 3))

# ---------------------------------------------------------------- envelope
def _flap(x0, y0, x1, y1, inset=0):
    """Flap V. inset 0 lands its ends exactly on the side walls (straight part, 3 below the top)."""
    ys = y0 + 3; ym = y0 + 0.55 * (y1 - y0); cx = (x0 + x1) / 2
    s = (ym - ys) / (cx - x0)
    a = (x0 + inset, ys + s * inset); b = (x1 - inset, ys + s * inset)
    return rpoly([a, (cx, ym), b], 1.5, closed=False)

def env(x0=2, y0=4.5, x1=22, y1=19.5):
    """Envelope: body + flap (outline) / flap knock-out (filled)."""
    return [rect(x0, y0, x1 - x0, y1 - y0, 2.5).f, _flap(x0, y0, x1, y1).oo, _flap(x0, y0, x1, y1, 3).k.fo]

# badge room (shared by mail-* and user-*): the body stops on a circle of radius BADGE_RHO around the
# badge centre (18,18). Outline: open ends with round caps on that circle. Filled: the body is a closed
# shape whose cut edge is that circle, so the cut has round corners (stroke joins) and no slivers.
BADGE_RHO = math.sqrt(41)                       # 6.403: (22,13) and (11.775,19.5) both lie on it
_EB = 18 - math.sqrt(41 - 1.5 ** 2)             # 11.775
ENV_TRIM = ("M22 13V7a2.5 2.5 0 0 0-2.5-2.5h-15A2.5 2.5 0 0 0 2 7v10a2.5 2.5 0 0 0 2.5 2.5H%s" % _f3(_EB))
def env_badge():
    """Envelope trimmed for a bottom-right badge."""
    body_f = P(ENV_TRIM + "A%s %s 0 0 1 22 13Z" % (_f3(BADGE_RHO), _f3(BADGE_RHO)))
    return [P(ENV_TRIM).oo, body_f.f.fo, _flap(2, 4.5, 22, 19.5).oo, _flap(2, 4.5, 22, 19.5, 3).k.fo]

@icon("mail", C, "email envelope letter message")
def _(): return env()

@icon("mail-open", C, "email read envelope opened")
def _():
    b = rpoly([(2, 9.5), (12, 3), (22, 9.5), (22, 21), (2, 21)], [2, 1.5, 2, 2.5, 2.5])
    l = _hit(b, (12, 15.5), (2.3, 10.41))          # flap ends exactly on the body's rounded corners
    return [b.f, rpoly([l, (12, 15.5), (24 - l[0], l[1])], 1.5, closed=False).oo,
            rpoly([(5, 11.83), (12, 15.5), (19, 11.83)], 1.5, closed=False).k.fo]

# STACK RULE (shared by mails, images, files, folders, copy; full text above `files` in f_files.py): the back
# layer is the front's top-left corner and its two straight edges offset outward by 3 (3 centreline gap),
# corner concentric with the front's (r + 3), each arm ending exactly opposite the end of the front's straight
# edge (next corner tangent / fold / tab). A plain stroke in both styles. The pair fills the live area.
def _stack_back(x0, y0, x1, y1, r, xe=None, ye=None, d=3):
    xe = x1 - r if xe is None else xe
    ye = y1 - r if ye is None else ye
    return P("M%g %gV%gA%g %g 0 0 1 %g %gH%g" % (x0 - d, ye, y0 + r, r + d, r + d, x0 + r, y0 - d, xe))

@icon("mails", C, "emails envelopes multiple inbox")
def _():
    # Two identical 14x11.5 envelopes: back envelope wraps cleanly lower-left with curved corners at both ends
    x0, y0, x1, y1, r = 7.5, 4, 21.5, 15.5, 2.5
    front = rect(x0, y0, x1 - x0, y1 - y0, r)
    # Exact point on r=2.5 top corner circles at y=5.0: dx = sqrt(2.5^2 - 1.5^2) = 2.0 -> x = 8.0 and 21.0
    fl_o = P("M8 5L14.5 9.75L21 5")
    fl_f = P("M10.25 7.25L14.5 10.5L18.75 7.25")
    return stack_wrap_ll(x0, y0, x1, y1, r=r, dx=5.0, dy=4.5) + [front.F, fl_o.oo, fl_f.k.fo]

@icon("mail-check", C, "email sent verified envelope done")
def _(): return env_badge() + b_check()

@icon("mail-plus", C, "email new compose envelope add")
def _(): return env_badge() + b_plus()

@icon("inbox", C, "tray email received")
def _():
    b = rpoly([(5.75, 3.5), (18.25, 3.5), (21, 12.5), (21, 20.5), (3, 20.5), (3, 12.5)], [2, 2, 1.5, 2.5, 2.5, 1.5])
    # tray ends exactly on the body's r1.5 side corners (0.017 inside the bare vertices)
    l = _hit(b, (8, 12.5), (3, 12.5))
    tray = [l, (8, 12.5), (9.5, 15.5), (14.5, 15.5), (16, 12.5), (24 - l[0], 12.5)]
    fill = rpoly([(3, 12.5)] + tray[1:-1] + [(21, 12.5), (21, 20.5), (3, 20.5)], [0, 1, 1, 1, 1, 0, 2.5, 2.5])
    return [b, rpoly(tray, 1, closed=False), fill.f.fo]

@icon("send", C, "paper plane submit message")
def _():
    # round 5: paper plane drawn in its own frame (u along the 45-degree axis toward the nose, v across it),
    # symmetric about x + y = 24. Larger (ink 19.4 square, was 17.1, it read small beside mail) and the
    # crease now runs the full length: from the rounded tail notch to the rounded nose, both ends exactly on
    # the outline (it used to stop in mid-air). Nudged 0.1 down-left of bbox centre toward the nose's mass.
    def xy(u, v): return (12.1 + (u + v) / math.sqrt(2), 11.9 + (v - u) / math.sqrt(2))
    nose, tail_l, notch, tail_r = xy(13.25, 0), xy(-7, -9.5), xy(-3.25, 0), xy(-7, 9.5)
    kite = rpoly([nose, tail_r, notch, tail_l], [1, 1.5, 1, 1.5])
    s = _hit(kite, xy(0, 0), notch); e = _hit(kite, xy(0, 0), nose)
    # filled: the crease is a slit running out through the notch and stopping 7 short of the nose (solid
    # margin >= 2 either side of it there)
    k0, k1 = xy(-5.25, 0), xy(6, 0)
    return [kite.f, line(s[0], s[1], e[0], e[1]).oo, line(k0[0], k0[1], k1[0], k1[1]).k.fo]

@icon("paperclip", C, "attachment attach clip file")
def _():
    # round 5: one continuous wire, the classic gem clip, tilted 45 degrees so it runs corner to corner.
    # Upright frame: four legs 3.5 apart (x 6.75 10.25 13.75 17.25); the two bottom turns are concentric
    # (r1.75 inside r5.25, so 3.5 apart all round) and the top turn (r3.5) joins leg 3 to leg 1. Both wire
    # ends are deliberate: the inner end stops exactly on the top turn's centre (3.5 clear of it all round),
    # the outer end 3 lower. Each U is two quarter arcs, so coordinate rounding after the tilt can never
    # shave a semicircle into a kinked arc.
    yT, yB, yd = 5.25, 16.5, 8.25
    d = ("M10.25 {T}V{B}A1.75 1.75 0 0 0 12 {B1}A1.75 1.75 0 0 0 13.75 {B}V{T}A3.5 3.5 0 0 0 10.25 {T3}"
         "A3.5 3.5 0 0 0 6.75 {T}V{B}A5.25 5.25 0 0 0 12 {B5}A5.25 5.25 0 0 0 17.25 {B}V{D}").format(
        T=yT, B=yB, D=yd, B1=yB + 1.75, B5=yB + 5.25, T3=yT - 3.5)
    return [T(P(d), 0.75, 0.5, rot=45)]

# ---------------------------------------------------------------- bubbles
BSQ = [(3, 3.5), (21, 3.5), (21, 17), (9, 17), (3, 21.5)]
BSQ_R = [2.5, 2.5, 2.5, 1, 1]
def bsq(): return rpoly(BSQ, BSQ_R)

def bci():
    cx, cy, r = 12.25, 11.5, 9.25
    a = _pt(cx, cy, r, 112); b = _pt(cx, cy, r, 157)
    d = "M%g %gA%g %g 0 1 0 %g %gL2.75 21.25Z" % (a[0], a[1], r, r, b[0], b[1])
    return P(d)

@icon("message-circle", C, "chat bubble comment talk")
def _(): return [bci().f]

@icon("message-square", C, "chat bubble comment talk")
def _(): return [bsq().f]

@icon("messages", C, "chat conversation bubbles talk")
def _():
    # two equal bodies 13.5 x 9.5; front tail has the message-square slope (3 : 4)
    front = rpoly([(2, 9), (15.5, 9), (15.5, 18.5), (6, 18.5), (2, 21.5)], BSQ_R)
    back_o = "M8.5 6V5.5A2.5 2.5 0 0 1 11 3h8.5a2.5 2.5 0 0 1 2.5 2.5V10a2.5 2.5 0 0 1-2.5 2.5h-1"
    back_f = rect(8.5, 3, 13.5, 9.5, 2.5)
    return [P(back_o).oo, back_f.f.fo, front.F]

@icon("message-dots", C, "chat typing bubble comment ellipsis")
def _(): return [bsq().f, dot(7.75, 10.25).k, dot(12, 10.25).k, dot(16.25, 10.25).k]

@icon("message-plus", C, "new chat comment add bubble")
def _(): return [bsq().f, line(12, 6.75, 12, 13.75).k, line(8.5, 10.25, 15.5, 10.25).k]

# ---------------------------------------------------------------- phone handset
def _handset_shape():
    """Quarter-ring handset (corner O, radii 10.25 / 14.5) with an ear pad and a mouth pad, drawn as
    one path. The pads' outer sides run straight into the outer arc (tangent, no step); their inner
    r2 corners meet the inner arc in a clean corner. The mouth is the ear mirrored about the
    handset's diagonal axis ((x, y) -> (O + (-(y - Oy), -(x - Ox))))."""
    O = (18, 6); Ro, Ri, r = 14.5, 10.25, 2
    A = (9.75 - r, 8.75 - r)                  # ear pad (x 3.5..9.75, y 2.5..8.75): inner bottom corner centre
    dx, dy = O[0] - A[0], O[1] - A[1]; d = math.hypot(dx, dy)
    a = (r * r - Ri * Ri + d * d) / (2 * d); h = math.sqrt(r * r - a * a)
    m = (A[0] + a * dx / d, A[1] + a * dy / d)
    I1 = (m[0] - h * dy / d, m[1] + h * dx / d)   # where that corner meets the inner arc
    mir = lambda p: (O[0] - (p[1] - O[1]), O[1] - (p[0] - O[0]))
    I2 = mir(I1)
    F = lambda p: "%s %s" % (_f3(p[0]), _f3(p[1]))
    d_ = ("M3.5 6V4.5A2 2 0 0 1 5.5 2.5H7.75A2 2 0 0 1 9.75 4.5V6.75A2 2 0 0 1 " + F(I1) +
          "A10.25 10.25 0 0 0 " + F(I2) + "A2 2 0 0 1 17.25 14.25H19.5A2 2 0 0 1 21.5 16.25V18.5"
          "A2 2 0 0 1 19.5 20.5H18A14.5 14.5 0 0 1 3.5 6Z")
    return P(d_)
HANDSET = None
def handset():
    global HANDSET
    if HANDSET is None: HANDSET = _handset_shape()
    return T(HANDSET)

@icon("phone", C, "call telephone handset contact")
def _(): return [handset().f]

@icon("phone-call", C, "calling ringing telephone")
def _(): return [handset().f, arc(13, 11, 3.5, -90, 0), arc(13, 11, 7.5, -90, 0)]

@icon("phone-incoming", C, "call received telephone")
def _(): return [handset().f, line(20.5, 3.5, 14, 10), ah(14, 10, -1, 1)]

@icon("phone-outgoing", C, "call dial telephone")
def _(): return [handset().f, line(14, 10, 20.5, 3.5), ah(20.5, 3.5, 1, -1)]

@icon("phone-missed", C, "call missed declined telephone")
def _(): return [handset().f, line(14.5, 3.5, 20.5, 9.5), line(20.5, 3.5, 14.5, 9.5)]

@icon("phone-off", C, "hang up end call mute telephone")
def _(): return [handset().f, line(21, 3, 3, 21).G.R.fo, line(21, 3, 3, 21).O]

@icon("voicemail", C, "voice message tape recorder")
def _():
    return [circ(6.25, 12, 4.25).f, circ(17.75, 12, 4.25).f, line(6.25, 16.25, 17.75, 16.25)]

@icon("megaphone", C, "announce loudspeaker marketing shout")
def _():
    horn = rpoly([(3.5, 8.5), (9, 8.5), (20, 3), (20, 20), (9, 14.5), (3.5, 14.5)], [1.5, 1, 1.5, 1.5, 1, 1.5])
    h = [(5, 14.5), (6, 20), (9, 20), (9, 14.5)]
    # outline: the handle's right side runs on up as the box / cone divider, one stroke ending exactly
    # on the horn's top edge; filled: a divider slot 1 inside the edges
    top = _hit(horn, (9, 11.5), (9, 8.5))
    return [horn.f, rpoly(h[:3] + [top], [0, 1, 1, 0], closed=False).oo, rpoly(h, [0, 1, 1, 0]).f.fo,
            line(9, 9.5, 9, 13.5).k.fo]

@icon("rss", C, "feed subscribe blog news")
def _():
    return [bigdot(6, 18, 1.75), arc(6, 18, 7, -90, 0), arc(6, 18, 14, -90, 0)]

@icon("broadcast", C, "live stream signal radio cast")
def _():
    return [circ(12, 12, 2).f, arc(12, 12, 5.75, 140, 220), arc(12, 12, 9.75, 135, 225),
            arc(12, 12, 5.75, -40, 40), arc(12, 12, 9.75, -45, 45)]

REPLY = [P("M4 9H11a9 9 0 0 1 9 9v1"), ah(4, 9, -1, 0)]
@icon("reply", C, "respond answer message back")
def _(): return REPLY

@icon("reply-all", C, "respond everyone answer message")
def _():
    return [P("M8.5 9H11a9 9 0 0 1 9 9v1"), ah(8.5, 9, -1, 0), ah(3.5, 9, -1, 0)]   # same curve as reply

@icon("forward", C, "share send on message")
def _(): return flipx(REPLY)

@icon("at-sign", C, "email mention address at")
def _():
    # stem, hook and outer ring are one path (they meet end to end at (21,12))
    e = _pt(12, 12, 9, 60)
    return [circ(12, 12, 4), P("M16 8V13.5a2.5 2.5 0 0 0 5 0V12A9 9 0 1 0 %s %s" % (_f3(e[0]), _f3(e[1])))]

@icon("hash", C, "hashtag channel number pound")
def _():
    return [line(10, 3, 8, 21), line(16, 3, 14, 21), line(4, 9, 20.5, 9), line(3.5, 15, 20, 15)]

def _qmark(x):
    """One opening quotation mark as a closed shape: block at the bottom, hook rising to the top."""
    d = ("M{a} 18.5A2 2 0 0 1 {x} 16.5V9.5A4.5 4.5 0 0 1 {b} 5H{c}V8.25H{d}A1.5 1.5 0 0 0 {e} 9.75"
         "V11.5H{f}A2 2 0 0 1 {g} 13.5V16.5A2 2 0 0 1 {f} 18.5Z").format(
        x=x, a=x + 2, b=x + 4.5, c=x + 5.25, d=x + 4.75, e=x + 3.25, f=x + 5, g=x + 7)
    return [P(d).f]

@icon("quote", C, "quotation citation blockquote")
def _(): return _qmark(3.5) + _qmark(13.5)

@icon("languages", C, "translate language localization i18n")
def _():
    return [line(3, 5.5, 13, 5.5), line(8, 3, 8, 5.5), P("M11 5.5C10.3 9.5 7.5 12.3 3.5 13.75"),
            P("M5.75 8.5c1.3 2.1 3.2 3.6 5.5 4.5"),
            pl(12.5, 21, 16.75, 11, 21, 21), line(14.09375, 17.25, 19.40625, 17.25)]   # bar ends on the legs

# ---------------------------------------------------------------- people
@icon("contact-book", C, "address book contacts phonebook directory")
def _():
    return [rect(5.5, 2, 15, 20, 2.5).f, line(3, 7, 5.5, 7), line(3, 12, 5.5, 12), line(3, 17, 5.5, 17),
            circ(13, 9.75, 2.5).k, P("M9 18.5a4 3.25 0 0 1 8 0").k]

@icon("id-badge", C, "identity card employee pass name tag")
def _():
    # slot, head, shoulders: 3 apart (centerline) from each other and from the frame
    return [rect(4.5, 2, 15, 20, 2.5).f, line(10, 5, 14, 5).k,
            circ(12, 10.5, 2.5).k, P("M8 19a4 3 0 0 1 8 0").k]

# Full-proportion person matching `user` & `users` (head r=3.75 at cy=8.0, 12.5-wide shoulders top at y=14.75 ->
# exact 3.0 neck gap & natural 1:1.67 head-to-shoulder ratio!). Badges sit cleanly at mid-right (zero arm bite!).
def _user_base(cx=8.75):
    head = circ(cx, 8.0, 3.75)
    body_o = P("M%g 20.5v-.75a5 5 0 0 1 5-5h2.5a5 5 0 0 1 5 5v.75" % (cx - 6.25))
    body_f = P(body_o.d + "Z")
    return [head.f, body_o.oo, body_f.f.fo]

@icon("user-plus", C, "add person invite new account")
def _(): return _user_base() + [line(18.75, 8.5, 18.75, 13.5), line(16.25, 11.0, 21.25, 11.0)]

@icon("user-minus", C, "remove person delete account")
def _(): return _user_base() + [line(16.25, 11.0, 21.25, 11.0)]

@icon("user-check", C, "verified person approved account")
def _(): return _user_base() + [pl(16.0, 11.25, 17.75, 13.0, 21.25, 9.25)]

@icon("user-x", C, "remove person block account delete")
def _(): return _user_base() + [line(16.75, 9.0, 20.75, 13.0), line(20.75, 9.0, 16.75, 13.0)]

@icon("user-search", C, "find person lookup people")
def _():
    k = 2.4 / math.sqrt(2)
    return _user_base(8.5) + [circ(18.0, 11.75, 2.4).f, line(18.0 + k, 11.75 + k, 21.5, 15.25)]

@icon("user-circle", C, "profile avatar account person")
def _():
    a, b = _pt(12, 12, 10, 130), _pt(12, 12, 10, 50)
    sh = "M%g %gC6.9 16.75 9.3 15.5 12 15.5S17.1 16.75 %g %g" % (a[0], a[1], b[0], b[1])
    area = sh + "L19.5 23.5H4.5Z"      # runs past the ring; the ring is drawn again on top
    head = circ(12, 9.25, 3.25)
    return [circ(12, 12, 10).f, head.h, circ(12, 9.25, 3.25).k.fo, P(sh).oo, T(P(area), 0, 0.3).h.fo, P(sh).k.fo,
            arc(12, 12, 10, 35, 145).fo]

@icon("user-square", C, "profile avatar account person")
def _():
    sh = "M6.5 21C7 17.6 9.2 15.5 12 15.5S17 17.6 17.5 21"
    return [rect(3, 3, 18, 18, 3).f, circ(12, 9.25, 3.25).h, circ(12, 9.25, 3.25).k.fo, P(sh).oo,
            T(P(sh + "V23.5H6.5Z"), 0, 0.3).h.fo, P(sh).k.fo, line(6, 21, 18, 21).fo]

@icon("user-group", C, "people team members community")
def _():
    # front person keeps user's head : shoulder ratio (6.5 : 11.5 = 8.5 : 15); every head sits 3
    # (centerline) from its shoulders and the side heads 3 from the front head (1 unit white at 2)
    side = [circ(18.75, 5.25, 2.25).f, P("M18.25 10.5h.5A3.25 3.25 0 0 1 22 13.75V15")]
    return [circ(12, 10.5, 3.25).f,
            body("M6.25 21A4.25 4.25 0 0 1 10.5 16.75h3A4.25 4.25 0 0 1 17.75 21")] + side + flipx(side)

@icon("baby", C, "child infant kid newborn")
def _():
    return [circ(12, 13.5, 8).f, P("M12 5.5V3.5A1.25 1.25 0 0 1 %s %s" % tuple(map(_f3, _pt(13.25, 3.5, 1.25, -45)))),
            dot(9, 12.75).k, dot(15, 12.75).k, P("M9.5 16.25a3 3 0 0 0 5 0").k]

# ---------------------------------------------------------------- hand
def _h_add(p, v, s=1.0): return (p[0] + s * v[0], p[1] + s * v[1])

def _h_isect(p, u, q, v):
    den = u[0] * v[1] - u[1] * v[0]
    s = ((q[0] - p[0]) * v[1] - (q[1] - p[1]) * v[0]) / den
    return (p[0] + s * u[0], p[1] + s * u[1])

def _h_fillet(p0, p1, p2, r):
    v1 = (p0[0] - p1[0], p0[1] - p1[1]); v2 = (p2[0] - p1[0], p2[1] - p1[1])
    l1 = math.hypot(*v1); l2 = math.hypot(*v2)
    u1 = (v1[0] / l1, v1[1] / l1); u2 = (v2[0] / l2, v2[1] / l2)
    ang = math.acos(max(-1, min(1, u1[0] * u2[0] + u1[1] * u2[1])))
    t = r / math.tan(ang / 2)
    a = (p1[0] + u1[0] * t, p1[1] + u1[1] * t); b = (p1[0] + u2[0] * t, p1[1] + u2[1] * t)
    sw = 1 if (u1[0] * u2[1] - u1[1] * u2[0]) < 0 else 0
    return a, b, r, sw

# Sleek, natural open hand: narrower 4-finger span (11.6 wide vs 14.0), taller graceful fingers,
# tucked 52-deg thumb, and slim rounded palm heel so the hand reads taller than wide at every weight.
HX = [7.9, 10.8, 13.7, 16.6, 19.5]
HTOP = [4.0, 2.25, 3.6, 6.6]
HKN = 12.2
def _hand():
    F = lambda x, y: "%s %s" % (_f3(x), _f3(y))
    ang = math.radians(52); dx, dy = -math.cos(ang), -math.sin(ang); nx, ny = dy, -dx
    th_r = 1.45; C = (7.9, 13.2)
    u1 = (dx, dy); u2 = (0.0, -1.0)
    fang = math.acos(u1[0] * u2[0] + u1[1] * u2[1])
    cr = 0.9; ct = cr / math.tan(fang / 2)
    c_in = (C[0] + u1[0] * ct, C[1] + u1[1] * ct)
    c_out = (C[0] + u2[0] * ct, C[1] + u2[1] * ct)
    qu = (C[0] + 3.4 * dx, C[1] + 3.4 * dy)
    ql = (qu[0] + 2 * th_r * nx, qu[1] + 2 * th_r * ny)
    h0 = (ql[0] - 4.0 * dx, ql[1] - 4.0 * dy)
    d = ["M" + F(*c_out)]
    walls = []
    for k in range(4):
        x0, x1, top = HX[k], HX[k + 1], HTOP[k]
        r = (x1 - x0) / 2
        d.append("L" + F(x0, top + r))
        d.append("A%s %s 0 0 1 %s" % (_f3(r), _f3(r), F(x1, top + r)))
        if k < 3:
            rn = (HX[k + 2] - HX[k + 1]) / 2
            yc = max(top + r, HTOP[k + 1] + rn)
            d.append("L" + F(x1, yc)); walls.append((x1, yc))
    c2 = (h0[0] - 1.9 * dx, h0[1] - 1.9 * dy)
    d.append("L" + F(HX[4], 15.0))
    d.append("A5.7 6.2 0 0 1 13.8 21.2L12.0 21.2C9.6 21.2 %s %s" % (F(*c2), F(*h0)))
    d.append("L%sA%s %s 0 0 1 %sL%sA%s %s 0 0 0 %sZ" % (
        F(*ql), _f3(th_r), _f3(th_r), F(*qu), F(*c_in), _f3(cr), _f3(cr), F(*c_out)))
    w_o = [line(x, y, x, HKN).oo for x, y in walls]
    w_f = [line(x, y + 0.35, x, HKN).k.fo for x, y in walls]
    return [P("".join(d)).f] + w_o + w_f

HW = dict(dx=0.9, dy=1.2, sx=0.88, rot=12, cx=12, cy=12)
@icon("hand-wave", C, "hello hi greeting wave goodbye")
def _():
    pc = T(dot((HX[0] + HX[1]) / 2, HTOP[0] + 1.45), **HW).dot
    marks = [arc(pc[0], pc[1], 4.25, 198, 236), arc(pc[0], pc[1], 7.0, 198, 222)]
    return T(_hand(), **HW) + marks

def _shake():
    """Clean horizontal handshake: symmetric left/right sleeves, smooth G1 thumb-clasp curve across top-center,
    and cleanly spaced fingers tucked neatly along the lower-right."""
    # G1-smooth outer silhouette: rounded sleeves + curved top saddle + rounded lower clasp apex (0 kinks)
    body = rpoly(
        [(2.5, 8.0), (6.5, 8.0), (12.0, 6.8), (17.5, 8.0), (21.5, 8.0),
         (21.5, 15.0), (18.5, 15.0), (12.2, 19.3), (6.25, 15.0), (2.5, 15.0)],
        [1.25, 1.5, 4.5, 1.5, 1.25, 1.25, 0.5, 2.25, 0.75, 1.25]
    )
    # G1-smooth thumb clasp curving cleanly from exact top saddle (12, 6.904) across to right cuff seam x=19.0
    clasp_o = rpoly([(12.0, 6.904), (8.6, 10.4), (19.0, 13.75)], 1.65, closed=False).oo
    clasp_f = rpoly([(12.0, 5.8), (12.0, 6.904), (8.6, 10.4), (19.5, 13.95)], [0, 0.5, 1.65, 0], closed=False).k.fo
    # Two clean tucked finger-clasp ticks meeting exact lower-right slope (generously spaced at w=2)
    f1_o = line(14.5, 15.15, 16.4, 16.433).oo
    f2_o = line(12.2, 16.6, 14.2, 17.935).oo
    f1_f = line(14.1, 14.9, 17.6, 17.25).k.fo
    f2_f = line(11.9, 16.45, 15.3, 18.7).k.fo
    c_l_o = line(5.25, 8.0, 5.25, 15.0).oo
    c_r_o = line(19.0, 8.0, 19.0, 15.0).oo
    c_l_f = line(5.25, 6.8, 5.25, 16.2).k.fo
    c_r_f = line(19.0, 6.8, 19.0, 16.2).k.fo
    return [body.f, clasp_o, clasp_f, f1_o, f2_o, f1_f, f2_f, c_l_o, c_r_o, c_l_f, c_r_f]

@icon("handshake", C, "deal agreement partnership greeting")
def _(): return _shake()

# The a_core heart, rewritten so no control point sits on its own end point
HEART = ("M16.5 3.75C19.15 3.75 21.25 5.9 21.25 8.6C21.25 14.25 13.75 19.25 12 20.25"
         "C10.25 19.25 2.75 14.25 2.75 8.6C2.75 5.9 4.85 3.75 7.5 3.75C9.5 3.75 11.15 4.9 12 6.6"
         "C12.85 4.9 14.5 3.75 16.5 3.75Z")

@icon("heart-handshake", C, "care support charity love deal")
def _():
    # Pure symmetric pack HEART silhouette + clean, generously spaced handshake clasp lines
    # Exact intersections on right lower HEART curve: t=0.31 -> (19.48, 13.56), t=0.53 -> (16.90, 16.53), t=0.75 -> (14.19, 18.80)
    clasp_o = rpoly([(12.0, 6.6), (8.6, 10.0), (19.48, 13.56)], 1.65, closed=False).oo
    clasp_f = rpoly([(12.0, 5.75), (12.0, 6.6), (8.6, 10.0), (20.6, 13.93)], [0, 0.5, 1.65, 0], closed=False).k.fo
    f1_o = line(14.1, 14.6, 16.90, 16.53).oo
    f2_o = line(11.6, 17.0, 14.19, 18.80).oo
    f1_f = line(13.8, 14.4, 18.0, 17.3).k.fo
    f2_f = line(11.4, 16.85, 15.4, 19.65).k.fo
    return [P(HEART).f, clasp_o, clasp_f, f1_o, f2_o, f1_f, f2_f]

DX_PP = -1.1              # whole-icon shift along the anti-diagonal (centres the ink box)
KT_PP = (234, 306)        # parameter range of the rim knock-out on the near half of the opening

@icon("party-popper", C, "celebrate confetti birthday congrats tada")
def _():
    # round 5 redesign: a bigger cone (12.5 long on the 45-degree axis x + y = 24, apex r1.5) with a clear
    # elliptical opening (4 x 1.5), and three deliberate marks fanning out of it, the whole icon symmetric
    # about the axis: a streamer straight up, a dash along the axis, the mirror streamer to the right.
    # The cone's sides are the tangents from the apex to the opening, so they end exactly on it (smooth).
    r2 = math.sqrt(2)
    ax, ay, ln, a, b = 2.5, 21.5, 13.0, 4.0, 1.75
    m = (ax + ln / r2, ay - ln / r2)                                    # centre of the opening
    def loc(u, v): return (m[0] + (u + v) / r2, m[1] + (u - v) / r2)    # u across, v along the axis (to the tip of the fan)
    yt = -b * b / ln; xt = a * math.sqrt(1 - b * b / (ln * ln))        # tangent points
    t1, t2 = loc(-xt, yt), loc(xt, yt)
    cone = rpoly([t1, (ax, ay), t2], 1.5, closed=False)
    p, q = loc(a, 0), loc(-a, 0)
    mouth = P("M%s %sA%s %s 45 1 1 %s %sA%s %s 45 1 1 %s %sZ" % tuple(map(_f3, (p[0], p[1], a, b, q[0], q[1], a, b, p[0], p[1]))))
    # filled: cone + opening solid; the opening's near rim is a knock-out that stops well inside the sides
    body = union_shape(rpoly([t1, (ax, ay), t2], 1.5), mouth)
    k0 = loc(a * math.cos(math.radians(KT_PP[0])), b * math.sin(math.radians(KT_PP[0])))
    k1 = loc(a * math.cos(math.radians(KT_PP[1])), b * math.sin(math.radians(KT_PP[1])))
    rim = P("M%s %sA%s %s 45 0 0 %s %s" % tuple(map(_f3, (k0[0], k0[1], a, b, k1[0], k1[1]))))
    # marks: each starts exactly 3.25 (centreline) clear of the opening and is 4 long: straight up (an S
    # streamer, +-1.25 sway), along the axis (a dash), and the streamer's mirror image
    g, L = 3.25, 4.0
    rim_pts = _poly(mouth, 64)[0]
    def clear(p): return min(math.hypot(p[0] - q[0], p[1] - q[1]) for q in rim_pts)
    h = next(k / 40 for k in range(80, 400) if clear((m[0], m[1] - k / 40)) >= g)
    s = (m[0], m[1] - h); e = (s[0], s[1] - L)
    up = [s, (s[0] - 1.25, s[1] - L / 3), (s[0] + 1.25, s[1] - 2 * L / 3), e]
    mir = [(24 - y, 24 - x) for x, y in up]                             # reflection about x + y = 24
    def cub(q): return P("M%s %sC%s %s %s %s %s %s" % tuple(map(_f3, sum(q, ()))))
    d0 = loc(0, b + g); d1 = loc(0, b + g + L)                       # the far rim's normal is the axis
    marks = [cub(up), line(d0[0], d0[1], d1[0], d1[1]), cub(mir)]
    return T([cone.oo, mouth.oo, body.f.fo, rim.k.fo] + marks, DX_PP, -DX_PP)

