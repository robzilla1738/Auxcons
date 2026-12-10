from kit import *
from icons._shared import *
import math
C = "Devices & Data"

# ---------------------------------------------------------------- local helpers
def solid(el):
    """Shape drawn solid in BOTH styles (outline renders fill + stroke)."""
    el = el.f
    el._svg = '<path d="%s" fill="currentColor"/>' % el.d
    return el

def bigdot(x, y, r=1.0):
    e = circ(x, y, r).f
    e._svg = '<circle cx="%s" cy="%s" r="%s" fill="currentColor"/>' % tuple("%g" % v for v in (x, y, r))
    return e

def sym(els):
    """Elements plus their mirror about x=12."""
    return list(els) + flipx(list(els))

# ---------------------------------------------------------------- devices
@icon("monitor", C, "screen display desktop computer")
def _():
    return [screen(2, 3.5, 20, 13.5).f, line(12, 17, 12, 21), line(7.5, 21, 16.5, 21)]

@icon("laptop", C, "notebook computer macbook")
def _():
    return [rect(4, 4.5, 16, 11, 2.5).f, line(2, 19.5, 22, 19.5)]

@icon("smartphone", C, "mobile phone cell iphone android")
def _():
    return [rect(5.5, 2, 13, 20, 2.5).f, line(10.5, 18.5, 13.5, 18.5).k]

@icon("tablet", C, "ipad device")
def _():
    return [rect(4, 2, 16, 20, 2.5).f, dot(12, 18.5).k]

@icon("smartwatch", C, "watch wearable fitness")
def _():
    top = [(8.75, 6), (9.25, 2.5), (14.75, 2.5), (15.25, 6)]
    out = []
    for pts in (top, [(x, 24 - y) for x, y in top]):
        out += [rpoly(pts, 1, closed=False).oo, rpoly(pts, [0, 1, 1, 0]).f.fo]
    return out + [rect(5.5, 6, 13, 12, 3.5).F, pl(12, 9.25, 12, 12, 14, 13.25).k]

@icon("keyboard", C, "typing keys input")
def _():
    out = [rect(2, 4.5, 20, 15, 2.5).f]
    out += [dot(x, 8.5).k for x in (6, 10, 14, 18)]
    out += [dot(x, 12.25).k for x in (8, 12, 16)]
    return out + [line(8, 16, 16, 16).k]

@icon("mouse", C, "computer mouse click")
def _():
    return [rect(6, 2.5, 12, 19, 6).f, line(12, 6.5, 12, 9.5).k]

@icon("printer", C, "print paper output")
def _():
    bo = "M6.5 17.5H5A2.5 2.5 0 0 1 2.5 15v-4.5A2.5 2.5 0 0 1 5 8h14a2.5 2.5 0 0 1 2.5 2.5V15a2.5 2.5 0 0 1-2.5 2.5h-1.5"
    tray = "M6.5 8V4.5a2 2 0 0 1 2-2h7a2 2 0 0 1 2 2V8"
    return [P(tray).oo, P(tray + "Z").f.fo, P(bo).oo, rect(2.5, 8, 19, 9.5, 2.5).f.fo,
            rect(6.5, 13.5, 11, 8, 1.5).F]

@icon("server", C, "rack hosting backend")
def _():
    out = []
    for y in (2.5, 13.5):
        out += [rect(2.5, y, 19, 8, 2.5).f, line(6.5, y + 4, 10, y + 4).k, dot(17.5, y + 4).k]
    return out

@icon("database", C, "storage db sql data")
def _():
    sides = "M3.5 5.5v12.5a8.5 3 0 0 0 17 0V5.5"
    return [ell(12, 5.5, 8.5, 3).oo, P(sides).oo, P("M3.5 11.75a8.5 3 0 0 0 17 0").oo,
            P("M3.5 5.5a8.5 3 0 0 1 17 0v12.5a8.5 3 0 0 1-17 0Z").f.fo,
            # round 4: filled bands follow the same ellipses but stop 1.5 inside the sides
            # (the old tangent run-outs left needle wedges at the side edges)
            P("M5 7.2018A8.5 3 0 0 0 19 7.2018").k.fo, P("M5 13.4518A8.5 3 0 0 0 19 13.4518").k.fo]

