from kit import *
from icons._shared import *
import math
C = "Media"

# ---------------------------------------------------------------- local helpers
CI = lambda: circ(12, 12, 10)
SQ = lambda: rect(3, 3, 18, 18, 3)

def bigdot(x, y, r=1.0):
    """Solid round dot (outline draws it filled too)."""
    e = circ(x, y, r).f
    e._svg = '<circle cx="%s" cy="%s" r="%s" fill="currentColor"/>' % tuple(map(lambda v: ("%g" % v), (x, y, r)))
    return e

def slash():
    """Diagonal 'off' slash: overlays in outline, cuts a clear gap in filled."""
    return [line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O]

def tri(x0, y0, y1, x1, r=(2, 2.25, 2)):
    """Play triangle: vertical back edge at x0 (y0..y1), tip at (x1, mid)."""
    return rpoly([(x0, y0), (x1, (y0 + y1) / 2), (x0, y1)], list(r))

def cut_in(el):
    """Outline: stroke. Filled: punch the shape out (area + stroke) of the body."""
    return [el.oo, T(el).h.fo, T(el).k.fo]

# ---------------------------------------------------------------- transport
# Transport triangles share one shape (depth/height ~0.79, tip ~65 deg) and one optical-centring rule:
# the ink box sits right of centre and the area centroid left of it, their midpoint ~+0.1..0.25.
PLAY = lambda: tri(6.5, 2.5, 21.5, 21.5)

@icon("play", C, "start run media video audio")
def _(): return [PLAY().f]

@icon("pause", C, "hold break media")
def _(): return [rect(5.5, 3.5, 4.5, 17, 1.5).f, rect(14, 3.5, 4.5, 17, 1.5).f]

@icon("stop", C, "halt end media square")
def _(): return [rect(4.5, 4.5, 15, 15, 2.5).f]

@icon("play-circle", C, "start run media video button")
def _(): return [CI().f] + cut_in(tri(9, 6.75, 17.25, 17.25, (1.25, 1.5, 1.25)))

@icon("pause-circle", C, "hold break media button")
def _(): return [CI().f, line(9.5, 8, 9.5, 16).k, line(14.5, 8, 14.5, 16).k]

@icon("stop-circle", C, "halt end media button")
def _(): return [CI().f] + cut_in(rect(8.5, 8.5, 7, 7, 1.5))

SKIP = lambda: [tri(4.25, 4.5, 19.5, 16, (1.5, 1.75, 1.5)).f, line(20, 4.5, 20, 19.5)]

@icon("skip-forward", C, "next track media")
def _(): return SKIP()

@icon("skip-back", C, "previous track media")
def _(): return flipx(SKIP())

FF = lambda: [tri(3.5, 5.5, 18.5, 13.25, (1.25, 0, 1.25)).f, tri(13.25, 5.5, 18.5, 23, (1.25, 1.5, 1.25)).f]

@icon("fast-forward", C, "speed skip ahead media")
def _(): return FF()

@icon("rewind", C, "back skip media")
def _(): return flipx(FF())

# ---------------------------------------------------------------- volume
# One speaker, in the same place in all four icons, so switching states never makes it jump.
# The set is centred as a whole: speaker + outer wave / x spans ink 2.25..21.75.
def speaker():
    return rpoly([(3, 8.5), (7, 8.5), (12, 4), (12, 20), (7, 15.5), (3, 15.5)], [1.5, 0.75, 1.25, 1.25, 0.75, 1.5]).f

W1 = lambda: arc(12, 12, 4.5, -45, 45)
W2 = lambda: arc(12, 12, 9, -50, 50)

@icon("volume", C, "sound speaker audio")
def _(): return [speaker()]

@icon("volume-low", C, "sound speaker quiet audio")
def _(): return [speaker(), W1()]

@icon("volume-high", C, "sound speaker loud audio")
def _(): return [speaker(), W1(), W2()]

