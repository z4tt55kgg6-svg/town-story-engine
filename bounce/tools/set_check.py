"""Is a set closed? Shoots rays from every place a camera can stand and counts the ones that find a hole.

    blender -b --python bounce/tools/set_check.py -- city_rooftop sky_rift ...

json "closed": "room" = no ray may leave the building. "ring" = open sky is fine, but nothing may be missing at or below
the horizon. Cutaway walls are hidden exactly as in the renderer. Also reports cameras whose view of the actor is blocked
by something that does not get out of the way. Exit code 1 when a set fails.
"""
import json
import math
import os
import random
import sys

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(os.path.dirname(HERE), "render")
sys.path[:0] = [R]
import sets as S  # noqa: E402


def tree(obs):
    V, F = [], []
    for ob in obs:
        if ob.type != "MESH":
            continue
        o = len(V)
        V += [ob.matrix_world @ v.co for v in ob.data.vertices]
        F += [tuple(o + i for i in p.vertices) for p in ob.data.polygons]
    return BVHTree.FromPolygons(V, F) if F else None


def check(name):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S.CUTAWAYS.clear(), S.OCCLUDERS.clear()
    for m in [m for m in sys.modules if m == "setkit"]:
        del sys.modules[m]
    S.build(name, bpy.context.scene)
    bpy.context.view_layer.update()
    info = json.load(open(os.path.join(R, "setlib", name + ".json"), encoding="utf8"))
    indoor = info.get("closed") == "room"
    cut = {o.name for g in S.CUTAWAYS for o in g["objs"]}
    occ = {o.name for g in S.OCCLUDERS for o in g["objs"]}
    solid = tree([o for o in bpy.data.objects if o.name not in cut | occ])
    cuts = [(g, tree(g["objs"])) for g in S.CUTAWAYS]
    places = {"stage%d" % i: p for i, p in enumerate([(x, y) for x in info["stage"][::2] for y in info["stage"][1::2]])}
    places.update({k: v[:2] for k, v in info.get("areas", {}).items()})
    lost = total = 0
    bad, blocked = {}, {}
    for pl, (x, y) in places.items():
        tgt = Vector((x, y, 3.4))
        base = info.get("areas", {}).get(pl, [0, 0, 0])[2]
        for az in (range(0, 360, 30) if pl.startswith("stage") else (-60, -30, 0, 30, 60)):
            for dist in (6.0, 12.0, 21.0):                             # close, medium, wide
                a = math.radians(az + base)
                cam = tgt + Vector((-math.sin(a) * dist, math.cos(a) * dist, 0.8))
                trees = [solid] + [t for g, t in cuts if sum((cam[i] - g["p"][i]) * g["n"][i] for i in range(3)) >= g["m"]]
                fwd = (tgt - cam).normalized()
                right, up = fwd.cross(Vector((0, 0, 1))).normalized(), None
                up = right.cross(fwd)
                low = cam - Vector((0, 0, 1.4))                     # a low camera must see them too
                ld = (tgt - Vector((0, 0, 1)) - low).normalized()
                if any(t and (t.ray_cast(cam, fwd, dist - 1.5)[0] or t.ray_cast(low, ld, dist - 1.5)[0]) for t in trees):
                    blocked.setdefault(pl, []).append("%d deg at %d" % (az, dist))
                for u in range(-4, 5):
                    for v in range(-6, 7):
                        d = (fwd + right * (u / 4 * 0.262) + up * (v / 6 * 0.466)).normalized()
                        total += 1
                        if not any(t and t.ray_cast(cam, d)[0] for t in trees) and (indoor or d.z < 0.02):
                            lost += 1
                            bad.setdefault(pl, set()).add(az)
    print("SETCHECK %-14s %-4s rays %d, holes %d, blocked views %d %s" % (
        name, "OK" if not lost and not blocked else "FAIL", total, lost, sum(map(len, blocked.values())), {k: sorted(v) for k, v in bad.items()} or ""))
    for k, v in blocked.items():
        print("   blocked at %s: %s" % (k, ", ".join(v)))
    return not lost and not blocked


if __name__ == "__main__":
    ok = [check(n) for n in sys.argv[sys.argv.index("--") + 1:]]
    sys.exit(0 if all(ok) else 1)
