"""The hungry floor: SET=playground python bounce/run.py bounce/scenes/floortest.py --fps 24 --sheet-only (one still per state)."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C  # noqa


def build():
    st = ["floor", "floor:open", "floor:sick", "floor:asleep"]
    S = anim.Scene("floortest", duration=len(st) / 24, set_name=os.environ.get("SET", "playground"))
    S.look = "day"
    for i, s in enumerate(st):
        x = i * 12.0 - 18
        S.props.append(dict(kind="turkey", style=s, pos=(x, 3, 0), yaw=0, scale=1.0, path=[(0, x, 3, 0, 0, 0)], vis=[[0, True]], half=(.2, .2, .05)))
        if i == 1:
            a = S.actor("leo", avatar="red", x=x, y=3, yaw=0); a.move(0, .01, {"root.z": -1.9})
        C.shot(S, i / 24, dict(pos=(x, 2.4, 0), size=(6, 5, 4.5)), size="group", height=7.5, az=0, move="hold", width=.85)
    return S
