"""Commerce, payments, shipping and account security."""

from kit import P, T, arc, circ, dot, flipx, line, pl, rect, reg, rpoly
from icons._shared import CI
from icons._marks import mark
from icons.h_commerce import TICKET, badge_shape, shield

C = "Commerce & Security"


def add(name, tags, *parts):
    reg(name, C, parts, tags)


def centre(action, y=12, scale=1):
    return mark(action, 12, y, scale, cut=True)


def disabled(parts):
    return [*parts, line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O]


def dollars(y=12):
    return T(
        [P("M14.75 8H11a2 2 0 0 0 0 4h2a2 2 0 0 1 0 4H9").k, line(12, 6, 12, 8).k, line(12, 16, 12, 18).k],
        dy=y - 12,
    )


# Currency symbols and exchange
add(
    "indian-rupee",
    "inr rupees price currency money",
    line(6, 4, 18, 4),
    line(6, 8.5, 18, 8.5),
    P("M10 4a4.5 4.5 0 0 1 0 9H7l8 7"),
)
add(
    "currency-exchange",
    "money conversion foreign swap forex",
    circ(7.25, 7.25, 4.75).f,
    circ(16.75, 16.75, 4.75).f,
    P("M16 3Q21 3 21 8"),
    pl(18, 6, 21, 8, 22, 5),
    P("M8 21Q3 21 3 16"),
    pl(2, 19, 3, 16, 6, 18),
)
add("circle-dollar-sign", "price money usd coin paid", CI().f, dollars())
add(
    "circle-percent",
    "discount offer interest rate",
    CI().f,
    line(8, 16, 16, 8).k,
    dot(8.25, 8.25).k,
    dot(15.75, 15.75).k,
)
add(
    "circle-euro",
    "eur coin money currency europe",
    CI().f,
    P("M15.5 7.5A5.25 5.25 0 1 0 15.5 16.5").k,
    line(7, 12, 13.5, 12).k,
)
add("badge", "seal certificate sticker award rosette", badge_shape().f)
for action, tags in {
    "x": "rejected invalid",
    "alert": "attention warning",
    "star": "premium award featured",
}.items():
    add("badge-" + action, "seal certification status " + tags, badge_shape().f, centre(action, scale=1.18))


# Goods, sales and fulfilment
def bag():
    return [
        rpoly([(5, 7), (19, 7), (20, 21.5), (4, 21.5)], [1.75, 1.75, 3, 3]).f,
        P("M8.5 7V6a3.5 3.5 0 0 1 7 0v1"),
    ]


for action, tags in {"plus": "add purchase", "check": "paid complete", "heart": "wishlist favorite"}.items():
    add("shopping-bag-" + action, "retail shop buy cart " + tags, bag(), centre(action, 14.25))


def cart():
    return [
        P("M2 2.5H4C5 2.5 5.25 3.25 5.5 4.5"),
        rpoly([(5.5, 4.5), (22, 4.5), (20, 15), (7.5, 15)], [0, 1.75, 1.75, 0]).f,
        circ(9.5, 20, 1.75).f,
        circ(18, 20, 1.75).f,
    ]


for action, tags in {
    "plus": "add item",
    "minus": "remove item",
    "check": "checkout purchase",
    "x": "cancel empty",
}.items():
    add(
        "shopping-cart-" + action,
        "store basket shop " + tags,
        cart(),
        mark(action, 13.75, 9.75, 0.75, cut=True),
    )
add("ticket-check", "pass event valid confirmed admission", P(TICKET).f, centre("check", scale=1.25))
add(
    "ticket-percent",
    "coupon promo discount code",
    P(TICKET).f,
    line(9, 15, 15, 9).k,
    dot(9, 9).k,
    dot(15, 15).k,
)


def packing_flaps():
    left = rpoly([(4.5, 6.5), (12, 10), (9.5, 14), (2, 10.5)], [0, 0, 1, 1])
    return [left.f, flipx(left)]


add(
    "package-open",
    "box shipping unboxing parcel inventory",
    P("M4.5 11.667V16.5Q4.5 18 6 18.7L12 21.5L18 18.7Q19.5 18 19.5 16.5V11.667").oo,
    P("M4.5 10V16.5Q4.5 18 6 18.7L12 21.5L18 18.7Q19.5 18 19.5 16.5V10Z").f.fo,
    line(12, 10, 12, 21.5).oo,
    line(12, 14, 12, 19.25).k.fo,
    pl(4.5, 6.5, 12, 3, 19.5, 6.5).oo,
    pl(7.5, 5.1, 12, 3, 16.5, 5.1).fo,
    [T(el).G.R.fo for el in packing_flaps()],
    packing_flaps(),
)
add(
    "briefcase-business",
    "work job career office portfolio",
    rect(2, 6.5, 20, 14.5, 3.25).f,
    P("M8 6.5V5a2.25 2.25 0 0 1 2.25-2.25h3.5A2.25 2.25 0 0 1 16 5v1.5"),
    line(7.5, 6.5, 7.5, 21).oo,
    line(16.5, 6.5, 16.5, 21).oo,
    line(7.5, 9, 7.5, 18.5).k.fo,
    line(16.5, 9, 16.5, 18.5).k.fo,
)


