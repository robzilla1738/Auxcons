"""Small actions placed on a body or beside it. Coordinates are relative to the mark's centre."""

from kit import P, T, circ, dot, line, pl, rect, rpoly
from icons._shared import HEART, star


def _strokes(name):
    if name == "plus":
        return [line(-3, 0, 3, 0), line(0, -3, 0, 3)]
    if name == "minus":
        return [line(-3, 0, 3, 0)]
    if name == "check":
        return [pl(-3.25, 0, -1, 2.25, 3.25, -2.25)]
    if name == "x":
        return [line(-2.5, -2.5, 2.5, 2.5), line(2.5, -2.5, -2.5, 2.5)]
    if name == "slash":
        return [line(-2.5, 2.5, 2.5, -2.5)]
    if name in ("up", "down", "left", "right", "up-right", "down-left"):
        angle = {"right": 0, "left": 180, "up": -90, "down": 90, "up-right": -45, "down-left": 135}[name]
        return T([line(-3.5, 0, 3.5, 0), pl(0.75, -2.75, 3.5, 0, 0.75, 2.75)], rot=angle, cx=0, cy=0)
    if name == "play":
        return [rpoly([(-2.5, -4), (4, 0), (-2.5, 4)], 1).f]
    if name == "pause":
        return [line(-2, -2.75, -2, 2.75), line(2, -2.75, 2, 2.75)]
    if name == "heart":
        return [T(P(HEART), -12, -12, 0.42).f]
    if name == "star":
        return [T(star(), -12, -12, 0.42).f]
    if name == "search":
        return [circ(-0.75, -0.75, 3).f, line(1.371, 1.371, 3.75, 3.75)]
    if name == "lock":
        return [rect(-3.5, -1, 7, 5, 1.5).f, P("M-2 -1V-2A2 2 0 0 1 2 -2V-1")]
    if name == "clock":
        return [circ(0, 0, 4).f, pl(0, -1.25, 0, 0, 1, 0.75).k]
    if name == "more":
        return [dot(x, 0) for x in (-3.5, 0, 3.5)]
    if name == "dot":
        return [circ(0, 0, 2.75).f]
    if name == "alert":
        return [line(0, -3.5, 0, -0.5), dot(0, 3.5)]
    if name == "code":
        return [pl(-1.75, -2.25, -4, 0, -1.75, 2.25), pl(1.75, -2.25, 4, 0, 1.75, 2.25)]
    if name == "equal":
        return [line(-3, y, 3, y) for y in (-1.75, 1.75)]
    if name == "text":
        return [line(-3.5, -1.75, 3.5, -1.75), line(-3.5, 1.75, 0.75, 1.75)]
    if name == "chart":
        return [line(-3.5, 1, -3.5, 3), line(0, -3, 0, 3), line(3.5, -1, 3.5, 3)]
    raise ValueError(f"Unknown icon mark {name!r}")


def mark(name, x=18, y=18, scale=1, cut=False):
    """A mark uses up to four units per side. A cut reverses the ink inside a filled body."""
    elements = T(_strokes(name), x, y, scale, cx=0, cy=0)
    if not cut:
        return elements
    result = []
    for index, el in enumerate(elements):
        if el.role == "k":
            result.append(el._r("s"))
        elif index == 1 and name in ("up", "down", "left", "right", "up-right", "down-left"):
            result.append(el.k.R)
        else:
            if el.closed:
                result.append(T(el).h.fo)
            result.append(el.k)
    return result
