from kit import *
from icons._shared import *
import math
C = "Files & Editing"

# ---------------------------------------------------------------- local helpers
def solid_dot(x, y, r=1.25):
    """Round paint dot: solid in outline, knocked out of the body in filled."""
    e = circ(x, y, r).oo
    e._svg = '<circle cx="%g" cy="%g" r="%g" fill="currentColor" stroke="none"/>' % (x, y, r + 0.5)
    return [e, circ(x, y, r + 0.5).h.fo]

def ko_disc(x, y, r):
    """Ring in outline, solid knock-out disc in filled."""
    return [circ(x, y, r).oo, circ(x, y, r).k.fo, circ(x, y, r).h.fo]

def F(*marks):
    """Document + marks knocked out of the body in the filled style."""
    return doc() + [m.k for m in marks]

def ko(el):
    """Outline: stroke. Filled: the whole shape (area + stroke) punched out of the body."""
    return [el.oo, T(el).k.fo, T(el).h.fo]

def D(*marks):
    return folder() + [m.k for m in marks]

def fine(el, n=3):
    """Same path with every cubic split in n pieces, so the stroke-to-outline step of the
    filled style follows tight curves accurately. Keeps the element's role."""
    def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    out = []; cur = None
    for c, a in parse_d(el.d):
        if c == "C":
            seg = [cur, a[0:2], a[2:4], a[4:6]]
            for i in range(n, 0, -1):
                t = 1.0 / i
                p, q, r = lerp(seg[0], seg[1], t), lerp(seg[1], seg[2], t), lerp(seg[2], seg[3], t)
                pq, qr = lerp(p, q, t), lerp(q, r, t); m = lerp(pq, qr, t)
                out.append("C%.3f %.3f %.3f %.3f %.3f %.3f" % (p + pq + m))
                seg = [m, qr, r, seg[3]]
            cur = a[4:6]
        elif c == "Z": out.append("Z")
        elif c == "A": out.append("A%g %g %g %d %d %.3f %.3f" % a); cur = a[5:7]
        else: out.append("%s%.3f %.3f" % (c, a[0], a[1])); cur = a
    e = P("".join(out)); e.role = el.role; e.only = el.only
    return e

MX, MY = 12, 14.5
FX, FY = 12, 13.5

# ---------------------------------------------------------------- files
@icon("file", C, "document page blank new")
def _(): return doc()

@icon("file-text", C, "document page text lines notes")
def _(): return F(line(8, 10.5, 12, 10.5), line(8, 14.5, 16, 14.5), line(8, 18.5, 16, 18.5))

@icon("file-plus", C, "document new add create")
def _(): return F(line(MX, MY - 3, MX, MY + 3), line(MX - 3, MY, MX + 3, MY))

@icon("file-minus", C, "document remove delete subtract")
def _(): return F(line(MX - 3, MY, MX + 3, MY))

@icon("file-check", C, "document done approved verified")
def _(): return F(pl(8.75, 14.5, 11, 16.75, 15.25, 12.5))

@icon("file-x", C, "document delete remove error")
def _(): return F(line(9.25, 11.75, 14.75, 17.25), line(14.75, 11.75, 9.25, 17.25))

@icon("file-search", C, "document find lookup magnifier")
def _():
    e = 11.25 + 2.75 / math.sqrt(2), 13.75 + 2.75 / math.sqrt(2)
    return F(circ(11.25, 13.75, 2.75), line(e[0], e[1], 15.5, 18))

@icon("file-code", C, "document source script developer")
def _(): return F(pl(10.5, 12, 8, 14.5, 10.5, 17), pl(13.5, 12, 16, 14.5, 13.5, 17))

@icon("file-image", C, "document picture photo")
def _():
    return doc() + [rpoly([(8, 18.25), (14.25, 14.75), (16, 17.0)], 1.25, closed=False).k] + \
        ko(circ(9.5, 12.0, 1.25))

