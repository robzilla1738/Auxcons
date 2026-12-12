"""Health, home, tools and recreation."""

from kit import P, T, circ, dot, line, pl, rect, reg, rpoly


def add(name, tags, *parts):
    reg(name, "Life & Objects", parts, tags)


def cross(cx, cy, radius):
    return [line(cx - radius, cy, cx + radius, cy).k, line(cx, cy - radius, cx, cy + radius).k]


add(
    "medical-cross",
    "first aid pharmacy hospital health emergency",
    rpoly(
        [
            (8.5, 3),
            (15.5, 3),
            (15.5, 8.5),
            (21, 8.5),
            (21, 15.5),
            (15.5, 15.5),
            (15.5, 21),
            (8.5, 21),
            (8.5, 15.5),
            (3, 15.5),
            (3, 8.5),
            (8.5, 8.5),
        ],
        1.5,
    ).f,
)
add(
    "first-aid-kit",
    "doctor care health medical bag emergency",
    rect(2, 6, 20, 15, 3.5).f,
    P("M8 6V5a2.5 2.5 0 0 1 2.5-2.5h3A2.5 2.5 0 0 1 16 5V6"),
    cross(12, 13.5, 3.5),
)
add(
    "heartbeat",
    "pulse monitor vital signs ecg health",
    rect(2, 4, 20, 16, 3.5).f,
    pl(5, 12, 8, 12, 10.5, 7.75, 13.5, 16.25, 16, 12, 19, 12).k.R,
)
add(
    "medal",
    "winner prize sport competition reward",
    circ(12, 15, 6.5).f,
    dot(12, 15).k,
    pl(6.5, 11.536, 2.5, 3, 9, 3, 12, 8.5, 15, 3, 21.5, 3, 17.5, 11.536),
)
add(
    "basketball",
    "sport team court game",
    circ(12, 12, 10).f,
    line(2, 12, 22, 12).oo,
    line(12, 2, 12, 22).oo,
    line(0.5, 12, 23.5, 12).k.fo,
    line(12, 0.5, 12, 23.5).k.fo,
    [T(P("M5.5 4.401Q10 12 5.5 19.599"), rot=a).oo for a in (0, 180)],
    [T(P("M4 3Q11 12 4 21"), rot=a).k.R.fo for a in (0, 180)],
)

# Household essentials
add(
    "washing-machine",
    "laundry appliance clothes washer",
    rect(4, 2, 16, 20, 3.25).f,
    circ(12, 14, 4.5).k,
    dot(8, 5.75).k,
    line(12.5, 5.75, 16, 5.75).k,
)
add(
    "refrigerator",
    "fridge cold kitchen appliance freezer",
    rect(5, 2, 14, 20, 3).f,
    line(5, 10.25, 19, 10.25).oo,
    line(3.5, 10.25, 20.5, 10.25).k.fo,
    line(9, 6, 9, 6.75).k,
    line(9, 14, 9, 17).k,
)
add(
    "armchair",
    "furniture chair seating lounge",
    P("M5 10V7a3.5 3.5 0 0 1 3.5-3.5h7A3.5 3.5 0 0 1 19 7v3").oo,
    rect(5, 3.5, 14, 11, 3.5).f.fo,
    P("M2.5 12.5a2.5 2.5 0 0 1 5 0V15h9v-2.5a2.5 2.5 0 0 1 5 0V16a3 3 0 0 1-3 3h-13a3 3 0 0 1-3-3Z").F.R,
    line(6, 19, 6, 21.5),
    line(18, 19, 18, 21.5),
)
add(
    "lamp-floor",
    "standing light interior furniture",
    rpoly([(8, 2.5), (16, 2.5), (19, 11), (5, 11)], 1.5).f,
    line(12, 11, 12, 21.5),
    line(8, 21.5, 16, 21.5),
    line(17, 11, 17, 15),
)
add(
    "toolbox",
    "tools builder repair kit",
    rect(2, 6.5, 20, 14, 3).f,
    P("M8.5 6.5V5a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v1.5"),
    line(2, 13.5, 22, 13.5).oo,
    line(4.5, 13.5, 19.5, 13.5).k.fo,
    [line(x, 10.75, x, 16.25).k for x in (8, 16)],
)
add(
    "flower-pot",
    "plant gardening grow houseplant",
    rpoly([(5.5, 13), (18.5, 13), (17, 21.5), (7, 21.5)], 1.25).f,
    line(12, 10, 12, 13),
    P("M12 10Q4 10 4 3Q12 3 12 10Z").f,
    P("M12 10Q12 3 20 3Q20 10 12 10Z").f,
)