@icon("volume-x", C, "mute sound off silent")
def _(): return [speaker(), line(16, 9.5, 21, 14.5), line(21, 9.5, 16, 14.5)]

# ---------------------------------------------------------------- mic
def _mic():
    return [rect(8.5, 2.5, 7, 12, 3.5).f, P("M5 11a7 7 0 0 0 14 0"), line(12, 18, 12, 21.5)]

@icon("mic", C, "microphone record voice audio")
def _(): return _mic()

# mic-off: the capsule stops exactly on the slash centreline (left side at y=x=8.5, bottom arc at y=x=13.924),
# so no thin wedge of capsule is left between slash and capsule bottom. Filled (as b_interface bell-off) takes
# the right wall straight down to the slash, so both pieces end in clean 45 deg corners at the gap (the bottom
# arc met the gap edge at a sharp, curving point).
MIC_CUT = "M8.5 8.5V6a3.5 3.5 0 0 1 7 0v5a3.5 3.5 0 0 1-1.576 2.924"
MIC_CUT_F = "M8.5 8.5V6a3.5 3.5 0 0 1 7 0V15.5Z"

@icon("mic-off", C, "microphone mute silent")
def _(): return [P(MIC_CUT).oo, P(MIC_CUT_F).f.fo] + _mic()[1:] + slash()

# ---------------------------------------------------------------- audio gear
@icon("headphones", C, "audio listen music earphones")
def _():
    return [P("M3.5 14.25V11.75a8.5 8.5 0 0 1 17 0V14.25"),
            rect(3.5, 12.25, 5, 8.5, 2).f, rect(15.5, 12.25, 5, 8.5, 2).f]

@icon("headset", C, "support call center headphones microphone")
def _():
    return [P("M3.5 12.5V11a8.5 8.5 0 0 1 17 0V12.5"),
            rect(3.5, 10.5, 4.5, 7.5, 2).f, rect(16, 10.5, 4.5, 7.5, 2).f,
            P("M18.25 18a2.5 2.5 0 0 1-2.5 2.5H13.25"), bigdot(12, 20.5, 1.25)]

@icon("speaker", C, "audio sound device loudspeaker")
def _():
    return [rect(4.5, 2, 15, 20, 2.5).f, circ(12, 14.5, 3.75).k, dot(12, 7.25).k]

@icon("music", C, "song notes audio tune")
def _():
    return T([rpoly([(9, 18), (9, 5.5), (20, 3.5), (20, 16)], 1.5, closed=False),
              circ(6, 18, 3).f, circ(17, 16, 3).f], 0.25, -0.25)

@icon("music-note", C, "song note audio tune")
def _():
    return T([rpoly([(11.5, 17.5), (11.5, 3), (17, 5.25)], 0.75, closed=False),
              circ(8, 17.5, 3.5).f], 1.25, 0)

@icon("disc", C, "cd album dvd vinyl")
def _(): return [CI().f, circ(12, 12, 2.75).k, arc(12, 12, 6.5, 200, 250).k]

@icon("record", C, "rec recording capture dot")
def _():
    # big record dot in a ring (circle-dot has a small one); filled: solid button with a ring knocked out
    return [CI().oo, bigdot(12, 12, 5).oo, CI().f.fo, circ(12, 12, 7.25).k.fo]

RADIO_ANT = (9.5, 17.5)

@icon("radio", C, "fm am tuner broadcast receiver")
def _():
    return [line(RADIO_ANT[0], 7, RADIO_ANT[1], 3), rect(2, 7, 20, 14, 2.5).f, circ(8, 14, 3).k,
            line(14, 12, 19, 12).k, line(14, 16, 19, 16).k]

@icon("podcast", C, "broadcast show audio episode")
def _():
    return [rect(9.5, 5.5, 5, 9.5, 2.5).f, arc(12, 10.25, 8, 135, 405),
            line(12, 18, 12, 21.5), line(9, 21.5, 15, 21.5)]

