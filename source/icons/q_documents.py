"""Documents, storage, notebooks and reading tools."""

from kit import *
from icons._shared import *
from icons._marks import mark
from icons.f_files import CLIP_O

C = "Files & Editing"


def labels(prefix, body, y, names, tags):
    for key in names.split():
        reg(f"{prefix}-{key}", C, body + mark(key, 12, y, 1.12 if key == "more" else 1, cut=True), tags)


def inside(prefix, body, details, tags):
    for name, elements in details.items():
        reg(f"{prefix}-{name}", C, body + [e.k for e in elements], tags)


labels("file", doc(), 14.75, "star chart", "document page")
inside(
    "file",
    doc(),
    {
        "question": [P("M9.5 12.25C9.5 9.25 14.5 9.25 14.5 12.25C14.5 14 12 14 12 15"), dot(12, 18.75)],
        "info": [dot(12, 11), line(12, 14.75, 12, 18.75)],
        "user": [circ(12, 12.25, 2), P("M8.5 19Q12 15.5 15.5 19")],
    },
    "document page",
)
ribbon = rpoly([(9, 11), (15, 11), (15, 19), (12, 17), (9, 19)], 1)
reg("file-bookmark", C, doc() + [ribbon.k, T(ribbon).h.fo], "document favorite saved")
reg(
    "file-cog",
    C,
    [
        P("M10.25 21.5H6.5a3 3 0 0 1-3-3V5a3 3 0 0 1 3-3H13l6 6v2").oo,
        P("M10.25 21.5H6.5a3 3 0 0 1-3-3V5a3 3 0 0 1 3-3H13l6 6v2a8 8 0 0 0-8.75 11.5Z").f.fo,
        P("M13 2V6a2 2 0 0 0 2 2h4").oo,
        P("M13 0V6a2 2 0 0 0 2 2h6").k.R.fo,
    ]
    + cog_mod(),
    "document settings configure",
)

labels("folder", folder(), 13.5, "x star up down", "directory files")
inside("folder", folder(), {"user": [dot(12, 11.25), P("M8.5 17Q12 13.5 15.5 17")]}, "directory workspace")
reg(
    "folder-output",
    C,
    [
        P("M22 10V9a3 3 0 0 0-3-3H12L9 3H5a3 3 0 0 0-3 3V17a3 3 0 0 0 3 3H12").oo,
        P("M22 10V9a3 3 0 0 0-3-3H12L9 3H5a3 3 0 0 0-3 3V17a3 3 0 0 0 3 3H10Q10 9 22 10Z").f.fo,
    ]
    + mark("right", 18, 16),
    "export move directory",
)

# Cut a round recess in the corner for marks taller than the folder label area.
tab = "M21 10a3 3 0 0 0-3-3h-5Q12 7 11 5.5T9 4H6a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h4"
open_tab = [P(tab).oo, P(tab + "A8.25 8.25 0 0 1 21 10Z").f.fo]
reg("folder-lock", C, open_tab + mark("lock"), "private secure files directory")
reg("folder-cog", C, open_tab + cog_mod(), "settings config files directory")
reg("folder-pen", C, open_tab + [pencil_badge(18, 17.75).f], "rename edit directory")
reg(
    "folder-clock",
    C,
    open_tab + [circ(17.5, 17.5, 4.5).f, pl(17.5, 16, 17.5, 17.5, 19, 18.25).k],
    "recent history files",
)

# Bindings, clips and seals remain independent of the page artwork.
clip = [
    P(CLIP_O).oo,
    rpoly([(4.5, 4), (19.5, 4), (19.5, 22), (4.5, 22)], [1.75, 1.75, 3.25, 3.25]).f.fo,
    rect(8.5, 2, 7, 4, 1.5).F,
]
labels("clipboard", clip, 15, "plus minus x text search", "copy paste tasks")
reg(
    "clipboard-pen",
    C,
    clip + [T(pencil_badge(12, 12), dy=3, sx=0.93).k, T(pencil_badge(12, 12), dy=3, sx=0.93).h.fo],
    "edit form paste",
)
reg(
    "clipboard-paste",
    C,
    [
        P("M10 20H5a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3H6M13 4h1a3 3 0 0 1 3 3").oo,
        rect(2, 4, 15, 16, 2).f.fo,
        rect(6, 2, 7, 4, 1.5).F.R,
        rect(10, 10, 12, 12, 2.5).F.R,
        line(14, 16, 18, 16).k,
    ],
    "copy insert paste",
)
book = [
    P("M19.5 17V4.5A2 2 0 0 0 17.5 2.5H7.25A2.75 2.75 0 0 0 4.5 5.25V19.5A2.5 2.5 0 0 1 7 17Z").f,
    P("M19.5 17v2.75a1.75 1.75 0 0 1-1.75 1.75H7a2.5 2.5 0 0 1-2.5-2.5"),
]
labels("book", book, 9.75, "heart text search", "reading manual library")
reg(
    "book-audio",
    C,
    book + [line(8, 8, 8, 11).k, line(12, 6, 12, 13.5).k, line(16, 8, 16, 11).k],
    "audiobook listen library",
)
notebook = [rect(5.5, 2, 15, 20, 3.25).f] + [line(3, y, 6, y) for y in (7, 12, 17)]
pen = T(pencil_badge(12, 12), dx=1.5, sx=0.9)
reg("notebook-pen", C, notebook + [pen.k, T(pen).h.fo], "journal write notes edit")
reg(
    "sticky-note-text",
    C,
    [
        rpoly([(3, 3), (21, 3), (21, 15), (15, 21), (3, 21)], [3.75, 3.75, 1, 1, 3.75]).f,
        P("M15 20.91V17.25A2.25 2.25 0 0 1 17.25 15H20.91").oo,
        P("M15 23V17.25A2.25 2.25 0 0 1 17.25 15H23").k.R.fo,
        line(7, 8, 16, 8).k,
        line(7, 12, 11, 12).k,
    ],
    "post it memo notes",
)
archive = [
    P("M4 6.5V19a3 3 0 0 0 3 3H17a3 3 0 0 0 3-3V6.5").oo,
    rect(4, 6.5, 16, 15.5, 3).f.fo,
    rect(2.5, 2, 19, 4.5, 1.5).F,
]
for direction in ("down", "up"):
    reg("archive-" + direction, C, archive + mark(direction, 12, 15.25, 0.9, cut=True), "storage box restore")
