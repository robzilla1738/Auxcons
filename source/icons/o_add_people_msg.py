"""Additional people, messaging, body/hand, and face icons."""
from kit import *
from icons._shared import *
from icons.d_comms import _hand, bci, bsq
import pathops as po

def _shape_op(a, b, op=po.PathOp.DIFFERENCE):
    r = po.op(to_path(a.d), to_path(b.d), op, fix_winding=True)
    r.convertConicsToQuads()
    return El(path_d(r, 3), closed=True)

def _user_base(cx=8.25, hw=6.0):
    return [circ(cx, 8.0, 3.75).f] + user_torso(cx - hw, cx + hw, 14.75, 20.5, 4.75, 1.65)

# ---------------------------------------------------------------- people
@icon("user-cog", "Communication", "account settings profile admin user-round-cog")
def _():
    return _user_base(8.0, 5.75) + cog_mod(18.5, 12.25, R_mid=3.2, amp=0.45)

@icon("user-pen", "Communication", "edit profile account user rename")
def _():
    return _user_base(8, 5.75) + [pencil_badge(18, 9.5).f]

@icon("hat-glasses", "Communication", "incognito private detective spy anonymous")
def _():
    crown = rpoly([(6.25, 10.25), (7.75, 4), (12, 5.25), (16.25, 4), (17.75, 10.25)], [0, 1.5, 1, 1.5, 0])
    return [crown.f, line(2.5, 10.25, 21.5, 10.25),
            circ(7, 17, 3.25).f, circ(17, 17, 3.25).f,
            P("M10.211 16.5a1.85 1.85 0 0 1 3.578 0")]

@icon("person-standing", "Communication", "human figure body standing accessibility")
def _():
    return [circ(12, 4.75, 2.25).f,
            line(5.5, 10, 18.5, 10), line(12, 10, 12, 15),
            pl(8, 21.5, 12, 15, 16, 21.5)]

# ---------------------------------------------------------------- messaging variants
@icon("message-circle-heart", "Communication", "chat love feedback favorite heart bubble")
def _():
    h = T(P(HEART), 0.25, -0.35, 0.44)
    return [bci().f, h.oo, T(h).h.fo, T(h).k.fo]

@icon("message-circle-more", "Communication", "chat typing bubble ellipsis dots round")
def _():
    return [bci().f, dot(7.25, 11.5).k, dot(12.25, 11.5).k, dot(17.25, 11.5).k]

@icon("message-circle-warning", "Communication", "chat alert error notice bubble")
def _():
    return [bci().f, line(12.25, 7, 12.25, 11.75).k, dot(12.25, 15.75).k]

@icon("message-circle-question", "Communication", "chat help support faq ask bubble")
def _():
    q = P("M9.6 8.75a2.75 2.75 0 1 1 3.8 2.55c-.7.3-1.15.95-1.15 1.7")
    return [bci().f, q.k, dot(12.25, 17).k]

@icon("message-square-text", "Communication", "chat comment note lines message")
def _():
    return [bsq().f, line(7.5, 8.25, 16.5, 8.25).k, line(7.5, 12.25, 13.5, 12.25).k]

@icon("message-square-warning", "Communication", "chat alert warning notice message")
def _():
    return [bsq().f, line(12, 6.5, 12, 9.75).k, dot(12, 13.75).k]

# ---------------------------------------------------------------- hand & ear
@icon("hand", "Communication", "stop palm open hand hold gesture")
def _():
    return _hand()

@icon("ear", "Life & Objects", "hearing audio listen sound accessibility")
def _():
    outer = P("M6.5 9.5A6.25 6.25 0 0 1 19 9.5C19 13 16.5 14.5 15.5 16.75C14.75 18.5 14 21.5 11.25 21.5"
              "A3.25 3.25 0 0 1 8 18.25")
    inner = P("M9.5 9.5A3.25 3.25 0 0 1 16 9.5C16 11.5 14 12.75 13 14.5")
    return T([outer, inner], -0.75, -0.35)

# ---------------------------------------------------------------- faces
@icon("face-expressionless", "Interface", "emoji neutral blank expressionless face")
def _():
    return [CI().f, line(6.5, 9.5, 10, 9.5).k, line(14, 9.5, 17.5, 9.5).k, line(9, 15, 15, 15).k]

@icon("face-grinning", "Interface", "emoji happy laugh grin smile face")
def _():
    mouth = P("M7.5 13.5H16.5A4.5 4.5 0 0 1 7.5 13.5Z")
    return face() + [mouth.oo, T(mouth).h.fo, T(mouth).k.fo]

@icon("face-neutral", "Interface", "emoji meh neutral straight face")
def _():
    return face() + [line(9, 15, 15, 15).k]

@icon("face-slightly-frowning", "Interface", "emoji sad mild frown face")
def _():
    return face() + [P("M8.5 16.25Q12 13.25 15.5 16.25").k]

@icon("face-slightly-smiling", "Interface", "emoji mild smile friendly face")
def _():
    return face() + [P("M8.5 14.5Q12 17.5 15.5 14.5").k]

@icon("face-slightly-smiling-plus", "Interface", "emoji add reaction smile plus face")
def _():
    co = arc(12, 12, 10, 4, 266).oo
    cf = _shape_op(CI(), circ(18.75, 5.25, 5.65)).f.fo
    return [co, cf, dot(8.25, 10.5).k, dot(14.5, 10.5).k, P("M8 15Q11.5 18 15 15").k,
            line(18.75, 2.75, 18.75, 7.75), line(16.25, 5.25, 21.25, 5.25)]
