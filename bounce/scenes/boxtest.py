"""The hungry Lost and Found box, one face per frame, and its props:
python bounce/run.py bounce/scenes/boxtest.py --fps 24 --sheet-only"""
import os
import sys
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [os.path.join(B, d) for d in ("core", "moves", "camera")]
import anim
import shots as C

FACES = ("", "open", "half", "locked", "burp", "worried", "left")


def build():
    S = anim.Scene("boxtest", duration=len(FACES) / 24, set_name="school_hall")
    if os.environ.get("LOOK"):
        S.look = os.environ["LOOK"]
    a = S.actor("leo", avatar="red", x=5.4, y=2.5, yaw=0)
    a.face(0.0, "scream")
    for i, f in enumerate(FACES):
        S.props.append(dict(kind="turkey", pos=(0, -3.6, 0), yaw=0, scale=1.45, style="lostbox:" + f, path=[(0, 0, -3.6, 0, 0, 0)],
                            vis=[[0.0, i == 0]] + ([[i / 24, True]] if i else []) + [[(i + 1) / 24, False]]))
    for p, x in (("sock_on", 4.9), ("shoe_on", 5.9), ("backpack", -5.4), ("shoe", -3.4), ("smartphone", -1.8), ("burp_cloud", 0.6)):
        S.props.append(dict(kind="lib", prop=p, pos=(x, 2.5, 0), yaw=0, scale=1.0))
    C.shot(S, 0.0, dict(pos=(0, 0, 0), size=(13, 4, 9)), size="medium", height="chest", az=0, move="hold")
    return S