@icon("live", C, "broadcast streaming on air signal")
def _():
    # a screen showing an on-air signal (kept distinct from the bare "broadcast" icon)
    return [rect(2, 4.5, 20, 15, 2.5).f, circ(12, 12, 2).k, circ(12, 12, 2).h.fo,
            arc(12, 12, 5.5, -35, 35).k, arc(12, 12, 5.5, 145, 215).k]

# ---------------------------------------------------------------- film / tv
@icon("film", C, "movie cinema strip reel")
def _():
    out = [SQ().f]
    for x in (7.25, 16.75):
        out += [line(x, 3, x, 21).oo]
    out += [line(3, 12, 21, 12).oo]
    for y in (7.5, 16.5):
        out += [line(3, y, 7.25, y).oo, line(16.75, y, 21, y).oo]
    out += [rect(9.25, 5, 5.5, 5.5, 1).h.fo, rect(9.25, 13.5, 5.5, 5.5, 1).h.fo]
    for y in (7, 12, 17):
        out += [dot(5.5, y).k.fo, dot(18.5, y).k.fo]
    return out

@icon("clapperboard", C, "movie film scene director action")
def _():
    piv = dict(rot=-10, cx=3, cy=9.25)
    arm = T(rect(3, 5.25, 18, 4.0, 1.4), **piv)
    ux, uy = -1.75 / math.hypot(1.75, 4.0), 4.0 / math.hypot(1.75, 4.0); et, eb = 1.6 / uy, 1.2 / uy
    out = [rect(3, 12.25, 18, 8.75, 2.5).f, arm.F]
    for xt in (8.5, 13.25, 17.75):
        out += [T(line(xt, 5.25, xt - 1.75, 9.25), **piv).k.oo,
                T(line(xt - ux * et, 5.25 - uy * et, xt - 1.75 + ux * eb, 9.25 + uy * eb), **piv).k.R.fo]
    return out

@icon("tv", C, "television screen watch")
def _(): return [pl(7.5, 2.5, 12, 7, 16.5, 2.5), rect(2, 7, 20, 14.5, 2.5).f]

# ---------------------------------------------------------------- camera
def cam_body(br=2.5):
    return rpoly([(2, 6.5), (7.5, 6.5), (9, 3.5), (15, 3.5), (16.5, 6.5), (22, 6.5), (22, 20.5), (2, 20.5)],
                 [2.5, 1, 1, 1, 1, 2.5, br, 2.5]).f

@icon("camera", C, "photo picture snapshot")
def _(): return [cam_body(), circ(12, 13.5, 3.75).k]

# camera-off: the slash stops exactly on the body's bottom-right corner arc (centre 19.5,18 r2.5 meets y=x at
# 20.3508) instead of ending 0.85 short of it. Filled: its gap runs on out through the corner, and the lens is
# punched as a hole (as b_interface eye-off), so no lens-ring crescents or corner-rim slivers are left. The
# filled body takes that corner square (as bell-off takes its wall straight): the corner lies in the gap, and
# both pieces end in clean 45 deg corners on straight edges instead of a sharp tip on the corner arc.
CAM_SL = 20.3508

@icon("camera-off", C, "photo disabled no camera")
def _():
    lens_o = circ(12, 13.5, 3.75).oo
    lens_o.omin = 1.0
    lens = circ(12, 13.5, 3.75)
    return [cam_body().oo, cam_body(0).fo, lens_o, T(lens).h.fo, T(lens).k.fo,
            line(3, 3, 23, 23).G.R.fo, line(3, 3, 21, 21).O]

