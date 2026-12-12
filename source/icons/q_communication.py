"""Mail actions, conversations, call controls, accounts and reactions."""

from kit import *
from icons._shared import *
from icons._marks import mark
from icons.d_comms import bci, bsq, handset

C = "Communication"


def actions(prefix, body, names, tags, x=18, y=18):
    for name in names.split():
        reg(f"{prefix}-{name}", C, body + mark(name, x, y), tags)


# Reserve a circular bay for the action while keeping the envelope flap intact.
mail = "M22 11.25v-4.5A3.25 3.25 0 0 0 18.75 3.5H5.25A3.25 3.25 0 0 0 2 6.75v8.5a3.25 3.25 0 0 0 3.25 3.25h5"
envelope = [
    P(mail).oo,
    P(mail + "A7.8 7.8 0 0 1 22 11.25Z").f.fo,
    rpoly([(2, 6.75), (12, 10.75), (22, 6.75)], 1.5, closed=False).oo,
    rpoly([(5, 7.95), (12, 10.75), (19, 7.95)], 1.5, closed=False).k.fo,
]
actions("mail", envelope, "x alert search dot lock star", "email envelope inbox")
reg("mail-pen", C, envelope + [pencil_badge(18, 17.75).f], "email compose draft edit")
reg(
    "mail-open-text",
    C,
    [
        P("M2.5 9V18A3 3 0 0 0 5.5 21h13a3 3 0 0 0 3-3V9L12 14Z").f,
        P("M5.5 10.579V5A2 2 0 0 1 7.5 3h9a2 2 0 0 1 2 2v5.579"),
        line(9.5, 7.5, 14.5, 7.5),
    ],
    "letter newsletter email",
)
reg(
    "mailbox",
    C,
    [
        P("M2 18V9a4.5 4.5 0 0 1 4.5-4.5h11A4.5 4.5 0 0 1 22 9v9Z").f,
        line(11, 9, 11, 18).oo,
        arc(6.5, 9, 4.5, -90, 0).oo,
        line(11, 5.75, 11, 20).k.fo,
        pl(15, 13.5, 15, 8.5, 18.5, 8.5).k,
    ],
    "postal service letter",
)
reg(
    "send-horizontal",
    C,
    [
        rpoly([(2, 3), (22.5, 12), (2, 21), (6, 12)], [1.5, 1, 1.5, 1]).f,
        line(5.906, 12, 13, 12).oo,
        line(3, 12, 13, 12).k.fo,
    ],
    "plane message submit",
)

for kind, bubble, x, y, names in (
    ("square", bsq, 12, 10.5, "check x heart code"),
    ("circle", bci, 12.25, 11.5, "plus text"),
):
    prefix = f"message-{kind}"
    for name in names.split():
        reg(f"{prefix}-{name}", C, [bubble().f] + mark(name, x, y, cut=True), "chat comment bubble")
    reg(
        f"{prefix}-voice",
        C,
        [bubble().f]
        + [
            e.k
            for e in T([line(8, 11, 8, 13), line(12, 8.5, 12, 15.5), line(16, 10, 16, 14)], x - 12, y - 12)
        ],
        "chat comment bubble",
    )
    reg(
        f"{prefix}-off",
        C,
        [bubble().f, line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O],
        "mute chat disable replies",
    )

reg(
    "message-square-question",
    C,
    [
        T(bsq(), sy=1.13).f,
        P("M9.5 8.25C9.5 5.25 14.5 5.25 14.5 8.25C14.5 10 12 10 12 11.25").k,
        dot(12, 14.75).k,
    ],
    "help faq question chat",
)
reg(
    "message-square-pen",
    C,
    [bsq().f, pencil_badge(12, 10.5).k, pencil_badge(12, 10.5).h.fo],
    "compose edit message write",
)
reg(
    "messages-circle",
    C,
    [
        arc(15, 10, 7, 214, 408).oo,
        circ(15, 10, 7).f.fo,
        P("M3.5 15.5C.5 10 4.5 7 9 7a7 7 0 0 1 0 14q-1.5 0-3-1L2.5 21Z").F.R,
    ],
    "conversation chat thread",
)

actions("phone", [handset().f], "pause", "call contact telephone", 17.5, 7)
reg(
    "phone-forwarded",
    C,
    [handset().f, P("M13.5 11a4 4 0 0 1 4-4H22"), pl(19, 4, 22, 7, 19, 10)],
    "call transfer redirect",
)
reg(
    "phone-end",
    C,
    [
        P(
            "M2 14C2 4 22 4 22 14V15.5A1.5 1.5 0 0 1 20.5 17H17a1.5 1.5 0 0 1-1.5-1.5V12"
            "Q12 10.5 8.5 12v3.5A1.5 1.5 0 0 1 7 17H3.5A1.5 1.5 0 0 1 2 15.5Z"
        ).f
    ],
    "hang up decline telephone",
)
reg(
    "dialpad",
    C,
    [dot(x, y) for x in (5.5, 12, 18.5) for y in (3, 9, 15)] + [dot(12, 21)],
    "phone keypad numbers dial",
)

account = [circ(7.75, 8, 3.75).f] + user_torso(2, 13.5, 14.75, 20.5, 5, 1.65)
actions("user", account, "lock alert", "person account profile member", 18, 9)
reg("user-heart", C, account + mark("heart", 18.25, 11, 0.92), "favorite person profile")
reg("user-more", C, account + [dot(x, 11.5) for x in (13.75, 17.625, 21.5)], "account options profile more")
reg(
    "user-shield",
    C,
    account + [rpoly([(14.5, 6), (18, 4.5), (21.5, 6), (21.5, 11), (18, 14), (14.5, 11)], 1).f],
    "person admin security",
)
reg(
    "user-off",
    C,
    person() + [line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O],
    "guest disabled anonymous profile",
)
reg(
    "contact-card",
    C,
    [
        rect(2, 4, 20, 16, 3.25).f,
        circ(8.5, 10, 2.25).k,
        P("M5.25 16.5a3.5 2 0 0 1 6.5 0").k,
        line(14, 10, 18.5, 10).k,
        line(14, 14, 17, 14).k,
    ],
    "vcard address business profile",
)

reg("face-surprised", C, face() + [circ(12, 15, 2.5).k], "emoji reaction mood")
for mood, eyes, mouth in (
    ("wink", [dot(8.5, 9.5), line(14, 9.5, 17, 9.5)], P("M8 14Q12 20 16 14")),
    ("angry", [line(7, 8, 10, 10), line(14, 10, 17, 8)], P("M8 16.5Q12 12 16 16.5")),
    ("laughing", [P("M6.5 10q2-3 4 0"), P("M13.5 10q2-3 4 0")], P("M7.5 14a5 4 0 0 0 9 0")),
):
    reg("face-" + mood, C, [CI().f] + [p.k for p in eyes + [mouth]], "emoji reaction mood")