@icon("file-audio", C, "document music sound song")
def _():
    return doc() + [rpoly([(12.5, 16.25), (12.5, 10.75), (15.5, 12.25)], 0.75, closed=False).k] + ko(circ(10.5, 16.25, 2))

@icon("file-video", C, "document movie film play")
def _(): return doc() + ko(rpoly([(10.25, 11.25), (15.5, 14.5), (10.25, 17.75)], 1))

@icon("file-archive", C, "document zip compressed")
def _():
    return F(line(8.5, 5, 9.75, 5), line(9.75, 8, 11, 8), line(8.5, 11, 9.75, 11),
             rect(7.75, 14, 4, 5, 1.5))

@icon("file-spreadsheet", C, "document table sheet excel csv")
def _(): return F(rect(8, 11, 8, 7, 1.25), line(8, 14.5, 16, 14.5), line(12, 11, 12, 18))

@icon("file-lock", C, "document secure private protected")
def _(): return F(P("M10 14V12.5a2 2 0 0 1 4 0V14"), rect(8.5, 14, 7, 4.5, 1.25))

@icon("file-down", C, "document download save export")
def _(): return doc() + [line(MX, 10.5, MX, 18.5).k, head(90, MX, 18.5, 4.25 * math.sqrt(2)).k.R]

FRONT = "M15.75 2.5H11A3 3 0 0 0 8 5.5v8A3 3 0 0 0 11 16.5H17.5A3 3 0 0 0 20.5 13.5V7.25Z"
FRONT_FOLD = "M15.75 2.5V5.5a1.75 1.75 0 0 0 1.75 1.75h3"
FRONT_FOLD_F = "M15.75 1V5.5a1.75 1.75 0 0 0 1.75 1.75h4.5"

@icon("files", C, "documents multiple copies stack")
def _():
    return stack_wrap_ll(8, 2.5, 20.5, 16.5, r=3.0, dx=4.5, dy=5.0) + [
        P(FRONT).F, P(FRONT_FOLD).k.oo, P(FRONT_FOLD_F).k.R.fo]

# ---------------------------------------------------------------- folders
@icon("folder", C, "directory files")
def _(): return folder()

@icon("folder-plus", C, "directory new add create")
def _(): return D(line(FX, FY - 3, FX, FY + 3), line(FX - 3, FY, FX + 3, FY))

@icon("folder-minus", C, "directory remove delete")
def _(): return D(line(FX - 3, FY, FX + 3, FY))

@icon("folder-check", C, "directory done synced")
def _(): return D(pl(8.75, 13.5, 11, 15.75, 15.25, 11.5))

@icon("folder-open", C, "directory browse opened")
def _():
    # Sheet 1 direction: wide forward-tilted front flap + exact G1-tangent rpoly folder tab (0 kinks, 0 slivers)
    flap = rpoly([(8.5, 11), (21.75, 11), (18.25, 20), (5.0, 20)], [1.75, 1.75, 2.25, 0])
    back_o = rpoly([(5.0, 20), (2.75, 20), (2.75, 4), (9.0, 4), (11.0, 6.5), (19.25, 6.5), (19.25, 11)],
                   [0, 2.25, 2.75, 1.75, 1.75, 2.75, 0], closed=False)
    back_f = rpoly([(2.75, 17), (2.75, 4), (9.0, 4), (11.0, 6.5), (19.25, 6.5), (19.25, 11), (8.5, 11), (6.15, 17)],
                   [0, 2.75, 1.75, 1.75, 0.75, 0, 0, 0])
    return [back_o.oo, back_f.f.fo, flap.F]

FOLD_FRONT = rpoly([(7.5, 3.5), (12.75, 3.5), (14.75, 6.25), (21.5, 6.25), (21.5, 16), (7.5, 16)],
                   [2.75, 1.75, 1.75, 2.75, 2.75, 2.75]).d