def _chord_arrow(cx, cy, r, a0, a1, size):
    """Arc with a head whose axis follows the chord over the last size*cos45 of the arc (not the end tangent),
    so both legs sit symmetric about the arc: the inner leg no longer runs 1.15 off the arc."""
    tip = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    ab = a1 - math.copysign(math.degrees(size * math.cos(math.radians(45)) / r), a1 - a0)
    back = (cx + r * math.cos(math.radians(ab)), cy + r * math.sin(math.radians(ab)))
    return [arc(cx, cy, r, a0, a1), head(math.degrees(math.atan2(tip[1] - back[1], tip[0] - back[0])), tip[0], tip[1], size)]

@icon("camera-flip", C, "switch rotate selfie front back")
def _():
    # Two clean opposing curved arrows at r=4.15 ending almost vertically (355/175 deg) so both 45-deg
    # arrowhead wings sit cleanly outside the arc with zero inner pinch even at f 2.0.
    r = 4.15; cy = 13.5
    top_a = arc(12, cy, r, 215, 355)
    bot_a = arc(12, cy, r, 35, 175)
    x1, y1 = 12 + r * math.cos(math.radians(355)), cy + r * math.sin(math.radians(355))
    x2, y2 = 12 + r * math.cos(math.radians(175)), cy + r * math.sin(math.radians(175))
    return [cam_body(), top_a.k, head(85, x1, y1, 1.75).k, bot_a.k, head(-95, x2, y2, 1.75).k]

# ---------------------------------------------------------------- images
# Every ridge segment is 45 deg; the ridge ends on the frame's straight edge or exactly on its corner tangent point.
MOUNT = [(3, 16.5), (8, 11.5), (13, 16.5), (16.25, 13.25), (21, 18)]
def _image(mount=MOUNT, sun=(15.5, 8.25, 2), right=20.9):
    m = rpoly(mount, 1, closed=False)
    # filled: knock-out that stops short of the frame edge (1.7 solid margin)
    fm = list(mount)
    def inset(p, q, d=1.75):
        L = math.hypot(q[0] - p[0], q[1] - p[1]); return (p[0] + (q[0] - p[0]) * d / L, p[1] + (q[1] - p[1]) * d * 1 / L)
    fm[0] = inset(fm[0], fm[1], 2.4)
    if fm[-1][0] >= right: fm[-1] = inset(fm[-1], fm[-2], 2.4)
    sun = circ(*sun)
    return [m.oo, rpoly(fm, 1, closed=False).k.fo, sun.oo, T(sun).h.fo]

@icon("image", C, "photo picture gallery landscape")
def _(): return [SQ().f] + _image()

# STACK RULE (shared by mails, images, files, folders, copy; full text above `files` in f_files.py): the back
# layer is the front's top-left corner and its two straight edges offset outward by 3 (3 centreline gap),
# corner concentric with the front's (r + 3), each arm ending exactly opposite the next corner tangent of the
# front. A plain stroke in both styles. The pair fills the live area.
def _stack_back(x0, y0, x1, y1, r, xe=None, ye=None, d=3):
    xe = x1 - r if xe is None else xe
    ye = y1 - r if ye is None else ye
    return P("M%g %gV%gA%g %g 0 0 1 %g %gH%g" % (x0 - d, ye, y0 + r, r + d, r + d, x0 + r, y0 - d, xe))

@icon("images", C, "photos pictures gallery album")
def _():
    # Two identical 14x13 photo frames: back frame wraps cleanly lower-left with curved corners at both ends
    return stack_wrap_ll(7.5, 3, 21.5, 16, r=2.5, dx=5.0, dy=5.0) + [
        rect(7.5, 3, 14, 13, 2.5).F] + \
        _image([(7.5, 13.75), (11.75, 9.75), (15.25, 13.25), (18.0, 11.25), (21.5, 13.75)], (16.75, 7.0, 1.35), 21.4)

@icon("image-plus", C, "add photo picture upload")
def _():
    # sun moved to 13.25,8 so its filled hole keeps 1.07 solid to the badge clearing at width 2 (was 0.07)
    fr = "M21 12.5V6a3 3 0 0 0-3-3H6a3 3 0 0 0-3 3v12a3 3 0 0 0 3 3h6.5"
    return [P(fr).oo, SQ().f.fo, badge_clear()] + _image([(3, 16.5), (8, 11.5), (12, 15.5)], (13.25, 8, 2)) + b_plus()

