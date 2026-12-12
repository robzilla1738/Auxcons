"""Food, drinks and fresh produce."""

from kit import *
from icons._shared import *
from icons.d_comms import _hit

C = "Life & Objects"


def add(name, tags, *parts):
    reg(name, C, parts, tags)


# Beverages
add(
    "tea",
    "drink cup saucer cafe hot",
    P("M2.5 8.5H17.5V10A7.5 7.5 0 0 1 2.5 10Z").f,
    P("M17.5 9H19a2.75 2.75 0 0 1 0 5.5h-3"),
    line(4, 21, 18, 21),
    P("M10 2.5Q8 3.75 10 5"),
)
add(
    "glass-water",
    "drink hydrate tumbler",
    rpoly([(4.5, 3), (19.5, 3), (17.5, 21), (6.5, 21)], [1, 1, 2, 2]).f,
    P("M5.389 11C10 8 14 14 18.611 11").oo,
    P("M8 11Q10 10 12 11T16 11").k.fo,
)
add(
    "cocktail",
    "martini glass drink bar",
    rpoly([(2.25, 4), (21.75, 4), (12, 14.5)], [1.25, 1.25, 1.5]).f,
    line(12, 13.79, 12, 21),
    line(7.5, 21, 16.5, 21),
    dot(12, 8).k,
)
add(
    "beer",
    "drink pint mug bar ale",
    rect(3, 4, 14, 17, 3).f,
    P("M17 8H19A3 3 0 0 1 22 11V14A3 3 0 0 1 19 17H17"),
    line(3, 8, 17, 8).oo,
    line(5.5, 8, 14.5, 8).k.fo,
    line(7.5, 12, 7.5, 17).k,
    line(12.5, 12, 12.5, 17).k,
)
add(
    "cup-soda",
    "drink juice straw takeaway",
    rpoly([(5, 8), (19, 8), (17.5, 21.5), (6.5, 21.5)], [0, 0, 2, 2]).f,
    line(3.5, 8, 20.5, 8),
    P("M12 8V5a2 2 0 0 1 2-2h3"),
    line(10, 13, 14, 13).k,
)
add(
    "milk",
    "dairy carton drink",
    rpoly([(5, 8), (8, 2.5), (16, 2.5), (19, 8), (19, 21.5), (5, 21.5)], [1, 1.25, 1.25, 1, 2.5, 2.5]).f,
    line(5, 8.5, 19, 8.5).oo,
    line(3, 8.5, 21, 8.5).k.fo,
    P("M12 12.5C11 13.5 9.75 14.5 9.75 15.75a2.25 2.25 0 0 0 4.5 0C14.25 14.5 13 13.5 12 12.5Z").k,
)
add(
    "wine-bottle",
    "drink glass alcohol cellar",
    P(
        "M9.5 2.5H14.5V7C14.5 9 18 9 18 13V19A2.5 2.5 0 0 1 15.5 21.5H8.5A2.5 2.5 0 0 1 6 19V13"
        "C6 9 9.5 9 9.5 7Z"
    ).f,
    line(6, 13.5, 18, 13.5).oo,
    line(6, 18, 18, 18).oo,
    line(4, 13.5, 20, 13.5).k.fo,
    line(4, 18, 20, 18).k.fo,
)
add(
    "coffee-bean",
    "espresso cafe roast caffeine",
    T(ell(12, 12, 7.75, 10.5), rot=40).f,
    T(P("M12 1.5C3 10 21 14 12 22.5"), rot=40).oo,
    T(P("M12 5C5 11 19 13 12 19"), rot=40).k.fo,
)