@icon("hard-drive", C, "disk storage hdd drive")
def _():
    return [rpoly([(6.25, 4), (17.75, 4), (21.5, 12.5), (21.5, 20), (2.5, 20), (2.5, 12.5)],
                  [2, 2, 1.5, 2.5, 2.5, 1.5]).f,
            line(2.534, 12.5, 21.466, 12.5).oo,  # ends on the rounded side corners (round 4)
            line(1, 12.5, 23, 12.5).k.fo,
            line(6.5, 16.25, 10, 16.25).k, dot(17.5, 16.25).k]

@icon("cpu", C, "processor chip microchip hardware")
def _():
    out = [rect(5, 5, 14, 14, 2).f, rect(9, 9, 6, 6, 1).k]
    for v in (9, 12, 15):
        out += [line(v, 2, v, 5), line(v, 19, v, 22), line(2, v, 5, v), line(19, v, 22, v)]
    return out

@icon("usb", C, "connector port universal serial bus")
def _():
    # Clean straight vertical entry into EXACT bottom-center of both circle (left) and square (right)
    return [line(12, 5.75, 12, 18), rpoly([(12, 2.25), (14.25, 5.75), (9.75, 5.75)], 0.5).f,
            rpoly([(12, 16.5), (5.75, 13.0), (5.75, 10.25)], 1.25, closed=False), circ(5.75, 8.25, 2.0).f,
            rpoly([(12, 14.25), (18.25, 11.25), (18.25, 9.0)], 1.25, closed=False), rect(16.5, 5.5, 3.5, 3.5, 0.75).f,
            bigdot(12, 19.75, 1.75)]

# ---------------------------------------------------------------- battery family
BAT_X, BAT_Y, BAT_W, BAT_H = 2, 6, 17, 12
def _battery_shell():
    return [rect(BAT_X, BAT_Y, BAT_W, BAT_H, 2.5).f, line(22, 10, 22, 14)]

@icon("battery", C, "power empty charge")
def _():
    return _battery_shell() + [rect(BAT_X + 1.5, BAT_Y + 1.5, BAT_W - 3, BAT_H - 3, 1).h.fo]

@icon("battery-low", C, "power empty warning charge")
def _():
    return _battery_shell() + [rect(BAT_X + 1.5, BAT_Y + 1.5, BAT_W - 3, BAT_H - 3, 1).h.fo,
                               solid(rect(5.5, 9.75, 2, 4.5, 0.75))]

@icon("battery-full", C, "power charged full")
def _():
    return _battery_shell() + [solid(rect(5.5, 9.5, 10, 5, 0.75)).oo]

@icon("battery-charging", C, "power charge plugged bolt")
def _():
    bolt = pl(11.5, 9, 8.25, 12, 12.75, 12, 9.5, 15)
    return _battery_shell() + [bolt.k]

@icon("plug", C, "power socket electric connector")
def _():
    return [line(9, 2.5, 9, 6.5), line(15, 2.5, 15, 6.5),
            P("M7 6.5h10a1 1 0 0 1 1 1V10a6 6 0 0 1-12 0V7.5a1 1 0 0 1 1-1Z").f, line(12, 16, 12, 21.5)]

# ---------------------------------------------------------------- wireless
WIFI_C = (12, 19.25)
def _wifi():
    """Three uniformly spaced concentric arcs (4.5 step) around the centered signal dot."""
    cx, cy = WIFI_C
    return [arc(cx, cy, r, 225, 315) for r in (4.5, 9.0, 13.5)] + [bigdot(cx, cy, 1)]

@icon("wifi", C, "wireless internet network signal")
def _(): return _wifi()

@icon("wifi-off", C, "wireless disconnected offline no network")
def _():
    # Keep ALL 3 uniformly spaced arcs matching `wifi`; trim inner arc cleanly clear of slash (0 near-short)
    cx, cy = WIFI_C
    outer = [arc(cx, cy, r, 225, 315) for r in (9.0, 13.5)]
    for e in outer: e.omin = 1.5
    inner = arc(cx, cy, 4.5, 225, 260)
    return [inner] + outer + [bigdot(cx, cy, 1), line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O]

