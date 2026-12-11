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

# arrowheads: bold uniform secondary system (orthogonal 4.75 x 4.75, diagonal 6.25)
def ah(x, y, ux, uy):
    if ux and uy:
        return pl(x - ux * 6.25, y, x, y, x, y - uy * 6.25)
    o = 4.75; px, py = -uy, ux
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
    """Flap V. inset 0 lands its ends exactly on the straight side walls (3.25 below the top)."""
    ys = y0 + 3.25; ym = y0 + 0.55 * (y1 - y0); cx = (x0 + x1) / 2
    s = (ym - ys) / (cx - x0)
    a = (x0 + inset, ys + s * inset); b = (x1 - inset, ys + s * inset)
    return rpoly([a, (cx, ym), b], 1.5, closed=False)

def env(x0=2, y0=4.5, x1=22, y1=19.5):
    """Envelope: tactile squircle body (r 3.25) + flap (outline) / flap knock-out (filled)."""
    return [rect(x0, y0, x1 - x0, y1 - y0, 3.25).f, _flap(x0, y0, x1, y1).oo, _flap(x0, y0, x1, y1, 3).k.fo]

BADGE_RHO = math.sqrt(41)                       # 6.403: (22,13) and (11.775,19.5) both lie on it
_EB = 18 - math.sqrt(41 - 1.5 ** 2)             # 11.775
ENV_TRIM = ("M22 13V7.75A3.25 3.25 0 0 0 18.75 4.5H5.25A3.25 3.25 0 0 0 2 7.75v8.5A3.25 3.25 0 0 0 5.25 19.5H%s" % _f3(_EB))
def env_badge():
    """Envelope trimmed for a bottom-right badge."""
    body_f = P(ENV_TRIM + "A%s %s 0 0 1 22 13Z" % (_f3(BADGE_RHO), _f3(BADGE_RHO)))
    return [P(ENV_TRIM).oo, body_f.f.fo, _flap(2, 4.5, 22, 19.5).oo, _flap(2, 4.5, 22, 19.5, 3).k.fo]

@icon("mail", C, "email envelope letter message")
def _(): return env()

@icon("mail-open", C, "email read envelope opened")
def _():
    b = rpoly([(2, 9.5), (12, 3), (22, 9.5), (22, 21), (2, 21)], [2, 1.75, 2, 3.25, 3.25])
    l = _hit(b, (12, 15.5), (2.3, 10.41))          # flap ends exactly on the body's rounded corners
    return [b.f, rpoly([l, (12, 15.5), (24 - l[0], l[1])], 1.5, closed=False).oo,
            rpoly([(5, 11.83), (12, 15.5), (19, 11.83)], 1.5, closed=False).k.fo]

@icon("mails", C, "emails envelopes multiple inbox")
def _():
    x0, y0, x1, y1, r = 7.5, 4, 21.5, 15.5, 3.0
    front = rect(x0, y0, x1 - x0, y1 - y0, r)
    l = _hit(front, (14.5, 9.75), (8.2, 5.25))
    fl_o = rpoly([l, (14.5, 9.75), (29 - l[0], l[1])], 1.0, closed=False)
    fl_f = rpoly([(10.5, 7.25), (14.5, 10.25), (18.5, 7.25)], 1.0, closed=False)
    return stack_wrap_ll(x0, y0, x1, y1, r=r, dx=5.0, dy=4.5) + [front.F, fl_o.oo, fl_f.k.fo]

@icon("mail-check", C, "email sent verified envelope done")
def _(): return T(env_badge() + b_check(), 0, -0.5)

@icon("mail-plus", C, "email new compose envelope add")
def _(): return T(env_badge() + b_plus(), 0, -0.5)

@icon("inbox", C, "tray email received")
def _():
    def mk_b():
        return rpoly([(5.5, 3.5), (18.5, 3.5), (21.25, 12.5), (21.25, 20.5), (2.75, 20.5), (2.75, 12.5)],
                     [2.5, 2.5, 1.5, 3.25, 3.25, 1.5])
    b0 = mk_b()
    l = _hit(b0, (8, 12.5), (2.75, 12.5))
    tray = [l, (8, 12.5), (9.5, 15.5), (14.5, 15.5), (16, 12.5), (24 - l[0], 12.5)]
    well = rpoly([(6.5, 5.25), (17.5, 5.25), (19.5, 11.75), (15.5, 11.75), (14, 14.75), (10, 14.75), (8.5, 11.75), (4.5, 11.75)],
                 [1.25, 1.25, 0.75, 0.75, 1, 1, 0.75, 0.75])
    return [b0.oo, rpoly(tray, 1, closed=False).oo, mk_b().f.fo, well.h.fo]