# Receipts and cards
def receipt():
    points = [(4.5, 2.5), (19.5, 2.5), (19.5, 21.5), (15.75, 19.5), (12, 21.5), (8.25, 19.5), (4.5, 21.5)]
    return rpoly(points, [3, 3, 0.75, 0.75, 0.75, 0.75, 0.75]).f


add("receipt-dollar-sign", "invoice payment bill usd cost", receipt(), dollars(11.25))
add(
    "receipt-percent",
    "bill sale discount tax vat",
    receipt(),
    line(8.5, 15, 15.5, 8).k,
    dot(8.75, 8.25).k,
    dot(15.25, 14.75).k,
)
add("receipt-check", "bill purchase expense paid approved", receipt(), centre("check", 11.5, 1.25))


def card_corner():
    return [
        P(
            "M10.5 19H5.25A3.25 3.25 0 0 1 2 15.75V8.25A3.25 3.25 0 0 1 5.25 5H18.75A3.25 3.25 0 0 1 22 8.25V10.5"
        ).oo,
        P(
            "M10.5 19H5.25A3.25 3.25 0 0 1 2 15.75V8.25A3.25 3.25 0 0 1 5.25 5H18.75A3.25 3.25 0 0 1 22 8.25V10.5H18A7.5 7.5 0 0 0 10.5 18Z"
        ).f.fo,
        line(2, 9.25, 22, 9.25).oo,
        line(4.5, 9.25, 19.5, 9.25).k.fo,
    ]


for action, tags in {
    "plus": "add new",
    "lock": "secure freeze",
    "check": "paid approved",
    "x": "declined expired",
}.items():
    add("credit-card-" + action, "debit payment billing " + tags, card_corner(), mark(action))
add(
    "credit-card-off",
    "disabled payment method",
    disabled([rect(2, 5, 20, 14, 3.25).f, line(2, 10, 22, 10).oo, line(4.5, 10, 19.5, 10).k.fo]),
)
add("contactless", "nfc tap wireless payment", [arc(1, 12, r, -30, 30) for r in (5.5, 10, 14.5, 19)])
add(
    "banknote-stack",
    "cash bills money notes",
    rect(3, 3.5, 18, 12.5, 3).f,
    circ(12, 9.75, 2.75).h,
    line(5, 20, 19, 20),
)
add(
    "money-bag",
    "finance budget investment savings cash payout",
    P(
        "M8 7L6.5 3.75Q5.923 2.5 7.5 2.5H16.5Q18.077 2.5 17.5 3.75L16 7C23 13 23 21.5 16.5 21.5H7.5C1 21.5 1 13 8 7Z"
    ).f,
    line(8, 7, 16, 7).oo,
    line(9, 7, 15, 7).k.fo,
    circ(12, 14.75, 2.75).h,
)

# Security
for action, tags in {
    "plus": "add protection",
    "minus": "remove",
    "lock": "private encrypted",
    "heart": "health insurance trust",
}.items():
    add("shield-" + action, "security safety " + tags, shield().f, centre(action, 11.5))
add(
    "shield-half",
    "defense privacy partial protection",
    shield().oo,
    line(12, 2.633, 12, 21.5).oo,
    P("M12 2.633V21.5C7.1 19.75 4 16.25 4 11.5V6.88A2 2 0 0 1 5.3 5.01L11.3 2.76A2 2 0 0 1 12 2.633Z").f.fo,
    P("M12 2.633Q12.36 2.633 12.7 2.76L18.7 5.01A2 2 0 0 1 20 6.88V11.5C20 16.25 16.9 19.75 12 21.5").fo,
)


def padlock():
    return [P("M7.5 9.5V7a4.5 4.5 0 0 1 9 0v2.5"), rect(4, 9.5, 16, 12, 3.25).f]


add("lock-check", "privacy access verified secure", padlock(), centre("check", 15.5, 0.95))
add("lock-off", "insecure no protection access", disabled(padlock()))
add(
    "keyhole",
    "access secure private secret",
    P("M9 12.5a5.5 5.5 0 1 1 6 0L17 20Q17.333 21.25 16 21.25H8Q6.667 21.25 7 20Z").f,
)
add(
    "cctv",
    "security camera surveillance monitor",
    T(
        [rect(3, 5, 14, 9, 2.25).f, pl(17, 8, 21, 7, 21, 12, 17, 11).oo, P("M17 8L21 7V12L17 11Z").f.fo],
        dx=-0.25,
        dy=0.25,
        rot=18,
    ),
    P("M11.132 14.152V16A3.5 3.5 0 0 1 7.632 19.5H3"),
    line(3, 17, 3, 22),
)
