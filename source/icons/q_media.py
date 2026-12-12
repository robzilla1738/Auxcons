"""Photography, playback controls, playlists, instruments and sound."""

from kit import *
from icons._shared import *
from icons._marks import mark
from icons.e_media import cam_body, slash, speaker, tri

C = "Media"


def actions(prefix, body, labels, tags, x=18, y=18):
    for key in labels.split():
        reg(prefix + "-" + key, C, body + mark(key, x, y), tags)


# A cropped landscape leaves the lower-right corner open for gallery actions.
frame = "M21 10.5V7a4 4 0 0 0-4-4H7a4 4 0 0 0-4 4v10a4 4 0 0 0 4 4h3.5"
photo = [
    P(frame).oo,
    P(frame + "A8 8 0 0 1 21 10.5Z").f.fo,
    dot(8, 8).k,
    line(3, 17, 10.5, 12).oo,
    line(5, 15.667, 10, 12.333).k.fo,
]
actions("image", photo, "x check heart down up search", "photo picture gallery")
reg("image-pen", C, photo + [pencil_badge(18, 17.75).f], "edit photo retouch")
reg(
    "image-off",
    C,
    [SQ().f, dot(16.5, 7.5).k, pl(3, 17, 7, 13, 11, 17).oo] + slash() + [pl(5, 17, 7, 15, 10, 18).k.fo],
    "photo hidden missing",
)
reg("camera-plus", C, [cam_body()] + mark("plus", 12, 13.5, cut=True), "photo capture lens")
for action in ("plus", "play"):
    reg(
        "video-" + action,
        C,
        [rect(2, 5.5, 14, 13, 3.25).f, rpoly([(16, 10), (21.5, 7), (21.5, 17), (16, 14)], [0, 1.5, 1.5, 0]).f]
        + mark(action, 9, 12, cut=True),
        "movie call recording",
    )
notes = [P("M8 17.5V7Q8 5.5 9.5 5.25L18.5 3.75Q20 3.5 20 5V10"), circ(5.25, 17.5, 2.75).f]
actions("music", notes, "plus heart", "song track audio playlist")
playlist = [line(3, 4.5, 21, 4.5), line(3, 10, 16, 10), line(3, 15.5, 10, 15.5), line(3, 21, 8, 21)]
actions("playlist", playlist, "play plus", "queue songs tracks")
actions("volume", [speaker()], "plus minus", "sound adjust speaker", 18, 12)
reg("volume-off", C, [T(speaker(), dx=4.5)] + slash(), "silent mute speaker")
reg(
    "play-pause",
    C,
    [tri(2, 4, 20, 12, (1, 1.25, 1)).f, line(15.5, 5, 15.5, 19), line(21, 5, 21, 19)],
    "toggle media playback",
)
reg("eject", C, [rpoly([(3, 15), (12, 3), (21, 15)], 1.5).f, line(4, 20, 20, 20)], "disc remove media")

reg(
    "closed-captions",
    C,
    [rect(2, 4, 20, 16, 3).f] + [P(f"M{x} 8h-1a3 3 0 0 0-3 3v2a3 3 0 0 0 3 3h1").k for x in (10, 18)],
    "cc subtitles accessibility",
)
keys = [rect(2, 4.5, 20, 15, 3).f]
for x in (8.5, 15.5):
    key = rect(x - 1, 4.5, 2, 8, 1)
    key._svg = f'<path d="{key.d}" fill="currentColor"/>'
    gap = rect(x - 1, 2, 2, 10.5, 1)
    keys.extend([key.oo, gap.k.fo, T(gap).h.fo, line(x, 12.5, x, 19.5).oo, line(x, 12.5, x, 21).k.fo])
reg("piano", C, keys, "keys keyboard instrument")
reg(
    "drum",
    C,
    [
        P("M3 11V17C3 22 21 22 21 17V11").oo,
        P("M3 11V17C3 22 21 22 21 17V11Z").f.fo,
        ell(12, 11, 9, 3).F.R,
        line(4, 3, 9, 5),
        line(20, 3, 15, 5),
    ],
    "percussion beat instrument",
)
reg(
    "equalizer",
    C,
    [line(x, 3, x, y - 2.5) for x, y in ((5, 9), (12, 15), (19, 10))]
    + [line(x, y + 2.5, x, 21) for x, y in ((5, 9), (12, 15), (19, 10))]
    + [rect(x - 2, y - 2.5, 4, 5, 1.5).f for x, y in ((5, 9), (12, 15), (19, 10))],
    "mix fader sound levels",
)
reg(
    "headphones-off",
    C,
    [
        P("M3.5 14V11.5a8.5 8.5 0 0 1 17 0V14"),
        rect(3.5, 12, 5, 8.5, 2.25).f,
        arc(18, 14.25, 2.5, 245, 360).oo,
        P("M20.5 14.5V17L15.5 12Q20.5 10.5 20.5 14.5Z").f.fo,
    ]
    + slash(),
    "mute sound disconnect",
)
reg(
    "mic-vocal",
    C,
    T([circ(12, 7, 5).f, rpoly([(9, 11), (15, 11), (14, 22), (10, 22)], 1).F.R], rot=40),
    "microphone sing karaoke",
)
reg(
    "gallery-horizontal",
    C,
    [rect(6, 4, 12, 16, 3).f, line(2, 7, 2, 17), line(22, 7, 22, 17)],
    "carousel photos swipe",
)
reg(
    "gallery-vertical",
    C,
    [rect(4, 6, 16, 12, 3).f, line(7, 2, 17, 2), line(7, 22, 17, 22)],
    "carousel photos scroll",
)