@icon("bluetooth", C, "wireless pairing connect")
def _():
    return [pl(7, 7.5, 17, 16.5, 12, 21.5, 12, 2.5, 17, 7.5, 7, 16.5)]

@icon("signal", C, "cellular bars reception strength")
def _():
    return [line(4.5, 20, 4.5, 16), line(9.5, 20, 9.5, 12), line(14.5, 20, 14.5, 8), line(19.5, 20, 19.5, 4)]

@icon("antenna", C, "radio tower broadcast transmitter")
def _():
    return [circ(12, 9, 2).f, P("M8.5 21.5 12 11l3.5 10.5"), line(9.75, 17.75, 14.25, 17.75),
            arc(12, 9, 5.5, 140, 220), arc(12, 9, 5.5, -40, 40),
            arc(12, 9, 9.5, 145, 215), arc(12, 9, 9.5, -35, 35)]

@icon("router", C, "modem wifi network box")
def _():
    return [rect(2.5, 13, 19, 7.5, 2.5).f, dot(6.5, 16.75).k, dot(10.5, 16.75).k, line(14.5, 16.75, 17.5, 16.75).k,
            arc(12, 11.5, 4, 225, 315), arc(12, 11.5, 8, 225, 315)]

@icon("gamepad", C, "controller game console joystick play")
def _():
    # round 4: control points set on the straight segments' lines, so every curve meets them tangentially
    body = ("M7.5 6H16.5C19.5 6 21.404 7.7 21.6 10.5L21.95 15.5C22.097 17.6 20.9 19 19.3 19C18.1 19 17.23 18.28 16.6 17.2"
            "L15.9 16H8.1L7.4 17.2C6.77 18.28 5.9 19 4.7 19C3.1 19 1.903 17.6 2.05 15.5L2.4 10.5C2.596 7.7 4.5 6 7.5 6Z")
    return T([P(body).f, line(7.5, 9, 7.5, 13).k, line(5.5, 11, 9.5, 11).k, dot(15.25, 12.25).k, dot(17.75, 9.75).k], 0, -0.5)

# ---------------------------------------------------------------- cloud family
@icon("cloud", C, "weather storage sky")
def _(): return cloud()

@icon("cloud-upload", C, "backup sync upload storage")
def _(): return cloud() + [line(12, 16, 12, 9.5).k, head(-90, 12, 9.5, 3).k]

@icon("cloud-download", C, "sync download storage")
def _(): return cloud() + [line(12, 9.5, 12, 16).k, head(90, 12, 16, 3).k]

@icon("cloud-off", C, "offline disconnected sync")
def _(): return cloud() + [line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O]

# ---------------------------------------------------------------- code
@icon("terminal", C, "console command line shell prompt")
def _():
    return [screen(2, 4, 20, 16).f, pl(6.5, 9, 9.5, 12, 6.5, 15).k, line(12, 15, 17.5, 15).k]

@icon("code", C, "source programming html brackets")
def _():
    return [pl(8.5, 6, 2.5, 12, 8.5, 18), pl(15.5, 6, 21.5, 12, 15.5, 18)]

@icon("braces", C, "curly brackets json object code")
def _():
    b = P("M8.5 3.5H8a2.5 2.5 0 0 0-2.5 2.5v3.5A2.5 2.5 0 0 1 3 12a2.5 2.5 0 0 1 2.5 2.5V18A2.5 2.5 0 0 0 8 20.5h.5")
    return [b, flipx(b)]

# ---------------------------------------------------------------- git family
GR = 3
def node(x, y): return circ(x, y, GR).f

@icon("git-branch", C, "version control fork branch")
def _():
    return [node(6, 5.5), node(6, 18.5), node(18, 5.5), line(6, 8.5, 6, 15.5),
            P("M18 8.5v1a9 9 0 0 1-9 9")]

@icon("git-commit", C, "version control commit node")
def _():
    return [node(12, 12), line(2.5, 12, 9, 12), line(15, 12, 21.5, 12)]

@icon("git-merge", C, "version control merge join")
def _():
    # round 5: the branch leaves the top node radially at 3 o'clock (9,5.5), sweeps a quarter circle r9
    # (git-branch's own curve, turned over) and runs 1 straight, tangent, into the bottom-right node at
    # 12 o'clock (18,15.5). The old curve left the node at 4-5 o'clock beside the stem (cramped wedge).
    return [node(6, 5.5), node(6, 18.5), node(18, 18.5), line(6, 8.5, 6, 15.5),
            P("M9 5.5a9 9 0 0 1 9 9v1")]