@icon("aperture", C, "camera lens shutter iris photography")
def _():
    """Six blade edges: each runs along one side of the central hexagon and on to the rim.
    Filled: solid lens, hexagon opening punched out, blade edges knocked out short of the rim."""
    ri, R = 8 / math.sqrt(3), 10   # the two level blade edges land exactly on y 8 and 16
    V = [(12 + ri * math.cos(math.radians(60 * k - 60)), 12 + ri * math.sin(math.radians(60 * k - 60))) for k in range(6)]
    out = [CI().f]
    for k in range(6):
        a, b = V[k], V[(k + 1) % 6]
        dx, dy = b[0] - a[0], b[1] - a[1]
        ax, ay = a[0] - 12, a[1] - 12
        A = dx * dx + dy * dy; B = 2 * (ax * dx + ay * dy); Cc = ax * ax + ay * ay - R * R
        t = (-B + math.sqrt(B * B - 4 * A * Cc)) / (2 * A)
        e = (a[0] + dx * t, a[1] + dy * t)
        L = math.hypot(dx * t, dy * t)
        ei = (a[0] + dx * t * (L - 2.6) / L, a[1] + dy * t * (L - 2.6) / L)
        out += [line(a[0], a[1], e[0], e[1]).oo, line(a[0], a[1], ei[0], ei[1]).k.fo]
    return out

def _corner(x, y, sx, sy, L=5, r=2.5):
    return rpoly([(x, y + sy * L), (x, y), (x + sx * L, y)], r, closed=False)

@icon("focus", C, "autofocus target frame camera")
def _():
    return [_corner(3, 3, 1, 1), _corner(21, 3, -1, 1), _corner(3, 21, 1, -1), _corner(21, 21, -1, -1),
            circ(12, 12, 3.5).f]

# ---------------------------------------------------------------- video
def _video(off=False):
    wedge = [(16, 10), (21.5, 6.75), (21.5, 17.25), (16, 14)]
    body = [rect(2, 5.5, 14, 13, 2.5).f]
    fw = rpoly(wedge, [0.5, 1.5, 1.5, 0.5]).f.fo
    if off:
        # filled video-off: body's bottom-right corner square (it lies in the slash gap), as camera-off; the
        # wedge's lower edge (30 deg) crossed the gap edge at only 14 deg, leaving a needle, so the filled wedge
        # instead runs down to a 45 deg edge inside the gap and is cut straight. Everything it adds lies in the gap.
        body = [body[0].oo, rpoly([(2, 5.5), (16, 5.5), (16, 18.5), (2, 18.5)], [2.5, 2.5, 0, 2.5]).f.fo]
        fw = rpoly([(16, 10), (21.5, 6.75), (21.5, 21.5), (16, 16)], [0.5, 1.5, 0, 0]).f.fo
    return T(body + [rpoly(wedge, [0, 1.5, 1.5, 0], closed=False).oo, fw], 0.25, 0)

@icon("video", C, "camera record movie film")
def _(): return _video()

# video-off: the shared 45 deg slash has to cross the body's right side in the 2-unit straight between the
# wedge joint (y 14) and the corner arc (y 16); it crosses at y 16.25, 1.59 from the joint. Left as is in
# outline (moving it breaks the pack's off-slash line or the video centring); filled ends both pieces cleanly.
@icon("video-off", C, "camera disabled no video")
def _(): return _video(True) + slash()

