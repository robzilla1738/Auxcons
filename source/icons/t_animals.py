"""Small animal portraits and profiles for pets, wildlife and nature."""

from kit import P, circ, dot, line, pl, reg

C = "Life & Objects"


def eyes(y, spacing):
    return [dot(x, y).k for x in (12 - spacing / 2, 12 + spacing / 2)]


def muzzle(y):
    return pl(10.75, y, 12, y + 1, 13.25, y).k


reg(
    "cat",
    C,
    [
        P(
            "M3 12.5V4.5Q3 2.5 4.75 3.5L9 6Q12 5 15 6L19.25 3.5Q21 2.5 21 4.5V12.5"
            "C21 18 17 21 12 21S3 18 3 12.5Z"
        ).f,
        eyes(11.5, 8),
        muzzle(15),
    ],
    "pet kitten kitty feline",
)

reg(
    "dog",
    C,
    [
        P(
            "M5 14C1 14 1.5 9 4 5Q5.25 3 8 4Q12 5.5 16 4Q18.75 3 20 5"
            "C22.5 9 23 14 19 14C19 18 16 21 12 21S5 18 5 14Z"
        ).f,
        line(5, 14, 6.5, 8).oo,
        line(19, 14, 17.5, 8).oo,
        line(4.5, 16, 6.5, 8).k.R.fo,
        line(19.5, 16, 17.5, 8).k.R.fo,
        eyes(11, 6),
        muzzle(15),
    ],
    "pet puppy canine hound",
)

reg(
    "rabbit",
    C,
    [
        P(
            "M5 11C1.25 1 7 0 9.5 5L11 8H13L14.5 5C17 0 22.75 1 19 11"
            "C22.75 16.25 18.75 22 12 22S1.25 16.25 5 11Z"
        ).f,
        eyes(14.25, 8),
        muzzle(17),
    ],
    "pet hare bunny easter",
)

reg(
    "bear",
    C,
    [
        P(
            "M4 9C-.75 5 5.25-.75 9 4.75Q12 4 15 4.75C18.75-.75 24.75 5 20 9C24 16 19 21.5 12 21.5S0 16 4 9Z"
        ).f,
        eyes(11.25, 8),
        muzzle(14.75),
        line(12, 15.75, 12, 17.5).k,
    ],
    "teddy cub wildlife grizzly",
)

reg(
    "pig",
    C,
    [
        P("M4 10Q.5 2.5 8 5Q12 3 16 5Q23.5 2.5 20 10C23.5 16 19.5 21 12 21S.5 16 4 10Z").f,
        eyes(9.25, 8),
        P("M10 12.75H14A2.5 2.5 0 0 1 14 17.75H10A2.5 2.5 0 0 1 10 12.75Z").oo,
        P("M10 12.25H14A3 3 0 0 1 14 18.25H10A3 3 0 0 1 10 12.25Z").h.fo,
        dot(10, 15.25).fo,
        dot(14, 15.25).fo,
    ],
    "piglet farm hog snout",
)

reg(
    "owl",
    C,
    [
        P("M2.5 12V2.75L7 5Q12 4 17 5L21.5 2.75V12A9.5 9.5 0 0 1 2.5 12Z").f,
        circ(8, 10.5, 2.25).oo,
        circ(16, 10.5, 2.25).oo,
        circ(8, 10.5, 2.25).h.fo,
        circ(16, 10.5, 2.25).h.fo,
        pl(11, 15.5, 12, 17, 13, 15.5).k,
    ],
    "bird nocturnal wisdom wildlife",
)

reg(
    "bird",
    C,
    [
        P(
            "M2.25 16.5Q7 14.5 8.75 8.25C10.75 1 16.75 1.25 19 6L22 8L19 10"
            "C19 16 16 18.25 10.5 18.25Q5 18.25 2.25 16.5Z"
        ).f,
        dot(14.75, 7.25).k,
        P("M14 11.75Q13 14 10 14.25").k,
        line(11, 18.244, 11, 21.75),
        line(15, 17.508, 15, 21.75),
    ],
    "songbird sparrow tweet chirp",
)

reg(
    "turtle",
    C,
    [
        P("M2 15.5C2 3.5 15 3.5 15 15.5Z").f,
        P("M6 11.75Q8.5 9 11 11.75").k,
        P("M15 15.5C20.25 15.5 22 12.5 22 9A2.5 2.5 0 0 0 17 9V10Q17 11.5 14.421 11.5").oo,
        P("M15 15.5C20.25 15.5 22 12.5 22 9A2.5 2.5 0 0 0 17 9V10Q17 11.5 14 11.5Z").f.fo,
        line(6, 15.5, 4.5, 19),
        line(12, 15.5, 13.5, 19),
    ],
    "tortoise reptile slow shell",
)

reg(
    "butterfly",
    C,
    [
        P(
            "M12 9C8.5 3.5 2 1.25 2 6.5Q2 12 6 13C-.5 19.5 8.5 25 12 16"
            "C15.5 25 24.5 19.5 18 13Q22 12 22 6.5C22 1.25 15.5 3.5 12 9Z"
        ).f,
        line(12, 9, 12, 16).oo,
        line(12, 7, 12, 13).k.R.fo,
    ],
    "insect wings nature garden",
)

reg(
    "snail",
    C,
    [
        P("M2 19.5H15.5Q21.5 19.5 21.5 13.5V11A2.75 2.75 0 0 0 16 11V12Q16 15 13 15H6.5Q2 15 2 19.5Z").f,
        line(17.375, 8.619, 16, 4.5),
        line(20.125, 8.619, 21.75, 4.5),
        P("M5 15A5.25 5.25 0 1 1 10 15").oo,
        circ(7.5, 10.3835, 5.25).f.fo,
        P("M7 10C9 9.25 10.5 12.25 7.5 15").k,
    ],
    "slow shell garden mollusk",
)

reg(
    "whale",
    C,
    [
        P(
            "M2 14C2 6.5 11 6 14 12Q15 14 17.5 14Q15.5 11 16.25 7.5L19.125 9.5L22 7.5"
            "C22 18 17 20.5 10 20.5Q2 20.5 2 14Z"
        ).f,
        dot(7, 13.75).k,
        P("M4 3Q6 3 7.5 5.25Q9 3 11 3M7.5 5.25V7.895"),
    ],
    "ocean sea mammal water splash",
)

reg(
    "octopus",
    C,
    [
        P(
            "M4.5 11C4.5 .5 19.5 .5 19.5 11C19.5 13 19 15 21.75 16.25"
            "Q20 19 16.5 17Q15.5 23 12 19Q8.5 23 7.5 17Q4 19 2.25 16.25C5 15 4.5 13 4.5 11Z"
        ).f,
        eyes(11.5, 7),
    ],
    "sea ocean squid tentacles marine",
)
