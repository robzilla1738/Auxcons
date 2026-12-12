"""Drawing primitives, vector editing and alignment tools."""

from kit import P, T, arc, circ, dot, ell, flipx, line, rect, reg, rpoly
from icons._shared import stack_wrap_ll

C = "Design & UI"

for axis, angle in (("horizontal", 0), ("vertical", 90)):
    reg("rectangle-" + axis, C, [T(rect(2, 5, 20, 14, 3.25), rot=angle).f], "box landscape portrait shape")
    reg("ellipse-" + axis, C, [T(ell(12, 12, 10, 6.75), rot=angle).f], "oval stretch shape")


reg(
    "octagon",
    C,
    [rpoly([(8, 2.5), (16, 2.5), (21.5, 8), (21.5, 16), (16, 21.5), (8, 21.5), (2.5, 16), (2.5, 8)], 2.25).f],
    "polygon stop shape",
)
reg("triangle-right-angle", C, [rpoly([(3, 2), (22, 21), (3, 21)], 1.75).f], "corner shape right triangle")
reg(
    "cone",
    C,
    [
        P("M2.5 17L11 3.5Q12 1.9 13 3.5L21.5 17A9.5 4 0 0 1 2.5 17Z").f,
        P("M2.5 17A9.5 4 0 0 1 21.5 17").oo,
        P("M6.5 13.74Q12 12.1 17.5 13.74").k.fo,
    ],
    "3d perspective shape solid",
)
reg(
    "cylinder",
    C,
    [
        P("M4 6A8 4 0 0 1 20 6V18A8 4 0 0 1 4 18Z").f,
        P("M4 6A8 4 0 0 0 20 6").oo,
        P("M7 8.5Q12 11.5 17 8.5").k.fo,
    ],
    "3d volume shape solid",
)
reg(
    "pyramid",
    C,
    [
        rpoly([(12, 2), (22, 16), (12, 22), (2, 16)], 1.5).f,
        line(12, 3.081, 12, 21.751).oo,
        line(12, 8, 12, 19).k.fo,
    ],
    "3d solid shape",
)


reg("line", C, [line(4, 20, 20, 4)], "segment stroke diagonal draw")
reg("line-dashed", C, [line(x, 24 - x, x + 3, 21 - x) for x in (3, 10.5, 18)], "stroke diagonal dash pattern")
reg(
    "spline",
    C,
    [circ(4.5, 19.5, 2.5).f, circ(19.5, 4.5, 2.5).f, P("M7 19.5C15 19.5 9 4.5 17 4.5")],
    "curve path nodes vector",
)
reg(
    "vector-line",
    C,
    [circ(5, 19, 2.75).f, circ(19, 5, 2.75).f, line(6.945, 17.055, 17.055, 6.945)],
    "segment anchors nodes path",
)
reg(
    "vector-circle",
    C,
    [
        circ(12, 4, 2).f,
        circ(20, 12, 2).f,
        circ(12, 20, 2).f,
        circ(4, 12, 2).f,
        [arc(12, 12, 8, a + 14.362, a + 75.638) for a in (0, 90, 180, 270)],
    ],
    "ellipse nodes handles anchors path",
)
reg(
    "waypoints",
    C,
    [
        circ(5, 17, 2.5).f,
        circ(12, 7, 2.5).f,
        circ(19, 17, 2.5).f,
        line(6.434, 14.952, 10.566, 9.048),
        line(13.434, 9.048, 17.566, 14.952),
    ],
    "nodes path route polyline",
)
reg(
    "freehand",
    C,
    [P("M2.5 17C4 10 8 2 11 4C14 6 6 16 8.5 18C11 20 15 8 17 10C19 12 15 18 21.5 16")],
    "scribble sketch drawing line",
)

align_left = [line(3, 3, 3, 21), rect(6.5, 5, 14.5, 5, 1.75).f, rect(6.5, 14, 8.5, 5, 1.75).f]
reg("align-objects-left", C, align_left, "align start edge layers")
reg("align-objects-right", C, flipx(align_left), "align end edge layers")

reg(
    "bring-to-front",
    C,
    [stack_wrap_ll(10.5, 2.5, 21.5, 13.5, dx=8, dy=8), rect(10.5, 2.5, 11, 11, 3).F, dot(16, 8).k],
    "order raise arrange layer",
)
reg(
    "send-to-back",
    C,
    [stack_wrap_ll(10.5, 2.5, 21.5, 13.5, dx=8, dy=8), rect(10.5, 2.5, 11, 11, 3).F, dot(6.25, 17.75).k],
    "order lower arrange layer",
)
reg(
    "artboard",
    C,
    [
        rect(6, 6, 12, 12, 2.25).f,
        line(6, 2, 18, 2),
        line(6, 22, 18, 22),
        line(2, 6, 2, 18),
        line(22, 6, 22, 18),
    ],
    "workspace design canvas bounds",
)
