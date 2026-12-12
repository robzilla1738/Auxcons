"""Storage services, data operations, and infrastructure."""

from kit import P, circ, dot, ell, line, pl, rect, reg
from icons._marks import mark
from icons._shared import cog_mod


def data(name, tags, *parts):
    reg(name, "Development", parts, tags)


def database():
    # Terminate the sidewalls outside the action badge. The filled body has the same recess.
    return [
        ell(12, 5.5, 8.5, 3).oo,
        P("M3.5 5.5V18A8.5 3 0 0 0 11.674 20.998M20.5 5.5V11.462").oo,
        P("M3.5 11.75A8.5 3 0 0 0 11.801 14.749").oo,
        P("M3.5 5.5a8.5 3 0 0 1 17 0v5.962A7 7 0 0 0 11.674 20.998A8.5 3 0 0 1 3.5 18Z").f.fo,
        P("M5.25 7.323A8.5 3 0 0 0 18.75 7.323").k.fo,
        P("M5.25 13.573A8.5 3 0 0 0 16 14.397").k.fo,
    ]


def server():
    return [
        rect(2.5, 2.5, 19, 8, 3).f,
        line(6.5, 6.5, 10, 6.5).k,
        dot(17.5, 6.5).k,
        rect(2.5, 13.5, 8.25, 8, 3).f,
        line(5.75, 17.5, 7.5, 17.5).k,
    ]


for name, tags in [
    ("plus", "create add provision"),
    ("minus", "remove delete"),
    ("check", "healthy connected online"),
    ("x", "unavailable disconnect offline"),
    ("lock", "private protected"),
]:
    data("database-" + name, "sql storage " + tags, database(), mark(name))
    if name != "minus":
        data("server-" + name, "backend hosting " + tags, server(), mark(name, 18, 17.75))

data("database-cog", "sql storage settings configure admin", database(), cog_mod(18, 18, 3.4, 0.5))
data(
    "server-stack",
    "cluster rack hosting data center",
    [[rect(3, y, 18, 4.5, 1.75).f, dot(7, y + 2.25).k.fo] for y in (2, 9.75, 17.5)],
)

data(
    "data-pipeline",
    "etl transform nodes connection",
    circ(5, 5, 2.75).f,
    circ(19, 19, 2.75).f,
    P("M7.75 5H17a3.5 3.5 0 0 1 0 7H7a3.5 3.5 0 0 0 0 7h9.25"),
)
data(
    "data-transfer",
    "import export migrate streaming",
    circ(5, 7, 2.75).f,
    circ(19, 17, 2.75).f,
    pl(7.75, 7, 21, 7, 17, 3),
    pl(16.25, 17, 3, 17, 7, 21),
)
data(
    "database-schema",
    "relation join diagram model",
    rect(2.5, 3, 8, 10, 2).f,
    rect(13.5, 11, 8, 10, 2).f,
    line(6.5, 13, 6.5, 18),
    line(6.5, 18, 13.5, 18),
    line(10.5, 6, 17.5, 6),
    line(17.5, 6, 17.5, 11),
    line(2.5, 7.5, 10.5, 7.5).oo,
    line(13.5, 15.5, 21.5, 15.5).oo,
    line(1, 7.5, 12, 7.5).k.fo,
    line(12, 15.5, 23, 15.5).k.fo,
)