# Bakery and sweets
add(
    "bread",
    "toast loaf slice bakery sandwich breakfast",
    P("M5 12C0 10 2 3 8 3H16C22 3 24 10 19 12V19A2 2 0 0 1 17 21H7A2 2 0 0 1 5 19Z").f,
    dot(9, 9).k,
    dot(14, 13).k,
)
pastry = P("M3 19C1 11 5 5 12 5S23 11 21 19L16 16Q12 13.6 8 16Z")
seam = line(8, 16, *_hit(pastry, (8, 16), (6.5, 6.5)))
add(
    "croissant",
    "pastry bakery french breakfast",
    pastry.f,
    seam.oo,
    flipx(seam).oo,
    line(8, 18, 6, 4).k.R.fo,
    line(16, 18, 18, 4).k.R.fo,
)
add(
    "sandwich",
    "toast lunch deli food",
    rpoly([(2, 14), (12, 3), (22, 14), (22, 20), (2, 20)], [1.5, 1.75, 1.5, 2.5, 2.5]).f,
    line(2, 14.75, 22, 14.75).oo,
    line(0, 14.75, 24, 14.75).k.fo,
    line(11, 9, 13.5, 11.5).k,
)
add(
    "cheese",
    "dairy wedge swiss food",
    P("M3 10L17 4Q21 5 21 10V18A2 2 0 0 1 19 20H5A2 2 0 0 1 3 18Z").f,
    line(3, 10, 21, 10).oo,
    line(6, 10, 18, 10).k.fo,
    dot(8, 14.5).k,
    dot(15.5, 16).k,
)
add(
    "donut",
    "doughnut dessert pastry sweet",
    CI().f,
    circ(12, 12, 3.5).oo,
    circ(12, 12, 3.5).h.fo,
    line(6.5, 8.5, 8, 6.75).k,
    line(14, 5.75, 15.5, 6.75).k,
    line(17.75, 15, 18.75, 13.5).k,
    line(9, 18, 10.5, 18.5).k,
)
sweet = [
    rect(7.5, 7.5, 9, 9, 3.5).f,
    rpoly([(7.5, 12), (2, 7.5), (2, 16.5)], [0, 1, 1]).f,
    rpoly([(16.5, 12), (22, 7.5), (22, 16.5)], [0, 1, 1]).f,
]
add("candy", "sweet wrapper treat sugar", T(sweet, sx=1.08, rot=-45))
add(
    "popsicle",
    "ice pop frozen dessert summer",
    P("M6 16V8a6 6 0 0 1 12 0V16Z").f,
    P("M10 16V20a2 2 0 0 0 4 0V16"),
    line(10, 8, 10, 12).k,
    line(14, 8, 14, 12).k,
)
add(
    "cupcake",
    "dessert muffin bakery sweet",
    P("M6 12C2.5 12 2.5 6 6 6C9 6 11 4 12 2Q16 3 17 6C21 6 21 12 18 12Z").f,
    rpoly([(5, 12), (19, 12), (17, 21.5), (7, 21.5)], [0, 0, 2, 2]).F.R,
)

# Meals
bowl = P("M2.5 11H21.5A9.5 9.5 0 0 1 2.5 11Z")
add(
    "soup",
    "hot bowl broth dinner",
    T(bowl).f,
    [P(f"M{x} 3.5C{x - 2} 5 {x + 2} 6 {x} 7.5") for x in (7, 12, 17)],
)
add(
    "salad",
    "vegetables bowl lunch healthy",
    P("M4 11V6Q10 6 11 11"),
    P("M9 7.25Q12 3 16 3L15.75 8"),
    P("M12 11Q15 7 20 7V11"),
    T(bowl).f,
)
add(
    "bowl-noodles",
    "ramen chopsticks asian food meal",
    T(bowl).f,
    line(10, 11, 16, 3),
    line(14, 11, 21, 4),
    line(7, 11, 7, 14).oo,
    line(7, 9, 7, 14).k.R.fo,
)
add(
    "serving-dome",
    "cloche covered dish tray room service restaurant",
    P("M3 16a9 9 0 0 1 18 0Z").f,
    line(12, 3, 12, 7),
    line(10, 3, 14, 3),
    line(2, 20, 22, 20),
    P("M7 13Q7.5 11.5 9 11").k,
)