@icon("send", C, "paper plane submit message")
def _():
    def xy(u, v): return (12.1 + (u + v) / math.sqrt(2), 11.9 + (v - u) / math.sqrt(2))
    nose, tail_l, notch, tail_r = xy(13.25, 0), xy(-7, -9.5), xy(-3.25, 0), xy(-7, 9.5)
    kite = rpoly([nose, tail_r, notch, tail_l], [1, 1.5, 1, 1.5])
    s = _hit(kite, xy(0, 0), notch); e = _hit(kite, xy(0, 0), nose)
    k0, k1 = xy(-5.25, 0), xy(6, 0)
    return [kite.f, line(s[0], s[1], e[0], e[1]).oo, line(k0[0], k0[1], k1[0], k1[1]).k.fo]

@icon("paperclip", C, "attachment attach clip file")
def _():
    yT, yB, yd = 5.25, 16.5, 8.25
    d = ("M10.25 {T}V{B}A1.75 1.75 0 0 0 12 {B1}A1.75 1.75 0 0 0 13.75 {B}V{T}A3.5 3.5 0 0 0 10.25 {T3}"
         "A3.5 3.5 0 0 0 6.75 {T}V{B}A5.25 5.25 0 0 0 12 {B5}A5.25 5.25 0 0 0 17.25 {B}V{D}").format(
        T=yT, B=yB, D=yd, B1=yB + 1.75, B5=yB + 5.25, T3=yT - 3.5)
    return [T(P(d), 0.75, 0.5, rot=45)]

# ---------------------------------------------------------------- bubbles
BSQ = [(3, 3.5), (21, 3.5), (21, 17), (9, 17), (3, 21.5)]
BSQ_R = [3.5, 3.5, 3.5, 1.25, 1.25]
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
    front = rpoly([(2, 9), (15.5, 9), (15.5, 18.5), (6, 18.5), (2, 21.5)], [3, 3, 3, 1, 1])
    back_o = "M8.5 6A3 3 0 0 1 11.5 3H19a3 3 0 0 1 3 3v3.5a3 3 0 0 1-3 3h-.5"
    back_f = rect(8.5, 3, 13.5, 9.5, 3)
    return [P(back_o).oo, back_f.f.fo, front.F]

@icon("message-dots", C, "chat typing bubble comment ellipsis")
def _(): return [bsq().f, dot(7.75, 10.25).k, dot(12, 10.25).k, dot(16.25, 10.25).k]

@icon("message-plus", C, "new chat comment add bubble")
def _(): return [bsq().f, line(12, 6.75, 12, 13.75).k, line(8.5, 10.25, 15.5, 10.25).k]

# ---------------------------------------------------------------- phone handset
def _handset_shape():
    """Quarter-ring handset centered on (12, 12): spans 3.0..21.0 on both axes."""
    O = (18, 6); Ro, Ri, r = 14.5, 10.25, 2
    A = (9.75 - r, 8.75 - r)
    dx, dy = O[0] - A[0], O[1] - A[1]; d = math.hypot(dx, dy)
    a = (r * r - Ri * Ri + d * d) / (2 * d); h = math.sqrt(r * r - a * a)
    m = (A[0] + a * dx / d, A[1] + a * dy / d)
    I1 = (m[0] - h * dy / d, m[1] + h * dx / d)
    mir = lambda p: (O[0] - (p[1] - O[1]), O[1] - (p[0] - O[0]))
    I2 = mir(I1)
    F = lambda p: "%s %s" % (_f3(p[0]), _f3(p[1]))
    d_ = ("M3.5 6V4.5A2 2 0 0 1 5.5 2.5H7.75A2 2 0 0 1 9.75 4.5V6.75A2 2 0 0 1 " + F(I1) +
          "A10.25 10.25 0 0 0 " + F(I2) + "A2 2 0 0 1 17.25 14.25H19.5A2 2 0 0 1 21.5 16.25V18.5"
          "A2 2 0 0 1 19.5 20.5H18A14.5 14.5 0 0 1 3.5 6Z")
    return T(P(d_), -0.5, 0.5)