@icon("folders", C, "directories multiple stack")
def _():
    return stack_wrap_ll(7.5, 3.5, 21.5, 16, r=2.75, dx=5.0, dy=4.5) + [P(FOLD_FRONT).F]

# ---------------------------------------------------------------- storage / reading
@icon("archive", C, "box storage store old")
def _():
    # Sheet 1 row 2 col 2: r=3.0 box base + soft r=2.0 overhanging pill lid
    bo = "M4.5 9V18A3 3 0 0 0 7.5 21h9a3 3 0 0 0 3-3V9"
    return T([P(bo).oo, P(bo + "Z").f.fo, rect(2.5, 3.5, 19, 5.5, 2.0).F, line(10, 14.25, 14, 14.25).k], 0, -0.25)

@icon("save", C, "floppy disk store")
def _():
    return [rpoly([(3, 3), (16.5, 3), (21, 7.5), (21, 21), (3, 21)], [3.75, 1.5, 1.5, 3.75, 3.75]).f,
            P("M7.5 3v3a1.5 1.5 0 0 0 1.5 1.5h5A1.5 1.5 0 0 0 15.5 6V3").k.oo,
            P("M7.5 0.5V6a1.5 1.5 0 0 0 1.5 1.5h5A1.5 1.5 0 0 0 15.5 6V0.5").k.fo,
            P("M7 21v-5.5A1.5 1.5 0 0 1 8.5 14h7a1.5 1.5 0 0 1 1.5 1.5V21").k.oo,
            P("M7 23.5V15.5A1.5 1.5 0 0 1 8.5 14h7a1.5 1.5 0 0 1 1.5 1.5V23.5").k.fo]

@icon("notebook", C, "journal notes spiral diary")
def _():
    out = [rect(5.5, 2, 15, 20, 3.25).f]
    for y in (7, 12, 17):
        out.append(line(3, y, 8, y))
    out += [line(12, 8.5, 16.5, 8.5).k, line(12, 12, 15, 12).k]
    return out

@icon("book", C, "read library manual guide")
def _():
    return [P("M19.5 17V4.5A2 2 0 0 0 17.5 2.5H7.25A2.75 2.75 0 0 0 4.5 5.25V19.5A2.5 2.5 0 0 1 7 17Z").f,
            P("M19.5 17v2.75a1.75 1.75 0 0 1-1.75 1.75H7a2.5 2.5 0 0 1-2.5-2.5"), line(9, 7.5, 15, 7.5).k]

PAGE_L = "M12 6.5C10.3 5 7.8 4 4.5 4A1.5 1.5 0 0 0 3 5.5V17a1.5 1.5 0 0 0 1.5 1.5c3.3 0 5.8 1 7.5 2.5Z"

@icon("book-open", C, "read reading pages manual")
def _():
    return T([P(PAGE_L).f, flipx(P(PAGE_L)).f, line(12, 6.5, 12, 21).oo, line(12, 5, 12, 19.6).k.fo], 0, -0.5)

LIB_BASE, LIB_TILT, LIB_PX = 20.5, 11, 19.85

def _book(x, top, bands, w=4, rot=0, px=0):
    els = [rect(x, top, w, LIB_BASE - top, 1.25).f]
    for y in bands:
        els += [line(x, y, x + w, y).oo, line(x + 1, y, x + w - 1, y).k.fo]
    return T(els, rot=rot, cx=px, cy=LIB_BASE) if rot else els

@icon("library", C, "books shelf collection")
def _():
    return (_book(2, 3.5, (7.5, 16.5)) + _book(9.25, 6.5, (10.5, 16.5)) +
            _book(LIB_PX - 3.75, 8.5, (12.5, 16.5), w=3.75, rot=LIB_TILT, px=LIB_PX))

NEWS_PAGE = "M6.5 18.5V6.5A3 3 0 0 1 9.5 3.5H18A3 3 0 0 1 21 6.5v11a3 3 0 0 1-3 3H4.5"
NEWS_ROLL = "M6.5 8.5H4.25A1.75 1.75 0 0 0 2.5 10.25v8.25a2 2 0 0 0 4 0"