@icon("git-pull-request", C, "version control pr review merge request")
def _():
    return [node(6, 5.5), node(6, 18.5), node(18, 18.5), line(6, 8.5, 6, 15.5),
            P("M18 15.5V9.5a4 4 0 0 0-4-4H12"), head(180, 12, 5.5, 3)]

@icon("bug", C, "error debug issue insect")
def _():
    hd = "M8.75 10.5a3.25 3.25 0 0 1 6.5 0"
    bd = "M7 12a1.5 1.5 0 0 1 1.5-1.5h7A1.5 1.5 0 0 1 17 12v4a5 5 0 0 1-10 0Z"
    out = [P(hd).oo, P(hd + "Z").f.fo, P(bd).f, line(6.75, 10.5, 17.25, 10.5).k.fo, line(12, 13.5, 12, 18).k]
    # round 4: lower legs and antennae start exactly on the body / dome curves; centre seam 3 clear of the bottom
    legs = [line(7, 15.5, 3, 15.5), line(7, 12.5, 3.5, 10), line(7.621, 18.414, 4, 21), line(10.01, 7.93, 8.5, 3.5)]
    return out + sym(legs)

# ---------------------------------------------------------------- codes
@icon("qr-code", C, "scan code matrix")
def _():
    # Crisp orthogonal QR matrix: 3 balanced 7.5x7.5 finder squares (hollow + center dot in outline;
    # solid with knocked-out square core in filled) + authentic asymmetric QR modules cleanly spaced at w=2
    out = []
    for x, y in ((2.5, 2.5), (14, 2.5), (2.5, 14)):
        out += [rect(x, y, 7.5, 7.5, 1.5).f,
                dot(x + 3.75, y + 3.75).oo,
                rect(x + 2.25, y + 2.25, 3.0, 3.0, 0.6).h.fo]
    out += [solid(rect(14.5, 14.5, 1.5, 6.25, 0.5)),
            solid(rect(19.25, 14.5, 1.5, 1.5, 0.5)),
            solid(rect(19.25, 19.25, 1.5, 1.5, 0.5))]
    return out

@icon("barcode", C, "scan product sku")
def _():
    return [line(3, 5, 3, 19), solid(rect(6, 5, 1.5, 14, 0.5)), line(10.5, 5, 10.5, 19),
            line(13.5, 5, 13.5, 19), solid(rect(16.5, 5, 1.5, 14, 0.5)), line(21, 5, 21, 19)]

@icon("webhook", C, "api integration hook callback")
def _():
    # three nodes on curved arms that swirl out of one hub (rotationally symmetric)
    arm = [P("M12 13.25Q14.5 10.75 12 8.5"), circ(12, 5.75, 2.75).f]
    out = []
    for r in (0, 120, 240):
        out += T(arm, rot=r, cx=12, cy=13.25)
    return T(out[0::2] + out[1::2], 0, 0.6)

@icon("binary", C, "bits code zero one data")
def _():
    one = lambda x, y: rpoly([(x - 2.25, y + 2), (x, y), (x, y + 7.5)], 0.5, closed=False)
    zero = lambda x, y: rect(x - 2.5, y, 5, 7.5, 2.5)
    return [one(8, 3), zero(16.5, 3), zero(7.5, 13.5), one(17, 13.5)]

# ---------------------------------------------------------------- charts
def axes():
    return rpoly([(3, 3), (3, 21), (21, 21)], 2.5, closed=False)

def vbar(x, y0, y1):
    """Bar: stroke in outline, wider solid bar in filled."""
    return [line(x, y0, x, y1).oo, rect(x - 0.75, min(y0, y1), 1.5, abs(y1 - y0), 0.75).f.fo]

def hbar(y, x0, x1):
    return [line(x0, y, x1, y).oo, rect(min(x0, x1), y - 0.75, abs(x1 - x0), 1.5, 0.75).f.fo]

