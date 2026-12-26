"""The hungry food creatures side by side in the cafeteria:
python bounce/run.py bounce/scenes/foodtest.py --fps 24 --sheet-only"""
import os
import sys
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [os.path.join(B, d) for d in ("core", "moves", "camera")]
import anim
import shots as C


def build():
    S = anim.Scene("foodtest", duration=1/24, set_name="cafeteria")
    a = S.actor("leo", avatar="red", x=3.4, y=6.5, yaw=0)
    a.face(0.0, "scream")
    for st, x, y, sc in (("meatball:open", -0.6, -0.4, 3.4), ("cookie", 4.9, 2.6, 0.95), ("pizza", -5.0, 3.6, 1.0),
                         ("sandwich", -2.9, 6.6, 0.8), ("pudding", 0.4, 7.2, 0.7)):
        S.props.append(dict(kind="turkey", pos=(x, y, 0), yaw=0, scale=sc, style=st, path=[(0, x, y, 0, 0, 0)], vis=[[0.0, True]]))
    C.shot(S, 0.0, dict(pos=(0, 2, 0), size=(9, 4, 7.6)), size="medium", height="chest", az=0, move="hold")
    return S