@icon("newspaper", C, "news article press blog")
def _():
    return [P(NEWS_PAGE).oo, P(NEWS_ROLL).oo,
            P(NEWS_PAGE + "a2 2 0 0 1-2-2v-8.25A1.75 1.75 0 0 1 4.25 8.5H6.5Z").f.fo, line(6.5, 9.5, 6.5, 18.5).k.fo,
            rect(10, 7, 7.5, 4, 1.25).k, line(10, 14.5, 17.5, 14.5).k, line(10, 17.5, 14.5, 17.5).k]

@icon("sticky-note", C, "post-it memo note")
def _():
    b = rpoly([(3, 3), (21, 3), (21, 15), (15, 21), (3, 21)], [3.75, 3.75, 1, 1, 3.75])
    return [b.f,
            P("M15 20.91V17.25a2.25 2.25 0 0 1 2.25-2.25h3.66").k.oo,
            P("M15 23.5V17.25a2.25 2.25 0 0 1 2.25-2.25H23.5").k.R.fo]

CLIP_O = "M8.5 4H7.25A2.75 2.75 0 0 0 4.5 6.75v12A3.25 3.25 0 0 0 7.75 22h8.5a3.25 3.25 0 0 0 3.25-3.25v-12A2.75 2.75 0 0 0 16.75 4H15.5"

@icon("clipboard-list", C, "tasks todo checklist paste")
def _():
    cb_f = rpoly([(4.5, 4), (19.5, 4), (19.5, 22), (4.5, 22)], [1.75, 1.75, 3.25, 3.25])
    out = [P(CLIP_O).oo, cb_f.f.fo, rect(8.5, 2, 7, 4, 1.5).F]
    for y in (11.25, 15.0, 18.75):
        out += [dot(8.25, y).k, line(12, y, 16, y).k]
    return out

@icon("signature", C, "sign autograph handwriting contract")
def _():
    return T([fine(P("M3 17C5.5 14 8.5 9.5 8.5 6.75C8.5 4.75 7.25 4 6.25 4C5 4 4.25 5.25 4.25 7.25"
                   "C4.25 11.5 5.75 15.5 8 15.5C10 15.5 10.75 12 12.75 12C14.5 12 14.25 15.5 16 15.5"
                   "C17.5 15.5 18 13 19.5 13C20.25 13 20.75 13.5 21 14")),
            line(3, 20.75, 21, 20.75)], 0, -0.25)

# ---------------------------------------------------------------- text formatting
@icon("bold", C, "text strong format weight")
def _():
    return [P("M6.5 4.5h6.25a3.5 3.5 0 0 1 0 7H6.5Z"), P("M6.5 11.5h7.25a4 4 0 0 1 0 8H6.5Z")]

@icon("italic", C, "text slant format emphasis")
def _(): return [line(10.5, 4.5, 18, 4.5), line(6, 19.5, 13.5, 19.5), line(14.25, 4.5, 9.75, 19.5)]

@icon("underline", C, "text format underscore")
def _(): return [P("M7 3v10a5 5 0 0 0 10 0V3"), line(5, 21, 19, 21)]

@icon("strikethrough", C, "text format cross out delete")
def _():
    sy = 15 / 14.0
    return [fine(e) for e in T([P("M16.5 8C16 6.2 14.3 5 12 5C9.5 5 7.5 6.4 7.5 8.5C7.5 10.1 9.49 11.18 10.75 12"),
              P("M7.5 16C8 17.8 9.7 19 12 19C14.5 19 16.5 17.6 16.5 15.5C16.5 13.9 14.51 12.82 13.25 12")], sx=1, sy=sy)] + \
        [line(4, 12, 20, 12)]