@icon("bar-chart", C, "graph statistics analytics columns")
def _(): return [axes()] + vbar(7, 17, 11.5) + vbar(12, 17, 5.5) + vbar(17, 17, 9.5)

@icon("bar-chart-horizontal", C, "graph statistics analytics rows")
def _(): return [axes()] + hbar(7, 7, 13.5) + hbar(12, 7, 19) + hbar(17, 7, 11)

@icon("line-chart", C, "graph trend statistics analytics")
def _(): return [axes(), rpoly([(7, 16), (11, 10.5), (14.5, 13.5), (20, 6.5)], 1, closed=False)]

@icon("area-chart", C, "graph trend statistics analytics")
def _():
    return [axes(), rpoly([(7, 17), (7, 13), (11, 8.5), (14.5, 12), (20, 6.5), (20, 17)], [1, 1, 1, 1, 1, 1]).f]

@icon("scatter-chart", C, "graph plot points statistics")
def _():
    return [axes()] + [bigdot(x, y) for x, y in ((8, 16), (10.5, 10.5), (14.5, 14), (17.5, 7), (19.5, 12.5))]

@icon("pie-chart", C, "graph share proportion statistics")
def _():
    return [P("M11 4A9 9 0 1 0 20 13H11Z").f, P("M14 2A8 8 0 0 1 22 10H14Z").f]

@icon("activity", C, "pulse heartbeat health monitor")
def _(): return [pl(2, 12, 7, 12, 9.5, 5, 14.5, 19, 17, 12, 22, 12)]

@icon("gauge", C, "speedometer meter performance dashboard")
def _():
    # Bold open-bottom speedometer arc + dynamic needle meeting hub rim cleanly; filled = solid gauge dome
    cx, cy, r = 12, 13.5, 9.5
    dome = P("M4.22 18.95A9.5 9.5 0 1 1 19.78 18.95Q19.1 19.75 18.0 19.75H6.0Q4.9 19.75 4.22 18.95Z")
    # Outline needle starts right on hub outer rim (12 + 1.85/sqrt(2), 14.5 - 1.85/sqrt(2)) -> 0 near-short
    nx, ny = 12 + 1.85 / math.sqrt(2), 14.5 - 1.85 / math.sqrt(2)
    return [arc(cx, cy, r, 145, 395).oo,
            line(nx, ny, 16.5, 10.0).oo, circ(12, 14.5, 1.85).f.oo,
            dome.f.fo, line(12, 14.5, 16.75, 9.75).k.fo, circ(12, 14.5, 2.0).h.fo,
            arc(cx, cy, 6.0, 175, 365).k.fo]

@icon("table", C, "spreadsheet grid data rows columns")
def _():
    # outline: header row + 2x3 cells; filled: the same grid cut right through the solid body
    out = [rect(3, 3, 18, 18, 3).f]
    for l in (line(3, 9, 21, 9), line(3, 15, 21, 15), line(9, 9, 9, 21), line(15, 9, 15, 21)):
        out.append(l.oo)
    out += [line(1, 9, 23, 9).k.fo, line(1, 15, 23, 15).k.fo, line(9, 9, 9, 23).k.fo, line(15, 9, 15, 23).k.fo]
    return out

@icon("candlestick", C, "chart trading stocks finance ohlc")
def _():
    return [line(7.5, 3, 7.5, 7), rect(5, 7, 5, 9, 1.5).f, line(7.5, 16, 7.5, 20.5),
            line(16.5, 3.5, 16.5, 8.5), rect(14, 8.5, 5, 6.5, 1.5).f, line(16.5, 15, 16.5, 21)]

@icon("presentation", C, "slides board chart meeting")
def _():
    return T([rect(3, 4, 18, 12, 2.5).f, pl(7, 12.5, 10, 9.5, 12.5, 11.5, 17, 7.5).k,
              pl(8, 21.5, 12, 16, 16, 21.5)], 0, -0.5)

@icon("kanban", C, "board columns tasks project")
def _():
    return [rect(3, 3, 18, 18, 3).f, line(8, 7.5, 8, 16.5).k, line(12, 7.5, 12, 12).k, line(16, 7.5, 16, 14.5).k]

