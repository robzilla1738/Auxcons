"""Version control, source code, and developer operations."""

from kit import P, T, circ, dot, line, pl, rect, reg
from icons._marks import mark
from icons._shared import SQ


def git(name, tags, *parts):
    reg("git-" + name, "Development", parts, "source control version " + tags)


def branch():
    return [circ(6, 5.5, 3).f, circ(6, 18.5, 3).f, line(6, 8.5, 6, 15.5)]


git(
    "commit-vertical", "change node", circ(12, 12, 4.25).f, line(12, 2.5, 12, 7.75), line(12, 16.25, 12, 21.5)
)
git(
    "pull-request-draft",
    "review proposed pr",
    branch(),
    circ(18, 18.5, 3).f,
    [dot(18, y) for y in (4, 8, 12)],
)
git(
    "pull-request-create",
    "open new pr",
    branch(),
    mark("plus"),
    P("M18 11.5V8.5a3 3 0 0 0-3-3h-3"),
    pl(15, 2.5, 12, 5.5, 15, 8.5),
)
git(
    "pull-request-merged",
    "pr integrated",
    branch(),
    circ(18, 18.5, 3).f,
    P("M18 15.5V13A4 4 0 0 0 14 9H11"),
    pl(14, 6, 11, 9, 14, 12),
)
git(
    "compare-arrows",
    "difference diff opposite",
    circ(5.5, 6, 2.75).f,
    circ(18.5, 18, 2.75).f,
    pl(8.25, 6, 21, 6),
    pl(17, 2, 21, 6, 17, 10),
    line(3, 18, 15.75, 18),
    pl(7, 14, 3, 18, 7, 22),
)
git(
    "diff",
    "changed lines comparison",
    branch(),
    line(14, 6, 21, 6),
    line(17.5, 2.5, 17.5, 9.5),
    line(14, 18, 21, 18),
)


def code(name, tags, *parts):
    reg(name, "Development", parts, "code programming " + tags)


code("code-square", "component snippet source", SQ().f, mark("code", 12, 12, 1.25, cut=True))
code(
    "code-block",
    "embed browser html",
    rect(2, 3, 20, 18, 3.25).f,
    line(2, 8, 22, 8).oo,
    line(1, 8, 23, 8).k.fo,
    mark("code", 12, 14.5, 1.25, cut=True),
)
code(
    "terminal-window",
    "command shell console cli",
    rect(2, 3, 20, 18, 3.25).f,
    line(2, 8, 22, 8).oo,
    line(1, 8, 23, 8).k.fo,
    pl(6.5, 11.5, 9.5, 14.5, 6.5, 17.5).k,
    line(13, 17.5, 17.5, 17.5).k,
)
code(
    "binary-tree",
    "hierarchy algorithm graph",
    circ(12, 5, 2.75).f,
    circ(5, 18, 2.75).f,
    circ(19, 18, 2.75).f,
    line(10.696, 7.421, 6.304, 15.579),
    line(13.304, 7.421, 17.696, 15.579),
)
code(
    "pipeline",
    "build automation continuous integration cd",
    rect(2.5, 3, 7, 6, 2).f,
    rect(14.5, 15, 7, 6, 2).f,
    P("M9.5 6H15a3 3 0 0 1 0 6H9a3 3 0 0 0 0 6h5.5"),
)


def ai(name, tags, *parts):
    reg(name, "Development", parts, "ai artificial intelligence " + tags)


def glint(x, y, radius):
    return T(
        P("M12 6Q12.5 11.5 18 12Q12.5 12.5 12 18Q11.5 12.5 6 12Q11.5 11.5 12 6Z").f,
        x - 12,
        y - 12,
        radius / 6,
    )


ai(
    "ai",
    "assistant machine learning",
    pl(2.5, 19.5, 8, 4.5, 13.5, 19.5),
    line(4.15, 15, 11.85, 15),
    line(19.5, 4.5, 19.5, 19.5),
)
ai(
    "brain-circuit",
    "reasoning inference intelligence",
    P("M11 5A3 3 0 0 0 5 5V7Q2 8 2 12Q2 16 5 17V19A3 3 0 0 0 11 19Z").f,
    P("M5 7Q8 7 8 10").oo,
    P("M4 7Q8 7 8 10").k.fo,
    line(11, 6, 16.5, 6),
    circ(19, 6, 2.5).f,
    line(11, 12, 16, 12),
    line(11, 18, 16.5, 18),
    circ(19, 18, 2.5).f,
)
ai(
    "neural-network",
    "deep learning connected layers graph",
    [circ(x, y, 2.25).f for x, y in ((4.5, 5), (19.5, 5), (4.5, 19), (19.5, 19), (12, 12))],
    [
        line(12 + 1.645 * dx, 12 + 1.535 * dy, 12 + 5.855 * dx, 12 + 5.465 * dy)
        for dx in (-1, 1)
        for dy in (-1, 1)
    ],
    line(4.5, 7.25, 4.5, 16.75),
    line(19.5, 7.25, 19.5, 16.75),
)
ai("prompt", "assistant command console", pl(3, 7, 9, 13, 3, 19), line(12, 19, 21, 19), glint(17, 8, 4.5))
ai(
    "bot-message",
    "chatbot text chat response",
    P("M6 5h12a4 4 0 0 1 4 4v6a4 4 0 0 1-4 4h-6l-5 3v-3H6a4 4 0 0 1-4-4V9a4 4 0 0 1 4-4Z").f,
    line(12, 2, 12, 5),
    line(8.5, 10, 8.5, 14).k,
    line(15.5, 10, 15.5, 14).k,
)
ai(
    "bot-off",
    "robot disabled chatbot",
    rect(5, 8, 14, 12.5, 3.5).f,
    line(12, 4, 12, 8),
    dot(12, 3.5),
    line(2, 12.5, 2, 16),
    line(22, 12.5, 22, 16),
    line(3, 3, 21, 21).G.R.fo,
    line(3, 3, 21, 21).O,
)
ai(
    "agent",
    "automation autonomous assistant robot",
    rect(4.5, 6, 15, 10.5, 4).f,
    line(12, 2.5, 12, 6),
    dot(8.75, 11.25).k,
    dot(15.25, 11.25).k,
    P("M4 22C4 18.5 20 18.5 20 22").oo,
    P("M4 22C4 18.5 20 18.5 20 22Z").f.fo,
)