@icon("type", C, "text font typography letter")
def _(): return [pl(5, 7, 5, 4.5, 19, 4.5, 19, 7), line(12, 4.5, 12, 19.5), line(9, 19.5, 15, 19.5)]

@icon("heading", C, "title text header h1")
def _(): return [line(6, 4.5, 6, 19.5), line(18, 4.5, 18, 19.5), line(6, 12, 18, 12)]

def _align(xs):
    return [line(a, y, b, y) for (a, b), y in zip(xs, (4.5, 9.5, 14.5, 19.5))]

@icon("align-left", C, "text paragraph left")
def _(): return _align([(3, 21), (3, 15), (3, 21), (3, 15)])

@icon("align-center", C, "text paragraph center middle")
def _(): return _align([(3, 21), (6, 18), (3, 21), (6, 18)])

@icon("align-right", C, "text paragraph right")
def _(): return _align([(3, 21), (9, 21), (3, 21), (9, 21)])

@icon("align-justify", C, "text paragraph justify block")
def _(): return _align([(3, 21)] * 4)

@icon("indent", C, "text increase indent tab")
def _(): return _align([(3, 21), (11, 21), (11, 21), (3, 21)]) + [pl(3.5, 8.5, 7, 12, 3.5, 15.5)]

@icon("outdent", C, "text decrease indent")
def _(): return _align([(3, 21), (11, 21), (11, 21), (3, 21)]) + [pl(7, 8.5, 3.5, 12, 7, 15.5)]

@icon("pilcrow", C, "paragraph mark text format")
def _():
    return [P("M13.5 4.5h-2.5a4.25 4.25 0 0 0 0 8.5h2.5Z").f, pl(13.5, 19.5, 13.5, 4.5, 17.5, 4.5, 17.5, 19.5)]

@icon("superscript", C, "text exponent power format")
def _():
    return T([line(3.5, 8, 12.5, 19), line(12.5, 8, 3.5, 19),
              P("M15.5 6a2.25 2.25 0 0 1 4.5 0c0 1.35-1.1 2.25-4.5 4.5h4.5")], 0.25, 0.5)

@icon("subscript", C, "text index format chemistry")
def _():
    return T([line(3.5, 5, 12.5, 16), line(12.5, 5, 3.5, 16),
              P("M15.5 16.25a2.25 2.25 0 0 1 4.5 0c0 1.35-1.1 2.25-4.5 4.5h4.5")], 0.25, -0.75)

@icon("text-cursor", C, "ibeam caret type input")
def _():
    return [P("M8.5 3.5h1A2.5 2.5 0 0 1 12 6"), P("M15.5 3.5h-1A2.5 2.5 0 0 0 12 6"),
            P("M8.5 20.5h1A2.5 2.5 0 0 0 12 18"), P("M15.5 20.5h-1A2.5 2.5 0 0 1 12 18"),
            line(12, 6, 12, 18), line(9, 12, 15, 12)]

# ---------------------------------------------------------------- tools
def _diag(els, dx=0, dy=0):
    """Draw upright (tip down), then tilt 45 deg so the tip points bottom-left."""
    return T(T(els, rot=45), dx, dy)

@icon("highlighter", C, "marker highlight text emphasis")
def _():
    o = [(8.5, 13.5), (8.5, 1.5), (15.5, 1.5), (15.5, 13.5), (14, 15.5), (14, 19), (10, 21), (10, 15.5)]
    up = [rpoly(o, [0, 2.25, 2.25, 0, 1, 0.75, 0.75, 1]).f, line(8.5, 13.5, 15.5, 13.5).oo, line(7, 13.5, 17, 13.5).k.fo]
    return _diag(up, -0.25, -0.25) + [line(3, 21.5, 11, 21.5)]

@icon("eraser", C, "erase rubber delete clear")
def _():
    up = [rect(8, 2, 8, 16.5, 2.75).f, line(8, 12, 16, 12).oo, line(6, 12, 18, 12).k.fo]
    return _diag(up, -1.25, -1) + [line(6.5, 21.5, 15.5, 21.5)]