@icon("funnel", C, "conversion pipeline chart sales")
def _():
    # three equal 5.5 bands: 3.75 / 9.25 / 14.75 / 20.25
    def xl(y): return 2.5 + 6.5 * (y - 3.75) / 16.5
    def xr(y): return 21.5 - 6.5 * (y - 3.75) / 16.5
    return [rpoly([(2.5, 3.75), (21.5, 3.75), (15, 20.25), (9, 20.25)], [2, 2, 1.5, 1.5]).f,
            line(xl(9.25), 9.25, xr(9.25), 9.25).oo, line(1, 9.25, 23, 9.25).k.fo,
            line(xl(14.75), 14.75, xr(14.75), 14.75).oo, line(1, 14.75, 23, 14.75).k.fo]

@icon("monitor-smartphone", C, "devices responsive desktop mobile")
def _():
    # monitor 16x11.5 (monitor ratio), stand centred under it; phone 6x13 in front, 3 clear of base
    mo = "M13 14.5H4.5A2.5 2.5 0 0 1 2 12V5.5A2.5 2.5 0 0 1 4.5 3h11A2.5 2.5 0 0 1 18 5.5"
    return [P(mo).oo, rect(2, 3, 16, 11.5, 2.5).f.fo, line(10, 14.5, 10, 18.5), line(7, 18.5, 13, 18.5),
            rect(16, 8.5, 6, 13, 1.5).F, line(18.75, 18.5, 19.25, 18.5).k]

@icon("sd-card", C, "memory card storage")
def _():
    return [rpoly([(4.5, 2), (14.5, 2), (19.5, 7), (19.5, 22), (4.5, 22)], [2.5, 1.5, 1.5, 2.5, 2.5]).f,
            line(8, 6, 8, 9).k, line(11, 6, 11, 9).k, line(14, 6, 14, 9).k]

CURSOR = [(4.5, 2.5), (20.25, 12.25), (13.25, 13.75), (9.5, 21.5)]

@icon("mouse-pointer", C, "cursor arrow select click")
def _(): return [rpoly(CURSOR, [1.0, 1.0, 0.85, 1.0]).f]

@icon("cursor-click", C, "click pointer tap select")
def _():
    # rays (orthogonal 4..6.5, diagonal 3..4.5 per axis) around Q; small cursor tip just below-right of Q
    qx, qy = 10.25, 9.25
    cur = T(rpoly(CURSOR, [1.2, 1.2, 1.0, 1.2]).f, qx + 0.5 - 4.5, qy + 0.5 - 2.5, 0.64, cx=4.5, cy=2.5)
    return [cur, line(qx, qy - 6.5, qx, qy - 4), line(qx - 6.5, qy, qx - 4, qy),
            line(qx - 4.5, qy - 4.5, qx - 3, qy - 3), line(qx + 4.5, qy - 4.5, qx + 3, qy - 3),
            line(qx - 4.5, qy + 4.5, qx - 3, qy + 3)]

@icon("satellite", C, "orbit space signal gps")
def _():
    # body on the -45 deg axis, two-cell solar panels either side, signal arcs toward the lower right
    out = [rect(9, 9, 6, 6, 1.5).f]
    for s in (1, -1):
        x0, x1 = sorted((12 + 5.25 * s, 12 + 9.75 * s))
            # round 4: the panel divider runs along the arm axis (cells 3.25 deep; the old cross
        # divider left 2.25-wide cells); filled shows it as a slot stopping 1.25 inside the panel
        out += [line(12 + 3 * s, 12, 12 + 5.25 * s, 12), rect(x0, 8.75, x1 - x0, 6.5, 1.25).f,
                line(x0, 12, x1, 12).oo, line(x0 + 1.25, 12, x1 - 1.25, 12).k.fo]
    return T(out, -0.5, -0.5, rot=-45) + [arc(11.5, 11.5, 7, 25, 65), arc(11.5, 11.5, 10.25, 30, 60)]

@icon("bot", C, "robot ai assistant automation")
def _():
    return [rect(5, 8, 14, 12.5, 3).f, line(12, 8, 12, 4.5), bigdot(12, 3.75, 0.75),
            line(2, 12.5, 2, 16), line(22, 12.5, 22, 16),
            dot(9, 12.75).k, dot(15, 12.75).k, line(10.25, 16.5, 13.75, 16.5).k]
