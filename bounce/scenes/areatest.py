"""Look at every area of a saved set: SET=city_rooftop python bounce/run.py bounce/scenes/areatest.py --sheet-only
One wide and one medium picture per entry in the set's "areas" {name: [x, y, yaw]}, the camera facing the actors."""
import os
import sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, d) for d in ("core", "moves", "camera")]
import anim
import setinfo
import shots as C


def build():
    name = os.environ["SET"]
    areas = setinfo.SETS[name]["areas"]
    S = anim.Scene("areatest_" + name, duration=2 * len(areas) / 24, set_name=name)
    for i, (x, y, yaw) in enumerate(areas.values()):
        a = S.actor("leo%d" % i, avatar="red", x=x, y=y, yaw=yaw)
        b = S.actor("mia%d" % i, avatar="mia", x=x + (3 if abs(yaw) != 90 else 0), y=y + (3 if abs(yaw) == 90 else 0), yaw=yaw)
        for p in (a, b):                                       # only there in their own two pictures
            p.visible = [(0.0, i == 0), (2 * i / 24, True), ((2 * i + 2) / 24 - 1e-6, False)] if i else [(0.0, True), (2 / 24 - 1e-6, False)]
        C.shot(S, 2 * i / 24, [a, b], size="wide", height="chest", az=0, move="hold")
        C.shot(S, (2 * i + 1) / 24, [a, b], size="medium", height="chest", az=28, move="hold")
    return S