HANDSET = None
def handset():
    global HANDSET
    if HANDSET is None: HANDSET = _handset_shape()
    return T(HANDSET)

@icon("phone", C, "call telephone handset contact")
def _(): return [handset().f]

@icon("phone-call", C, "calling ringing telephone")
def _(): return [handset().f, arc(12.5, 11.5, 3.5, -90, 0), arc(12.5, 11.5, 7.5, -90, 0)]

@icon("phone-incoming", C, "call received telephone")
def _(): return [handset().f, line(20.25, 3.75, 13.75, 10.25), ah(13.75, 10.25, -1, 1)]

@icon("phone-outgoing", C, "call dial telephone")
def _(): return [handset().f, line(13.75, 10.25, 20.25, 3.75), ah(20.25, 3.75, 1, -1)]

@icon("phone-missed", C, "call missed declined telephone")
def _(): return [handset().f, line(14, 4, 20, 10), line(20, 4, 14, 10)]

@icon("phone-off", C, "hang up end call mute telephone")
def _(): return [handset().f, line(21, 3, 3, 21).G.R.fo, line(21, 3, 3, 21).O]

@icon("voicemail", C, "voice message tape recorder")
def _():
    return [circ(6.25, 12, 4.25).f, circ(17.75, 12, 4.25).f, line(6.25, 16.25, 17.75, 16.25)]

@icon("megaphone", C, "announce loudspeaker marketing shout")
def _():
    horn = rpoly([(3.5, 8.5), (9, 8.5), (20, 3), (20, 20), (9, 14.5), (3.5, 14.5)], [1.5, 1, 1.5, 1.5, 1, 1.5])
    h = [(5, 14.5), (6, 20), (9, 20), (9, 14.5)]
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

REPLY = [P("M3.5 9.25H11.5a8.5 8.5 0 0 1 8.5 8.5v1.5"), ah(3.5, 9.25, -1, 0)]
@icon("reply", C, "respond answer message back")
def _(): return REPLY

@icon("reply-all", C, "respond everyone answer message")
def _():
    return [P("M8.5 9.25H11.75a8.5 8.5 0 0 1 8.5 8.5v1.5"), ah(8.5, 9.25, -1, 0), ah(3.25, 9.25, -1, 0)]

@icon("forward", C, "share send on message")
def _(): return flipx(REPLY)

@icon("at-sign", C, "email mention address at")
def _():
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
            pl(12.5, 21, 16.75, 11, 21, 21), line(14.09375, 17.25, 19.40625, 17.25)]

# ---------------------------------------------------------------- people
@icon("contact-book", C, "address book contacts phonebook directory")
def _():
    return [rect(5.5, 2, 15, 20, 3.25).f, line(3, 7, 5.5, 7), line(3, 12, 5.5, 12), line(3, 17, 5.5, 17),
            circ(13, 9.75, 2.5).k, P("M9 18.5a4 3.25 0 0 1 8 0").k]

@icon("id-badge", C, "identity card employee pass name tag")
def _():
    return [rect(4.5, 2, 15, 20, 3.25).f, line(10, 5, 14, 5).k,
            circ(12, 10.5, 2.5).k, P("M8 19a4 3 0 0 1 8 0").k]

def _user_base(cx=8.75):
    return [circ(cx, 8.0, 3.75).f] + user_torso(cx - 6.25, cx + 6.25, 14.75, 20.5, 5.0, 1.65)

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
    area = sh + "L19.5 23.5H4.5Z"
    head = circ(12, 9.25, 3.25)
    return [circ(12, 12, 10).f, head.h, circ(12, 9.25, 3.25).k.fo, P(sh).oo, T(P(area), 0, 0.25).h.fo, P(sh).k.fo,
            arc(12, 12, 10, 35, 145).fo]

@icon("user-square", C, "profile avatar account person")
def _():
    sh = "M7 21C7.4 17.6 9.4 15.5 12 15.5S16.6 17.6 17 21"
    return [SQ().f, circ(12, 9.25, 3.25).h, circ(12, 9.25, 3.25).k.fo, P(sh).oo,
            T(P(sh + "V23.5H7Z"), 0, 0.25).h.fo, P(sh).k.fo, line(7, 21, 17, 21).fo]