@icon("pen-tool", C, "vector bezier draw design path")
def _():
    nib = [(7.5, 2.5), (16.5, 2.5), (16.5, 8), (19.5, 13.5), (12, 22), (4.5, 13.5), (7.5, 8)]
    h = math.atan2(19.5 - 12, 22 - 13.5)
    ty = round(22 - 1.5 / math.sin(h) + 1.5, 3)
    return [rpoly(nib, [1.75, 1.75, 0, 2, 1.5, 2, 0]).f, line(7.5, 8, 16.5, 8).oo, line(5.5, 8, 18.5, 8).k.fo,
            circ(12, 13.75, 2.15).oo, circ(12, 13.75, 2.0).h.fo,
            line(12, 15.9, 12, ty).oo, line(12, 15.9, 12, 23.5).k.R.fo]

@icon("brush", C, "paint art draw paintbrush")
def _():
    handle = "M10 9.5V3a2 2 0 0 1 4 0V9.5"
    bris = "M8.75 14V15.5c0 3.25 1.25 5.75 3.25 8c2-2.25 3.25-4.75 3.25-8V14"
    up = [P(handle).oo, P(handle + "Z").f.fo,
          P("M15.25 14V10.5a1 1 0 0 0-1-1h-4.5a1 1 0 0 0-1 1V15.5c0 3.25 1.25 5.75 3.25 8c2-2.25 3.25-4.75 3.25-8Z").oo,
          line(8.75, 14, 15.25, 14).oo,
          P(bris + "Z").f.fo, rect(8.75, 9.5, 6.5, 4.5, 1).F.R.fo]
    return _diag(up, -0.1, 0.1)

def _rot_pts(cx, cy, pts, deg):
    c, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [(cx + x * c - y * s_, cy + x * s_ + y * c) for x, y in pts]

@icon("paint-bucket", C, "fill color paint pour")
def _():
    body = _rot_pts(10.5, 12, [(-5.5, -3.5), (5.5, -3.5), (3.5, 7), (-3.5, 7)], 45)
    rimL, rimR = body[0], body[1]
    hc = ((rimL[0] + rimR[0]) / 2, (rimL[1] + rimR[1]) / 2)
    a0 = math.degrees(math.atan2(rimR[1] - hc[1], rimR[0] - hc[0]))
    return T([rpoly(body, [1.0, 1.0, 2.25, 2.25]).f, arc(hc[0], hc[1], 4.25, a0 - 180, a0),
              P("M19.75 15c-1.1 1.6-2 2.75-2 4a2 2 0 0 0 4 0c0-1.25-.9-2.4-2-4Z").f], -0.75, -1)

PALETTE = ("M12 2a10 10 0 0 0 0 20c1.1 0 1.75-.8 1.75-1.75 0-.5-.2-.9-.5-1.25-.3-.35-.5-.75-.5-1.25"
           " 0-1 .8-1.75 1.75-1.75H16.5a5.5 5.5 0 0 0 5.5-5.5C22 6 17.5 2 12 2Z")

@icon("palette", C, "colors paint art theme design")
def _():
    return [P(PALETTE).f] + solid_dot(7, 12.5) + solid_dot(8.75, 7.75) + solid_dot(13.5, 6.5) + solid_dot(17.25, 9.5)

@icon("pipette", C, "eyedropper color picker sample")
def _():
    bulb = "M9.5 7.5V3.5a2.5 2.5 0 0 1 5 0V7.5"
    tube = "M10 10.5V17.5l2 4 2-4V10.5"
    up = [P(bulb).oo, P(bulb + "Z").f.fo, P(tube).oo, P(tube + "Z").f.fo, rect(7, 7.5, 10, 3, 1.5).F]
    return _diag(T(up, sx=1.1, cy=11.25), -1, 1)

