from kit import *
from icons._shared import *
import math
C = "Media"

# ---------------------------------------------------------------- local helpers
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
PLAY = lambda: tri(6.5, 2.5, 21.5, 21.5)

@icon("play", C, "start run media video audio")
def _(): return [PLAY().f]

@icon("pause", C, "hold break media")
def _(): return [rect(5.5, 3.5, 4.5, 17, 1.75).f, rect(14, 3.5, 4.5, 17, 1.75).f]

@icon("stop", C, "halt end media square")
def _(): return [rect(4.5, 4.5, 15, 15, 3.5).f]

@icon("play-circle", C, "start run media video button")
def _(): return [CI().f] + cut_in(tri(9, 6.75, 17.25, 17.25, (1.25, 1.5, 1.25)))

@icon("pause-circle", C, "hold break media button")
def _(): return [CI().f, line(9.5, 8, 9.5, 16).k, line(14.5, 8, 14.5, 16).k]

@icon("stop-circle", C, "halt end media button")
def _(): return [CI().f] + cut_in(rect(8.5, 8.5, 7, 7, 1.75))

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

MIC_CUT = "M8.5 8.5V6a3.5 3.5 0 0 1 7 0v5a3.5 3.5 0 0 1-1.576 2.924"
MIC_CUT_F = "M8.5 8.5V6a3.5 3.5 0 0 1 7 0V15.5Z"

@icon("mic-off", C, "microphone mute silent")
def _(): return [P(MIC_CUT).oo, P(MIC_CUT_F).f.fo] + _mic()[1:] + slash()

# ---------------------------------------------------------------- audio gear
@icon("headphones", C, "audio listen music earphones")
def _():
    return [P("M3.5 14.25V11.75a8.5 8.5 0 0 1 17 0V14.25"),
            rect(3.5, 12.25, 5, 8.5, 2.25).f, rect(15.5, 12.25, 5, 8.5, 2.25).f]

@icon("headset", C, "support call center headphones microphone")
def _():
    return [P("M3.5 12.5V11a8.5 8.5 0 0 1 17 0V12.5"),
            rect(3.5, 10.5, 4.5, 7.5, 2.25).f, rect(16, 10.5, 4.5, 7.5, 2.25).f,
            P("M18.25 18a2.5 2.5 0 0 1-2.5 2.5H13.25"), bigdot(12, 20.5, 1.25)]

@icon("speaker", C, "audio sound device loudspeaker")
def _():
    return [rect(4.5, 2, 15, 20, 3.25).f, circ(12, 14.5, 3.75).k, dot(12, 7.25).k]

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
    return [CI().oo, bigdot(12, 12, 5).oo, CI().f.fo, circ(12, 12, 7.25).k.fo]

RADIO_ANT = (9.5, 17.5)

@icon("radio", C, "fm am tuner broadcast receiver")
def _():
    return [line(RADIO_ANT[0], 7, RADIO_ANT[1], 3), rect(2, 7, 20, 14, 3.25).f, circ(8, 14, 3).k,
            line(14, 12, 19, 12).k, line(14, 16, 19, 16).k]

@icon("podcast", C, "broadcast show audio episode")
def _():
    return [rect(9.5, 5.5, 5, 9.5, 2.5).f, arc(12, 10.25, 8, 135, 405),
            line(12, 18, 12, 21.5), line(9, 21.5, 15, 21.5)]