@icon("cast", C, "chromecast stream screen mirror")
def _():
    # waves r5.5 / r9.25 (spacing kept 3.75) and dot at 3,19: the dot now keeps 2.1 clear of the inner wave at
    # width 2 (was 0.98, nearly touching); frame ends moved to keep their 3.5 gap to the outer wave.
    fr = "M2 7.25V6.5A2.5 2.5 0 0 1 4.5 4h15A2.5 2.5 0 0 1 22 6.5v11a2.5 2.5 0 0 1-2.5 2.5H14.75"
    return [P(fr).oo, rect(2, 4, 20, 16, 2.5).f.fo, circ(2, 20, 9.25).G.fo,
            arc(2, 20, 5.5, -90, 0), arc(2, 20, 9.25, -90, 0), bigdot(3, 19, 1)]

@icon("airplay", C, "stream screen mirror apple")
def _():
    fr = "M5.5 17H4.5A2.5 2.5 0 0 1 2 14.5v-8A2.5 2.5 0 0 1 4.5 4h15A2.5 2.5 0 0 1 22 6.5v8a2.5 2.5 0 0 1-2.5 2.5h-1"
    return T([P(fr).oo, rect(2, 4, 20, 13, 2.5).f.fo, rpoly([(12, 14), (17, 20.5), (7, 20.5)], [1, 1.25, 1.25]).F], 0, -0.25)

@icon("subtitles", C, "captions cc closed text")
def _():
    return [rect(2, 4.5, 20, 15, 2.5).f, line(6, 12, 8, 12).k, line(11, 12, 18, 12).k,
            line(6, 15.5, 13, 15.5).k, line(16, 15.5, 18, 15.5).k]

@icon("screen-share", C, "share screen present monitor cast")
def _():
    return [screen().f, line(12, 17, 12, 20.5), line(8, 20.5, 16, 20.5),
            line(12, 13.75, 12, 7.25).k, head(-90, 12, 7.25, 3.5 * math.sqrt(2)).k]   # small arrowhead, legs 3.5 x 3.5

# ---------------------------------------------------------------- audio graphs
@icon("audio-lines", C, "equalizer sound bars levels")
def _():
    return [line(x, 12 - h, x, 12 + h) for x, h in ((4, 2.5), (8, 6), (12, 9), (16, 6), (20, 2.5))]

def wave(ext, k=0.4, n=4):
    """Smooth wave through its extremes (horizontal tangent at every peak and trough).
    Each cubic is split in n pieces so the stroke-to-outline step stays accurate."""
    def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    d = "M%g %g" % ext[0]
    for p0, p3 in zip(ext, ext[1:]):
        dx = p3[0] - p0[0]
        seg = [p0, (p0[0] + k * dx, p0[1]), (p3[0] - k * dx, p3[1]), p3]
        for i in range(n, 0, -1):
            t = 1.0 / i
            a, b, c = lerp(seg[0], seg[1], t), lerp(seg[1], seg[2], t), lerp(seg[2], seg[3], t)
            ab, bc = lerp(a, b, t), lerp(b, c, t); m = lerp(ab, bc, t)
            d += "C%.3f %.3f %.3f %.3f %.3f %.3f" % (a + ab + m)
            seg = [m, bc, c, seg[3]]
    return P(d)

@icon("waveform", C, "sound wave audio signal frequency")
def _():
    return [wave([(2.5, 13.5), (5, 10.5), (8.5, 17.5), (12, 6.5), (15.5, 17.5), (19, 10.5), (21.5, 13.5)])]

@icon("list-music", C, "playlist queue songs tracks")
def _():
    # flag lengthened to the music-note slope (dx 3.25, was 2.5: its end sat 2.5 from its own stem); the stem
    # and head moved 0.5 left and the lines 0.25 left so the set stays centred (shift folded into coordinates).
    return [line(2.5, 4.75, 14.5, 4.75), line(2.5, 9.75, 14.5, 9.75), line(2.5, 14.75, 9.5, 14.75),
            rpoly([(18.25, 17.25), (18.25, 3.75), (21.5, 5.1)], 0.75, closed=False), circ(15.75, 17.25, 2.5).f]
