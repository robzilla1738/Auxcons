"""Navigation, sorting, transfer and directional controls."""

from kit import P, T, flipx, flipy, line, pl, reg, rpoly
from icons._shared import CI, SQ

C = "Arrows"
DIRECTIONS = ("right", "down", "left", "up")
DIAGONALS = ("up-right", "down-right", "down-left", "up-left")


def directions(pattern, names, drawing, tags):
    for i, name in enumerate(names):
        reg(pattern.format(name), C, T(drawing, rot=90 * i), tags)


def contained(frame, parts):
    return [frame.f] + [part.k for part in parts[:-1]] + [parts[-1].k.R]


directions(
    "arrow-circle-{}",
    DIAGONALS,
    contained(CI(), [line(8, 16, 16, 8), pl(10, 8, 16, 8, 16, 14)]),
    "diagonal direction navigate",
)
directions(
    "chevron-circle-{}",
    DIRECTIONS,
    contained(CI(), [pl(10, 8, 14, 12, 10, 16)]),
    "navigate step next previous",
)
directions(
    "arrow-square-{}",
    DIRECTIONS,
    contained(SQ(), [line(7, 12, 17, 12), pl(13, 8, 17, 12, 13, 16)]),
    "navigate go direction",
)

directions(
    "arrow-{}-from-line",
    DIRECTIONS,
    [line(3.5, 4, 3.5, 20), line(8, 12, 21, 12), pl(15, 6, 21, 12, 15, 18)],
    "depart exit start outward",
)

wide = rpoly(
    [(12, 2.75), (20.75, 11.5), (15.5, 11.5), (15.5, 21), (8.5, 21), (8.5, 11.5), (3.25, 11.5)],
    [1.65, 1.35, 0.85, 1.75, 1.75, 0.85, 1.35],
)
reg("arrow-big-right", C, [T(wide, rot=90).f], "next forward block")
reg("arrow-big-left", C, [T(wide, rot=-90).f], "previous back block")

# The order of the directions describes the path from tail to tip.
elbow = [P("M3 5H10A5 5 0 0 1 15 10V20"), pl(9.5, 14.5, 15, 20, 20.5, 14.5)]
reg("corner-right-down", C, elbow, "turn return")
reg("corner-left-down", C, flipx(elbow), "turn return")
reg("corner-right-up", C, flipy(elbow), "turn return")
reg("corner-left-up", C, flipx(flipy(elbow)), "turn return")

turn = [P("M5 21V9.5A6.5 6.5 0 0 1 18 9.5V17"), pl(14, 13, 18, 17, 22, 13)]
directions("arrow-u-turn-{}", ("down", "left", "up", "right"), turn, "reverse bend return route")

reg(
    "chevrons-left-right",
    C,
    [pl(9.5, 6.5, 4, 12, 9.5, 17.5), pl(14.5, 6.5, 20, 12, 14.5, 17.5)],
    "expand resize width",
)
directions(
    "move-diagonal-{}",
    ("up-right", "up-left"),
    [line(4, 20, 20, 4), pl(4, 13, 4, 20, 11, 20), pl(13, 4, 20, 4, 20, 11)],
    "resize scale diagonal both",
)
reg(
    "arrows-swap-vertical",
    C,
    [
        line(7, 3.5, 7, 20.5),
        pl(2.5, 8, 7, 3.5, 11.5, 8),
        line(17, 3.5, 17, 20.5),
        pl(12.5, 16, 17, 20.5, 21.5, 16),
    ],
    "sort reorder exchange switch",
)

for name, corner in (
    ("expand", [line(8.75, 8.75, 3.5, 3.5), pl(3.5, 9, 3.5, 3.5, 9, 3.5)]),
    ("shrink", [line(8.75, 8.75, 3.5, 3.5), pl(3.25, 8.75, 8.75, 8.75, 8.75, 3.25)]),
):
    reg(name, C, [T(corner, rot=a) for a in (0, 90, 180, 270)], "fullscreen resize scale corners")

# Paired circular flows make sync distinct from the single refresh arrow.
upper = [P("M3.739 10A8.5 8.5 0 0 1 19.5 8"), pl(15, 8, 19.5, 8, 19.5, 3.5)]
cycle = upper + T(upper, rot=180)
reg("sync", C, cycle, "refresh reload loop rotate clockwise")

for axis, rotation in (("horizontal", 0), ("vertical", 90)):
    reg(
        "move-" + axis,
        C,
        T(
            [
                line(2.5, 5, 2.5, 19),
                line(21.5, 5, 21.5, 19),
                line(6, 12, 18, 12),
                pl(9.75, 8.25, 6, 12, 9.75, 15.75),
                pl(14.25, 8.25, 18, 12, 14.25, 15.75),
            ],
            rot=rotation,
        ),
        "bounded resize measure distance",
    )

sort_down = [line(6, 4, 6, 20), pl(2, 16, 6, 20, 10, 16)]
letter_a = [pl(12.5, 9.5, 16.75, 2.5, 21, 9.5), line(13.714, 7.5, 19.786, 7.5)]
letter_z = [pl(13.5, 15, 20, 15, 13.5, 21.5, 20, 21.5)]
reg("sort-a-z", C, sort_down + letter_a + letter_z, "alphabet ascending order")
reg("sort-z-a", C, sort_down + T(letter_z, dy=-12.5) + T(letter_a, dy=12.5), "alphabet descending order")