@icon("live", C, "broadcast streaming on air signal")
def _():
    return [rect(2, 4.5, 20, 15, 3.25).f, circ(12, 12, 2).k, circ(12, 12, 2).h.fo,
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
    out += [rect(9.25, 5, 5.5, 5.5, 1.25).h.fo, rect(9.25, 13.5, 5.5, 5.5, 1.25).h.fo]
    for y in (7, 12, 17):
        out += [dot(5.5, y).k.fo, dot(18.5, y).k.fo]
    return out

@icon("clapperboard", C, "movie film scene director action")
def _():
    piv = dict(rot=-10, cx=3, cy=9.25)
    arm = T(rect(3, 5.25, 18, 4.0, 1.5), **piv)
    ux, uy = -1.75 / math.hypot(1.75, 4.0), 4.0 / math.hypot(1.75, 4.0); et, eb = 1.6 / uy, 1.2 / uy
    out = [rect(3, 12.25, 18, 8.75, 3.0).f, arm.F]
    for xt in (8.5, 13.25, 17.75):
        out += [T(line(xt, 5.25, xt - 1.75, 9.25), **piv).k.oo,
                T(line(xt - ux * et, 5.25 - uy * et, xt - 1.75 + ux * eb, 9.25 + uy * eb), **piv).k.R.fo]
    return out

@icon("tv", C, "television screen watch")
def _(): return [pl(7.5, 2.5, 12, 7, 16.5, 2.5), rect(2, 7, 20, 14.5, 3.25).f]

# ---------------------------------------------------------------- camera
def cam_body(br=3.25):
    return rpoly([(2, 6.5), (7.5, 6.5), (9, 3.5), (15, 3.5), (16.5, 6.5), (22, 6.5), (22, 20.5), (2, 20.5)],
                 [3.0, 1.25, 1.25, 1.25, 1.25, 3.0, br, 3.25]).f

@icon("camera", C, "photo picture snapshot")
def _(): return [cam_body(), circ(12, 13.5, 3.75).k]

@icon("camera-off", C, "photo disabled no camera")
def _():
    lens_o = circ(12, 13.5, 3.75).oo
    lens_o.omin = 1.0
    lens = circ(12, 13.5, 3.75)
    return [cam_body().oo, cam_body(0).fo, lens_o, T(lens).h.fo, T(lens).k.fo,
            line(3, 3, 23, 23).G.R.fo, line(3, 3, 21, 21).O]

@icon("camera-flip", C, "switch rotate selfie front back")
def _():
    r = 4.15; cy = 13.5
    top_a = arc(12, cy, r, 215, 355)
    bot_a = arc(12, cy, r, 35, 175)
    x1, y1 = 12 + r * math.cos(math.radians(355)), cy + r * math.sin(math.radians(355))
    x2, y2 = 12 + r * math.cos(math.radians(175)), cy + r * math.sin(math.radians(175))
    return [cam_body(), top_a.k, head(85, x1, y1, 1.75).k, bot_a.k, head(-95, x2, y2, 1.75).k]

# ---------------------------------------------------------------- images
# Sheet 2 direction: squircle frame, friendly upper-left sun, smooth r=2.0 rolling hill
def _image(mount=((3, 18.0), (15.0, 11.25), (21, 16.25)), sun=(8.75, 8.75, 1.75), right=20.9):
    m = rpoly(list(mount), 2.0, closed=False)
    fm = list(mount)
    def inset(p, q, d=2.2):
        L = math.hypot(q[0] - p[0], q[1] - p[1]); return (p[0] + (q[0] - p[0]) * d / L, p[1] + (q[1] - p[1]) * d / L)
    fm[0] = inset(fm[0], fm[1], 2.2)
    if fm[-1][0] >= right: fm[-1] = inset(fm[-1], fm[-2], 2.2)
    s = circ(*sun)
    return [m.oo, rpoly(fm, 2.0, closed=False).k.fo, s.oo, T(s).h.fo]

@icon("image", C, "photo picture gallery landscape")
def _(): return [SQ().f] + _image()

@icon("images", C, "photos pictures gallery album")
def _():
    return stack_wrap_ll(7.5, 3, 21.5, 16, r=3.0, dx=5.0, dy=5.0) + [
        rect(7.5, 3, 14, 13, 3.0).F] + \
        _image([(7.5, 13.0), (17.25, 10.0), (21.5, 13.0)], (11.75, 7.25, 1.15), 21.4)

@icon("image-plus", C, "add photo picture upload")
def _():
    fr = "M21 12.5V7A4 4 0 0 0 17 3H7A4 4 0 0 0 3 7v10a4 4 0 0 0 4 4h5.5"
    return [P(fr).oo, SQ().f.fo, badge_clear()] + _image([(3, 17.5), (9.5, 12.5), (13.0, 15.5)], (8.75, 8.5, 1.65), 25) + b_plus()

@icon("aperture", C, "camera lens shutter iris photography")
def _():
    ri, R = 8 / math.sqrt(3), 10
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
        ei = (a[0] + dx * t * (L - 2.85) / L, a[1] + dy * t * (L - 2.85) / L)
        out += [line(a[0], a[1], e[0], e[1]).oo, line(a[0], a[1], ei[0], ei[1]).k.R.fo]
    return out

def _corner(x, y, sx, sy, L=5, r=2.75):
    return rpoly([(x, y + sy * L), (x, y), (x + sx * L, y)], r, closed=False)

@icon("focus", C, "autofocus target frame camera")
def _():
    return [_corner(3, 3, 1, 1), _corner(21, 3, -1, 1), _corner(3, 21, 1, -1), _corner(21, 21, -1, -1),
            circ(12, 12, 3.5).f]

# ---------------------------------------------------------------- video
def _video(off=False):
    wedge = [(16, 10), (21.5, 6.75), (21.5, 17.25), (16, 14)]
    body = [rect(2, 5.5, 14, 13, 3.25).f]
    fw = rpoly(wedge, [0.5, 1.5, 1.5, 0.5]).f.fo
    if off:
        body = [body[0].oo, rpoly([(2, 5.5), (16, 5.5), (16, 18.5), (2, 18.5)], [3.25, 3.25, 0, 3.25]).f.fo]
        fw = rpoly([(16, 10), (21.5, 6.75), (21.5, 21.5), (16, 16)], [0.5, 1.5, 0, 0]).f.fo
    return T(body + [rpoly(wedge, [0, 1.5, 1.5, 0], closed=False).oo, fw], 0.25, 0)

@icon("video", C, "camera record movie film")
def _(): return _video()

@icon("video-off", C, "camera disabled no video")
def _(): return _video(True) + slash()

@icon("cast", C, "chromecast stream screen mirror")
def _():
    fr = "M2 7.25A3.25 3.25 0 0 1 5.25 4h13.5A3.25 3.25 0 0 1 22 7.25v9.5A3.25 3.25 0 0 1 18.75 20H14.75"
    return [P(fr).oo, rect(2, 4, 20, 16, 3.25).f.fo, circ(2, 20, 9.25).G.fo,
            arc(2, 20, 5.5, -90, 0), arc(2, 20, 9.25, -90, 0), bigdot(3, 19, 1)]

@icon("airplay", C, "stream screen mirror apple")
def _():
    fr = "M5.25 17A3.25 3.25 0 0 1 2 13.75v-6.5A3.25 3.25 0 0 1 5.25 4h13.5A3.25 3.25 0 0 1 22 7.25v6.5A3.25 3.25 0 0 1 18.75 17"
    return T([P(fr).oo, rect(2, 4, 20, 13, 3.25).f.fo, rpoly([(12, 14), (17, 20.5), (7, 20.5)], [1, 1.25, 1.25]).F], 0, -0.25)

@icon("subtitles", C, "captions cc closed text")
def _():
    return [rect(2, 4.5, 20, 15, 3.25).f, line(6, 12, 8, 12).k, line(11, 12, 18, 12).k,
            line(6, 15.5, 13, 15.5).k, line(16, 15.5, 18, 15.5).k]

@icon("screen-share", C, "share screen present monitor cast")
def _():
    return [screen().f, line(12, 17, 12, 20.5), line(8, 20.5, 16, 20.5),
            line(12, 14, 12, 6.75).k, head(-90, 12, 6.75, 4.25 * math.sqrt(2)).k.R]

# ---------------------------------------------------------------- audio graphs
@icon("audio-lines", C, "equalizer sound bars levels")
def _():
    return [line(x, 12 - h, x, 12 + h) for x, h in ((4, 2.5), (8, 6), (12, 9), (16, 6), (20, 2.5))]

def wave(ext, k=0.4, n=4):
    """Smooth wave through its extremes (horizontal tangent at every peak and trough)."""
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
    return [line(2.5, 4.75, 14.5, 4.75), line(2.5, 9.75, 14.5, 9.75), line(2.5, 14.75, 9.5, 14.75),
            rpoly([(18.25, 17.25), (18.25, 3.75), (21.5, 5.1)], 0.75, closed=False), circ(15.75, 17.25, 2.5).f]
