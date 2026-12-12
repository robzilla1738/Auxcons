"""Scheduling, timekeeping and forecasts."""

from kit import P, T, arc, circ, dot, line, pl, rect, reg
from icons._marks import mark
from icons._shared import CI, cloud_el
from icons.i_places import calendar, pcloud
from icons.n_add_files_dev import _cal_trim

C = "Weather, Places & Time"


def add(name, tags, *parts):
    reg(name, C, parts, tags)


def silent(shape):
    return [shape, line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O]


# A clean lower panel for the taller event symbols.
def planner():
    return [
        rect(3, 4, 18, 17.5, 3.25).f,
        [line(x, 2, x, 6).oo for x in (8, 16)],
        [line(x, 2, x, 4.5).fo for x in (8, 16)],
    ]


for action, tags in {
    "heart": "birthday anniversary favorite",
    "star": "special important featured",
    "alert": "reminder deadline overdue",
}.items():
    add("calendar-" + action, "event date schedule " + tags, planner(), mark(action, 12, 13.75, 1.15, True))

add("calendar-search", "date find lookup event", _cal_trim(), mark("search"))
add("calendar-lock", "private event reserved booked", _cal_trim(r=7.6), mark("lock"))
add(
    "calendar-off",
    "unavailable no date disabled booking",
    silent([planner()[0], line(16, 2, 16, 6).oo, line(16, 2, 16, 4.5).fo]),
)
add(
    "calendar-range",
    "period stay span duration",
    calendar(),
    line(7, 14, 12, 14).k,
    line(12, 17.75, 17, 17.75).k,
)
add(
    "calendar-week",
    "month week schedule",
    calendar(),
    line(7, 14, 17, 14).k,
    [dot(x, 17.75).k for x in (7, 12, 17)],
)
add("calendar-day", "today date event current", calendar(), circ(12, 15.75, 2.25).h)
add(
    "calendar-list",
    "agenda meetings schedule",
    planner(),
    [[dot(7, y).k, line(11, y, 17, y).k] for y in (11, 16.25)],
)


def timer():
    return [
        circ(12, 13.5, 8.5).f,
        line(12, 2.5, 12, 5),
        line(9, 2.5, 15, 2.5),
        line(18.01, 7.49, 19.75, 5.75),
    ]


for action, tags in {"play": "start resume", "pause": "stop hold"}.items():
    add("timer-" + action, "stopwatch countdown " + tags, timer(), mark(action, 12, 13.5, 1.1, True))

add("timer-off", "stopwatch disabled no timeout", silent(timer()[:3]))
add(
    "timer-reset",
    "restart countdown time",
    arc(12, 13.5, 8.25, -120, 198),
    pl(8.5, 11, 4.154, 10.951, 4.154, 6.5),
    line(12, 2, 12, 5.25),
    pl(12, 9.5, 12, 13.5, 15, 15.25),
)
add("clock-off", "disabled no time", silent([CI().f, pl(12, 5.5, 12, 12, 7.5, 14.75).k.R]))
add(
    "clock-countdown",
    "elapsed duration time remaining",
    arc(12, 12, 9.5, -90, 180),
    [dot(x, y) for x, y in [(3.77, 7.25), (7.25, 3.77)]],
    pl(12, 6.5, 12, 12, 16, 14.25),
)
for action, tags in {
    "check": "confirmed appointment",
    "plus": "add hours overtime",
    "x": "missed expired",
}.items():
    add(
        "clock-" + action,
        "time schedule " + tags,
        P("M11.128 21.962A10 10 0 1 1 21.659 9.412").oo,
        P("M11.128 21.962A10 10 0 1 1 21.659 9.412Q11.128 9.412 11.128 21.962Z").f.fo,
        pl(12, 6.5, 12, 12, 8.75, 14).k,
        mark(action, 18.5, 18),
    )


def alarm():
    return [
        circ(12, 13, 8).f,
        line(2.5, 6, 5.5, 3),
        line(21.5, 6, 18.5, 3),
        line(6.841, 19.114, 5.25, 21),
        line(17.159, 19.114, 18.75, 21),
    ]


add("alarm-clock-plus", "reminder wake snooze create new", alarm(), mark("plus", 12, 13, 1.05, True))
add("alarm-clock-off", "sleep disable mute reminder", silent(alarm()[:1] + alarm()[2:]))
add("alarm-snooze", "sleep zzz reminder later", alarm(), pl(9, 9.75, 15, 9.75, 9, 16.25, 15, 16.25).k.R)

# Forecasts
add(
    "cloud-rain-wind",
    "squall heavy shower storm",
    pcloud().f,
    [line(x, 17.5, x - 4, 21.5) for x in (9, 14.5, 20)],
)
add(
    "cloudy",
    "clouds overcast weather",
    P("M3 11a4.5 4.5 0 0 1 7-4a6 6 0 0 1 10 1.5").oo,
    cloud_el(-1, -3, 0.92).f.fo,
    cloud_el(1.5, 3.5, 0.79).F.R,
)
add(
    "sun-dim",
    "brightness low daylight",
    circ(12, 12, 4.25).f,
    [T(dot(12, 2.75), rot=a) for a in range(0, 360, 45)],
)
add(
    "haze",
    "sun fog mist pollution",
    P("M6 12a6 6 0 0 1 12 0Z").f,
    line(12, 2, 12, 3),
    line(3, 4, 5, 6),
    line(19, 6, 21, 4),
    line(2, 16, 15, 16),
    line(19, 16, 22, 16),
    line(6, 20, 18, 20),
)
add(
    "tornado",
    "hurricane storm cyclone twister",
    [line(a, y, b, y) for a, b, y in [(2, 22, 4), (5, 20, 8), (4, 15, 12), (8, 15, 16), (10, 13, 20)]],
)


def thermometer(height):
    return [P("M3.5 14V5.25a3 3 0 0 1 6 0V14a4.25 4.25 0 1 1-6 0Z").f, line(6.5, height, 6.5, 17).k]


add(
    "thermometer-snowflake",
    "temperature low cold ice winter",
    thermometer(13),
    line(17.25, 3.5, 17.25, 14.5),
    line(12.75, 6.25, 21.75, 11.75),
    line(12.75, 11.75, 21.75, 6.25),
)
add(
    "droplets",
    "rain water moisture drops",
    P("M8 7Q2.5 14 2.5 16a5.5 5.5 0 1 0 11 0Q13.5 14 8 7Z").f,
    P("M18 2Q14.25 6.5 14.25 8a3.75 3.75 0 1 0 7.5 0Q21.75 6.5 18 2Z").f,
)
add(
    "droplet-off",
    "water dry drought waterproof",
    silent(P("M12 2.75C12 2.75 5 9.5 5 14.5a7 7 0 0 0 14 0C19 9.5 12 2.75 12 2.75Z").f),
)
add(
    "humidity",
    "dew water percent moisture climate",
    P("M12 2.25C10 4 4 9 4 14a8 8 0 0 0 16 0C20 9 14 4 12 2.25Z").f,
    line(9, 17, 15, 11).k,
    dot(9.5, 11.5).k,
    dot(14.5, 16.5).k,
)