@icon("user-group", C, "people team members community")
def _():
    # Sheet 2 direction: side members render as solid people behind the front person's halo in filled mode
    side_o = [circ(18.75, 5.25, 2.25).f, P("M18.25 10.5h.5A3.25 3.25 0 0 1 22 13.75V15.5").oo]
    side_f = [rpoly([(16.0, 10.5), (22.0, 10.5), (22.0, 16.0), (16.0, 16.0)], [2.0, 3.25, 1.5, 1.0]).f.fo]
    return (side_o + flipx(side_o) + side_f + flipx(side_f) +
            [circ(12, 10.5, 3.25).F.R] + user_torso(6.25, 17.75, 16.75, 21.0, 4.25, 1.5, role="F"))

@icon("baby", C, "child infant kid newborn")
def _():
    return [circ(12, 13.5, 8).f, P("M12 5.5V3.5A1.25 1.25 0 0 1 %s %s" % tuple(map(_f3, _pt(13.25, 3.5, 1.25, -45)))),
            dot(9, 12.75).k, dot(15, 12.75).k, P("M9.5 16.25a3 3 0 0 0 5 0").k]

# ---------------------------------------------------------------- hand
# Sheet 1 natural open hand: grid-aligned 3.25-pitch graduated fingers (0 thin-gap, 0 thin-ink, 0 offgrid)
HX = [7.75, 11.0, 14.25, 17.5, 20.75]
HTOP = [4.5, 2.75, 3.75, 6.25]
HKN = 12.0
def _hand():
    F = lambda x, y: "%s %s" % (_f3(x), _f3(y))
    ang = math.radians(50); dx, dy = -math.cos(ang), -math.sin(ang); nx, ny = dy, -dx
    th_r = 1.5; C = (7.75, 13.25)
    u1 = (dx, dy); u2 = (0.0, -1.0)
    fang = math.acos(u1[0] * u2[0] + u1[1] * u2[1])
    cr = 0.85; ct = cr / math.tan(fang / 2)
    c_in = (C[0] + u1[0] * ct, C[1] + u1[1] * ct)
    c_out = (C[0] + u2[0] * ct, C[1] + u2[1] * ct)
    qu = (C[0] + 3.25 * dx, C[1] + 3.25 * dy)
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
    d.append("A6.25 6.25 0 0 1 14.5 21.25L12.5 21.25C10.0 21.25 %s %s" % (F(*c2), F(*h0)))
    d.append("L%sA%s %s 0 0 1 %sL%sA%s %s 0 0 0 %sZ" % (
        F(*ql), _f3(th_r), _f3(th_r), F(*qu), F(*c_in), _f3(cr), _f3(cr), F(*c_out)))
    w_o = [line(x, y, x, HKN).oo for x, y in walls]
    w_f = [line(x, y - 0.75, x, HKN).k.fo for x, y in walls]
    return [P("".join(d)).f] + w_o + w_f

HW = dict(dx=0.15, dy=1.0, sx=0.86, rot=12, cx=12, cy=12)
@icon("hand-wave", C, "hello hi greeting wave goodbye")
def _():
    pc = T(dot((HX[0] + HX[1]) / 2, HTOP[0] + 1.625), **HW).dot
    marks = [arc(pc[0], pc[1], 4.25, 198, 236), arc(pc[0], pc[1], 7.25, 198, 222)]
    return T(_hand(), **HW) + marks

def _shake():
    """Centered horizontal handshake with unified solid filled hands and >= 3.25 cuff/finger clearances."""
    body = rpoly(
        [(2.25, 7.25), (6.5, 7.25), (12.0, 6.0), (17.5, 7.25), (21.75, 7.25),
         (21.75, 14.5), (18.5, 14.5), (12.25, 18.75), (6.0, 14.5), (2.25, 14.5)],
        [1.25, 1.5, 4.5, 1.5, 1.25, 1.25, 0.5, 2.25, 0.75, 1.25]
    )
    top_sh = _hit(body, (12.0, 9.0), (12.0, 6.0))
    clasp_o = rpoly([top_sh, (8.75, 9.75), (18.5, 12.75)], 1.65, closed=False).oo
    clasp_f = rpoly([(11.5, 7.85), (9.0, 10.25), (15.75, 12.35)], 1.5, closed=False).k.fo
    h1 = _hit(body, (13.75, 15.0), (16.5, 16.5))
    cr_b = _hit(body, (18.5, 10.0), (18.5, 14.5))
    f1_o = line(13.75, 15.0, h1[0], h1[1]).oo
    f1_f = line(12.75, 14.75, 15.0, 16.0).k.fo
    c_l_o = line(5.5, 7.25, 5.5, 14.5).oo
    c_r_o = line(18.5, 7.25, cr_b[0], cr_b[1]).oo
    c_l_f = line(5.5, 6.0, 5.5, 15.75).k.fo
    c_r_f = line(18.5, 6.0, 18.5, 15.75).k.fo
    return [body.f, clasp_o, clasp_f, f1_o, f1_f, c_l_o, c_r_o, c_l_f, c_r_f]