@icon("ruler", C, "measure length scale size")
def _():
    hz = [rect(2.25, 8.25, 19.5, 7.5, 2.25).f]
    for x, l in ((6.5, 3), (10, 2), (13.5, 3), (17, 2)):
        hz += [line(x, 8.25, x, 8.25 + l).k.oo, line(x, 6.25, x, 8.25 + l).k.fo]
    return T(hz, rot=-45)

@icon("scissors", C, "cut clip trim")
def _():
    c1, c2, R = (6.25, 6.5), (6.25, 17.5), 3.5
    def blade(c, t):
        dx, dy = t[0] - c[0], t[1] - c[1]; L = math.hypot(dx, dy)
        return line(c[0] + R * dx / L, c[1] + R * dy / L, *t)
    return [circ(*c1, R).f, circ(*c2, R).f, circ(*c1, 1.75).h.fo, circ(*c2, 1.75).h.fo,
            blade(c1, (21.5, 17.75)), blade(c2, (21.5, 6.25))]

@icon("crop", C, "trim cut image resize")
def _():
    return [rpoly([(6, 2), (6, 18), (22, 18)], 2.25, closed=False), rpoly([(2, 6), (18, 6), (18, 22)], 2.25, closed=False)]

def _corner(x, y, sx, sy, L=5, r=2.75):
    return rpoly([(x, y + sy * L), (x, y), (x + sx * L, y)], r, closed=False)

@icon("scan", C, "scanner qr capture document")
def _():
    return [_corner(3, 3, 1, 1), _corner(21, 3, -1, 1), _corner(3, 21, 1, -1), _corner(21, 21, -1, -1),
            line(3, 12, 21, 12)]

def spark(cx, cy, R, k=0.22):
    c = R * k
    return P("M{0} {1}Q{2} {3} {4} {5}Q{2} {6} {0} {7}Q{8} {6} {9} {5}Q{8} {3} {0} {1}Z".format(
        cx, cy - R, cx + c, cy - c, cx + R, cy, cy + c, cy + R, cx - c, cx - R))

def solid(e):
    """Small closed mark drawn solid in the outline style too (a tiny loop would clog)."""
    e = e.f; e._svg = '<path d="%s" fill="currentColor"/>' % e.d
    return e

@icon("wand", C, "magic tool auto enhance")
def _():
    return T([line(3, 21, 12.75, 11.25), spark(16.75, 7.25, 5).f, solid(spark(7.25, 5, 2.5)), solid(spark(19.5, 17, 2.5))], -0.5, 0.5)

@icon("layers", C, "stack arrange levels depth")
def _():
    # Sheet 2 direction: outline uses top rounded diamond + 2 chevrons; filled renders 3 solid stacked plates
    plate = lambda ym: rpoly([(12, ym - 4.75), (21.5, ym), (12, ym + 4.75), (2.5, ym)], [1.5, 1.0, 1.5, 1.0])
    return [
        plate(7.75).oo,
        rpoly([(2.5, 12.0), (12, 16.75), (21.5, 12.0)], 1.5, closed=False).oo,
        rpoly([(2.5, 16.25), (12, 21.0), (21.5, 16.25)], 1.5, closed=False).oo,
        plate(16.25).f.fo,
        plate(12.0).F.R.fo,
        plate(7.75).F.R.fo,
    ]

@icon("frame", C, "artboard design layout grid")
def _():
    return [rect(6.5, 6.5, 11, 11, 0).f.fo,
            line(2.5, 6.5, 21.5, 6.5), line(2.5, 17.5, 21.5, 17.5),
            line(6.5, 2.5, 6.5, 21.5), line(17.5, 2.5, 17.5, 21.5)]

@icon("shapes", C, "geometry objects circle square triangle")
def _():
    return T([rpoly([(12, 2.5), (17, 10.5), (7, 10.5)], 1.5).f, circ(6.75, 17.25, 3.75).f,
              rect(13.5, 13.5, 7.5, 7.5, 2.25).f], 0, -0.5)
