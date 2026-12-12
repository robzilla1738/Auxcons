"""Mathematical notation and laboratory instruments."""

from kit import P, circ, dot, line, pl, rect, reg


def symbol(name, tags, *parts):
    reg(name, "Development", parts, "math " + tags)


symbol("equal", "same equals comparison", line(4, 9, 20, 9), line(4, 15, 20, 15))
symbol(
    "approximately-equal",
    "estimate nearly rounded",
    [P(f"M3 {y}C9 {y - 6} 15 {y + 6} 21 {y}") for y in (9, 15)],
)
symbol("divide", "division quotient calculator", line(4, 12, 20, 12), dot(12, 5.5), dot(12, 18.5))
symbol(
    "plus-minus",
    "sign positive negative tolerance",
    line(12, 3, 12, 15),
    line(6, 9, 18, 9),
    line(6, 20.5, 18, 20.5),
)
symbol("less-than", "compare smaller", pl(18, 4.5, 6, 12, 18, 19.5))
symbol("greater-than", "compare larger", pl(6, 4.5, 18, 12, 6, 19.5))
symbol("less-than-or-equal", "comparison maximum", pl(18, 3.5, 6, 9, 18, 14.5), line(6, 20, 18, 20))
symbol("greater-than-or-equal", "comparison minimum", pl(6, 3.5, 18, 9, 6, 14.5), line(6, 20, 18, 20))
symbol("square-root", "sqrt radical algebra", pl(2, 12, 5.5, 12, 9, 20, 14, 4, 22, 4))
symbol("sigma", "sum total statistics aggregate", pl(19, 7, 19, 4, 5, 4, 13, 12, 5, 20, 19, 20, 19, 17))
symbol("pi", "constant circle ratio", P("M3 8Q3 5 6 5H21M9 5C9 13 8.5 17 6 19M15 5V16a3 3 0 0 0 6 0"))
symbol("integral", "calculus definite", P("M6 19a3 3 0 0 0 6 0V5a3 3 0 0 1 6 0"))


def lab(name, tags, *parts):
    reg(name, "Development", parts, "science laboratory " + tags)


lab(
    "beaker",
    "measure glass experiment",
    P("M3 3.5H19V18a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3V6.5Z").f,
    line(6, 13, 19, 13).oo,
    line(4, 13, 21, 13).k.fo,
    line(15, 8, 19, 8).oo,
    line(15, 8, 21, 8).k.fo,
)
lab(
    "microscope",
    "research magnify biology",
    rect(6.5, 5, 6, 9, 1.5).f,
    line(9.5, 2, 9.5, 5),
    line(4, 17.5, 12, 17.5),
    line(4, 21.5, 20, 21.5),
    P("M12.5 8.5C22 8.5 22 21.5 12.5 21.5"),
)
lab(
    "molecule",
    "bonds chemistry atoms",
    circ(12, 13, 3).f,
    circ(12, 4.25, 2.25).f,
    line(12, 6.5, 12, 10),
    circ(4.5, 18.625, 2.25).f,
    line(9.6, 14.8, 6.3, 17.275),
    circ(19.5, 18.625, 2.25).f,
    line(14.4, 14.8, 17.7, 17.275),
)
lab("wave-sine", "audio frequency oscillation", P("M2 12C2 2 12 2 12 12S22 22 22 12"))