@icon("handshake", C, "deal agreement partnership greeting")
def _(): return _shake()

HEART = ("M16.5 3.75C19.15 3.75 21.25 5.9 21.25 8.6C21.25 14.25 13.75 19.25 12 20.25"
         "C10.25 19.25 2.75 14.25 2.75 8.6C2.75 5.9 4.85 3.75 7.5 3.75C9.5 3.75 11.15 4.9 12 6.6"
         "C12.85 4.9 14.5 3.75 16.5 3.75Z")

@icon("heart-handshake", C, "care support charity love deal")
def _():
    hrt = P(HEART)
    hh_r = _hit(hrt, (8.75, 10.0), (19.5, 13.5))
    hh_f1 = _hit(hrt, (13.5, 15.25), (16.75, 17.25))
    clasp_o = rpoly([(12.0, 6.6), (8.75, 10.0), hh_r], 1.65, closed=False).oo
    clasp_f = rpoly([(11.5, 8.25), (9.0, 10.6), (16.25, 12.9)], 1.5, closed=False).k.fo
    f1_o = line(13.5, 15.25, hh_f1[0], hh_f1[1]).oo
    f1_f = line(12.5, 15.0, 14.85, 16.5).k.fo
    return [hrt.f, clasp_o, clasp_f, f1_o, f1_f]

DX_PP = -1.1
KT_PP = (234, 306)

@icon("party-popper", C, "celebrate confetti birthday congrats tada")
def _():
    r2 = math.sqrt(2)
    ax, ay, ln, a, b = 2.5, 21.5, 13.0, 4.0, 1.75
    m = (ax + ln / r2, ay - ln / r2)
    def loc(u, v): return (m[0] + (u + v) / r2, m[1] + (u - v) / r2)
    yt = -b * b / ln; xt = a * math.sqrt(1 - b * b / (ln * ln))
    t1, t2 = loc(-xt, yt), loc(xt, yt)
    cone = rpoly([t1, (ax, ay), t2], 1.5, closed=False)
    p, q = loc(a, 0), loc(-a, 0)
    mouth = P("M%s %sA%s %s 45 1 1 %s %sA%s %s 45 1 1 %s %sZ" % tuple(map(_f3, (p[0], p[1], a, b, q[0], q[1], a, b, p[0], p[1]))))
    body = union_shape(rpoly([t1, (ax, ay), t2], 1.5), mouth)
    k0 = loc(a * math.cos(math.radians(KT_PP[0])), b * math.sin(math.radians(KT_PP[0])))
    k1 = loc(a * math.cos(math.radians(KT_PP[1])), b * math.sin(math.radians(KT_PP[1])))
    rim = P("M%s %sA%s %s 45 0 0 %s %s" % tuple(map(_f3, (k0[0], k0[1], a, b, k1[0], k1[1]))))
    g, L = 3.25, 4.0
    rim_pts = _poly(mouth, 64)[0]
    def clear(pt_): return min(math.hypot(pt_[0] - q_[0], pt_[1] - q_[1]) for q_ in rim_pts)
    h = next(k / 40 for k in range(80, 400) if clear((m[0], m[1] - k / 40)) >= g)
    s = (m[0], m[1] - h); e = (s[0], s[1] - L)
    up = [s, (s[0] - 1.25, s[1] - L / 3), (s[0] + 1.25, s[1] - 2 * L / 3), e]
    mir = [(24 - y, 24 - x) for x, y in up]
    def cub(q_): return P("M%s %sC%s %s %s %s %s %s" % tuple(map(_f3, sum(q_, ()))))
    d0 = loc(0, b + g); d1 = loc(0, b + g + L)
    marks = [cub(up), line(d0[0], d0[1], d1[0], d1[1]), cub(mir)]
    return T([cone.oo, mouth.oo, body.f.fo, rim.k.fo] + marks, DX_PP, -DX_PP)
