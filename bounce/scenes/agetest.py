"""Age kit, mustache and the Town Clock: python bounce/run.py bounce/scenes/agetest.py --fps 24 --sheet-only."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C  # noqa


def build():
    n = 5
    S = anim.Scene("agetest", duration=n / 24, set_name="park")
    S.look = "day"
    for i, g in enumerate((10, 20, 30, 40)):
        a = S.actor("mia%d" % g, avatar="mia", x=-5.2 + i * 3.4, y=3, yaw=0)
        a.age_keys = [(0, g)]
    for i, w in enumerate(("theo", "zoe", "kai", "red")):
        a = S.actor(w, avatar=w, x=24.8 + i * 3.4, y=3, yaw=0)
        a.age_keys = [(0, 10 if w == "red" else 80)]
    a.stash = 99
    a.held = [("wrist_clock", 0, 99)]
    C.shot(S, 0, dict(pos=(0, 3, 0), size=(13, 5, 6)), size="group", az=0, move="hold", width=.95)
    C.shot(S, 1 / 24, dict(pos=(30, 3, 0), size=(13, 5, 6)), size="group", az=0, move="hold", width=.95)
    for i, s in enumerate(("clock", "clock:open", "clock:worried")):
        S.props.append(dict(kind="turkey", style=s, pos=(-46 + i * 7, 3, 0), yaw=0, scale=1.0,
                            path=[(0, -46 + i * 7, 3, 0, 0, 0)], vis=[[0, True]], half=(1.9, .6, 2.8)))
    C.shot(S, 2 / 24, dict(pos=(-39, 3, 0), size=(20, 5, 7)), size="group", az=0, move="hold", width=.95)
    for i, p in enumerate("alarm_clock bathtub bingo_card bingo_cage minutes mustache wrist_clock wrist_sundial".split()):
        import propinfo
        S.props.append(dict(kind="lib", prop=p, name=p, pos=(56 + (i % 4) * 5, 3 - 0 * i, 0 if i < 4 else 6), yaw=0, scale=1.0, size=propinfo.size(p)))
    C.shot(S, 3 / 24, dict(pos=(63.5, 3, 0), size=(19, 5, 9)), size="group", az=0, move="hold", width=.95)
    S.props.append(dict(kind="lib", prop="clock_tower", name="tower", pos=(-80, 0, 0), yaw=0, scale=1.0, size=(6.4, 5.2, 20)))
    S.props.append(dict(kind="turkey", style="clock", pos=(-80, 0.4, 9), yaw=0, scale=1.15, path=[(0, -80, 0.4, 0, 9, 0)], vis=[[0, True]], half=(1.9, .6, 2.8)))
    C.shot(S, 4 / 24, dict(pos=(-80, 3, 0), size=(8, 5, 21)), size="group", az=0, move="hold", width=.95)
    return S