# Fresh produce
add(
    "banana",
    "fruit tropical potassium food",
    P("M3 14C10 17 16 12 16 5L15 3H19V5C25 17 12 27 3 17Z").f,
    P("M11 17.75Q15 17 17.25 12.25").k,
)
add(
    "grapes",
    "fruit vine bunch wine",
    [
        circ(x, y, 2.125).f
        for x, y in ((4.5, 6.75), (12, 6.75), (19.5, 6.75), (8.25, 13.25), (15.75, 13.25), (12, 19.75))
    ],
    P("M12 4.625Q13 2 16 2"),
)
add(
    "mushroom",
    "fungus vegetable food",
    P("M2 12A10 10 0 0 1 22 12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2Z").f,
    P("M9 14L8 19Q7.4 22 12 22T16 19L15 14").oo,
    rect(8, 14, 8, 8, 3).F.fo,
    dot(8, 9).k,
    dot(14.5, 6.5).k,
)
add(
    "citrus",
    "lemon lime orange fruit slice",
    CI().f,
    circ(12, 12, 6.5).oo,
    [T(line(12, 5.5, 12, 18.5), rot=a).oo for a in (0, 60, 120)],
    [
        T(
            P(
                "M10.25 6.5Q12 5.75 13.75 6.5Q14.5 6.875 14 7.625L12.625 10Q12 11 11.375 10L10 7.625Q9.5 6.875 10.25 6.5Z"
            ),
            rot=a,
        ).h.fo
        for a in range(0, 360, 60)
    ],
)
add(
    "pear",
    "fresh fruit food",
    P("M12 6C16 6 14.5 9.5 18 13C22 17 18.5 22 12 22S2 17 6 13C9.5 9.5 8 6 12 6Z").f,
    P("M12 6Q12 2 16 2"),
    P("M7.5 16Q7.5 18 10 18.5").k,
)
melon = P("M2 8H22A10 10 0 0 1 2 8Z")
add(
    "watermelon",
    "fruit summer food melon",
    T(
        [melon.f, arc(12, 8, 7, 0, 180).oo, arc(12, 8, 7, 15, 165).k.fo, dot(12, 11.5).k],
        dx=1.25,
        dy=1,
        rot=-30,
    ),
)
add(
    "strawberry",
    "berry fruit sweet food",
    P("M4 11C4 5 20 5 20 11C20 15 15 21.5 12 21.5S4 15 4 11Z").f,
    P("M7 3Q11 3 12 6.5Q13 3 17 3"),
    dot(9, 11.5).k,
    dot(15, 11.5).k,
    dot(12, 15.5).k,
)
add(
    "avocado",
    "fruit healthy food guacamole",
    T(
        [P("M12 2C16 2 19.5 11.5 19.5 14.5a7.5 7.5 0 0 1-15 0C4.5 11.5 8 2 12 2Z").f, circ(12, 14.5, 3.75).k],
        rot=35,
    ),
)
aubergine = P("M12 5C10 12 4 10 3 16C2 22 9 23 14 19C18 15.8 19.8 11 19 7Q18 2 12 5Z")
leaf = _hit(aubergine, (13, 11), (19, 9))
add(
    "eggplant",
    "aubergine vegetable produce",
    aubergine.f,
    line(19, 7, 21.5, 3.5),
    P("M12 5Q13 11 %g %g" % leaf).oo,
    P("M11 3Q13 11 21 8").k.R.fo,
)
add(
    "pineapple",
    "tropical fruit food",
    rect(5, 7.5, 14, 14.5, 6).f,
    P("M7 3Q12 4 12 7.5Q12 4 17 3"),
    line(12, 2, 12, 7.5),
    line(9, 12, 15, 18).k,
    line(15, 12, 9, 18).k,
)
