"""setkit: small reusable pieces for building places (Blender side). Import it from render/setlib/<name>.py.

    import setkit as Q
    def build(rng, lk):
        k = Q.Kit("deck")                                     # pieces collect here, one mesh per material
        wood = Q.painted("wood", "planks", Q.TONES["wood"])    # painted material: 3-5 flat tones
        Q.floor(k, -20, -12, 20, 30, wood)
        Q.wall(k, (20, -12), (-20, -12), 10, brick, openings=[(8, 12, 0, 7)])
        k.build()

Pieces   floor, wall, parapet, column, steps, roof_flat, roof_gable, roof_cone, room (closed room in one call)
Lamps    lamp_post, lamp_wall, lamp_hang, lamp_string, brazier, crystal          (mesh + light)
Props    crate, barrel, pipe, vent, water_tank, ladder, antenna, door, window, banner, rubble, boulder, plant_box
Far      ring (anything all the way round), skyline, dunes, island, sky_crack

Two rules this file keeps:
1. CLOSED SETS. No wall ends where a camera can see it. Rooms: room() runs every wall, the floor and the roof on past
   the corners (`overrun`), so when the wall behind the camera is cut away its neighbours still fill the frame.
   Outdoors: the boundary goes all the way round, outside the camera's reach, with ring() scenery behind it.
   tools/set_check.py measures it (rays from every camera position).
2. PAINTED SURFACES. painted() paints 3 to 5 flat tones, darkest first. Worn edges show the lightest tone, dirt in the
   corners the darkest. Each face knows what its four edges are: SEAM (nothing), WORN (free edge) or DIRT (it meets a
   wall or the ground), so dirt only gathers where it would.

Studs; the default camera looks from +y toward -y; +x is screen LEFT.
"""
import math
import random

import bpy
import numpy as np

import sets as S
from sets import cutaway, emit_mat, hexcol, occluder, point

SEAM, WORN, DIRT = 0, 1, 2

TONES = {      # darkest -> lightest, 3 to 5 each
    "wood": ("#4a2c20", "#6b4029", "#875434", "#a66d43", "#c9935d"),
    "brick": ("#4b2530", "#7c3a38", "#984a40", "#b3604b", "#cf8763"),
    "plaster": ("#8a7664", "#c4ab8a", "#d6c09d", "#ead9b8"),
    "concrete": ("#4d5068", "#73778c", "#8b8fa2", "#a3a7b6", "#c4c7d0"),
    "tar": ("#2c2d42", "#3d3f57", "#4b4e67", "#5f637c"),
    "metal": ("#2f3f52", "#4a6275", "#5f7d8e", "#7c9ba8", "#b4cbd0"),
    "rust": ("#4a2822", "#7d4029", "#a65a32", "#cf8548"),
    "roof": ("#3a2433", "#6b3340", "#8b4549", "#ab6054"),
    "sandstone": ("#7d4b38", "#b9804f", "#cf9a5f", "#e0b377", "#f3d39c"),
    "sand": ("#c98d55", "#dba567", "#e8b97a", "#f2cd92"),
    "rock": ("#2b2347", "#44376a", "#5b4b87", "#7867a6", "#a595cf"),
    "city": ("#151a3a", "#1f2750", "#2b3566", "#ffcf7a", "#9fe3ff"),
}

# ------------------------------------------------------------------ painted materials


def _noise(rng, n, fx, fy):
    """Tileable smooth noise 0..1; fx, fy = blobs across the tile in x and y (unequal: brush strokes)."""
    f = np.fft.rfft2(rng.standard_normal((n, n)))
    ky, kx = np.fft.fftfreq(n) * n, np.fft.rfftfreq(n) * n
    a = np.fft.irfft2(f * np.exp(-(kx[None, :] / fx) ** 2 - (ky[:, None] / fy) ** 2), s=(n, n))
    return np.argsort(np.argsort(a.ravel())).reshape(n, n) / (n * n - 1.0)          # flat histogram


def _courses(rng, u, v, rows, cols, gap, stagger=0.5):
    """Rows of bricks / planks / tiles: (random value per piece, seam mask, height inside the piece 0..1)."""
    r = np.floor(v * rows).astype(int) % rows
    off = (np.arange(rows) % 2) * stagger if stagger is not None else rng.random(rows)
    uu = u * cols + off[r]
    c = np.floor(uu).astype(int) % cols
    fu, fv = uu % 1.0, (v * rows) % 1.0
    seam = (fu < gap * cols) | (fv < gap * rows)
    return rng.random((rows, cols))[r, c], seam, fv


def _pattern(kind, n, rng):
    """value 0..1 (becomes a tone), and a mask forced to the darkest tone."""
    v, u = np.mgrid[0:n, 0:n] / float(n)
    blob, none = _noise(rng, n, 5, 5), np.zeros((n, n), bool)
    wob = (_noise(rng, n, 9, 9) - 0.5) * 0.012                                      # hand-drawn lines wobble
    if kind == "plaster":
        return 0.75 * _noise(rng, n, 3, 3) + 0.25 * _noise(rng, n, 6, 34), none
    if kind == "planks":
        p, seam, _ = _courses(rng, u + wob, v + wob, 8, 2, 0.006, None)
        return 0.66 * p + 0.34 * _noise(rng, n, 3, 50), seam
    if kind in ("bricks", "blocks", "tiles"):
        rows, cols, gap = {"bricks": (10, 4, 0.010), "blocks": (4, 2, 0.008), "tiles": (4, 4, 0.006)}[kind]
        p, seam, fv = _courses(rng, u + wob, v + wob, rows, cols, gap, 0.0 if kind == "tiles" else 0.5)
        return 0.74 * p + 0.14 * _noise(rng, n, 9, 30) + 0.12 * (fv > 0.78), seam    # a light stroke along the top
    if kind == "panels":
        p, seam, _ = _courses(rng, u, v, 2, 2, 0.006, 0.0)
        rivet = ((u * 16 % 1 - 0.5) ** 2 + (v * 16 % 1 - 0.5) ** 2 < 0.035) & ((v * 2 % 1 < 0.125) | (v * 2 % 1 > 0.875))
        return 0.35 * p + 0.65 * _noise(rng, n, 40, 4) + 0.5 * rivet, seam
    if kind == "shingles":
        p, seam, fv = _courses(rng, u + wob, v + wob, 9, 6, 0.005, 0.5)
        return 0.6 * p + 0.25 * _noise(rng, n, 20, 20) + 0.25 * (1 - fv), seam
    if kind == "sand":
        rip = 0.5 + 0.5 * np.sin(2 * np.pi * (v * 7 + 0.5 * _noise(rng, n, 2, 2)))
        return 0.5 * blob + 0.35 * rip + 0.15 * _noise(rng, n, 50, 50), none
    if kind == "rock":
        pts, val = rng.random((34, 2)), rng.random(34)
        d = np.stack([np.hypot((u - a + 0.5) % 1 - 0.5, (v - b + 0.5) % 1 - 0.5) for a, b in pts]) + wob * 3
        o = np.argpartition(d, 1, axis=0)
        d.sort(axis=0)
        return 0.65 * val[o[0]] + 0.35 * _noise(rng, n, 10, 16), (d[1] - d[0]) < 0.008
    if kind == "grit":
        return 0.82 * _noise(rng, n, 3, 3) + 0.18 * _noise(rng, n, 60, 60), none
    raise ValueError("unknown pattern %r" % kind)


def _windows(n, rng, tones):
    """City front: tone index image. Dark wall tones with some windows lit in the last two tones."""
    v, u = np.mgrid[0:n, 0:n] / float(n)
    R, C = 10, 8
    r, c, fu, fv = (v * R).astype(int), (u * C).astype(int), u * C % 1, v * R % 1
    idx = (_noise(rng, n, 4, 4) > 0.5).astype(int) + 0
    win = (fu > 0.25) & (fu < 0.75) & (fv > 0.25) & (fv < 0.8)
    pick = rng.random((R, C))[r, c]
    idx[win] = np.where(pick < 0.66, 2, np.where(pick < 0.92, 3, 4))[win]
    return idx


_MATS = {}


def painted(name, pattern, tones, tile=10.0, rough=0.85, wear=0.16, dirt=1.5, glow=0.0, seed=1, px=512):
    """Painted material: `tones` = 3-5 hex colours, darkest first. tile: studs per repeat. wear: how far chipped edges
    reach (studs). dirt: how far grime creeps out of the corners (studs). glow: self-light (lit windows)."""
    if not 3 <= len(tones) <= 5:
        raise ValueError("painted(%r): 3 to 5 tones, got %d" % (name, len(tones)))
    if name in _MATS:
        try:
            _MATS[name].name
            return _MATS[name]
        except ReferenceError:
            pass
    rng = np.random.default_rng(seed + sum(map(ord, name)))
    if pattern == "windows":
        idx = _windows(px, rng, tones)
    else:
        val, dark = _pattern(pattern, px, rng)
        share = {3: (0.12, 0.86), 4: (0.04, 0.5, 0.92), 5: (0.03, 0.26, 0.76, 0.95)}[len(tones)]
        idx = np.digitize(val, np.quantile(val, share))
        idx[dark] = 0
    srgb = np.array([[int(t.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)] for t in tones])
    rgb = srgb[idx]
    rgb = (rgb * 2 + np.roll(rgb, 1, 0) + np.roll(rgb, 1, 1)) / 4.0                   # soft brush edge, 1 px
    breakup = 0.6 * _noise(rng, px, 26, 26) + 0.4 * _noise(rng, px, 8, 8)             # alpha: ragged wear and dirt
    im = bpy.data.images.new("paint_" + name, px, px, alpha=True)
    im.alpha_mode = "CHANNEL_PACKED"
    im.pixels.foreach_set(np.dstack([rgb, breakup]).astype(np.float32).ravel())
    im.update()
    im.pack()

    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    L = nt.links.new
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = 0.2

    def uv(nm):
        x = nt.nodes.new("ShaderNodeUVMap")
        x.uv_map = nm
        return x.outputs[0]

    def vec(op, *a):
        x = nt.nodes.new("ShaderNodeVectorMath")
        x.operation = op
        for i, s in enumerate(a):
            if isinstance(s, tuple):
                x.inputs[i].default_value = s
            else:
                L(s, x.inputs[i])
        return x.outputs[0]

    def mth(op, *a, clamp=False):
        x = nt.nodes.new("ShaderNodeMath")
        x.operation, x.use_clamp = op, clamp
        for i, s in enumerate(a):
            if isinstance(s, (int, float)):
                x.inputs[i].default_value = s
            else:
                L(s, x.inputs[i])
        return x.outputs[0]

    def xy(s):
        x = nt.nodes.new("ShaderNodeSeparateXYZ")
        L(s, x.inputs[0])
        return x.outputs[0], x.outputs[1]

    def mix(f, a, c):
        x = nt.nodes.new("ShaderNodeMix")
        x.data_type = "RGBA"
        L(f, x.inputs[0])
        L(a, x.inputs[6])
        x.inputs[7].default_value = hexcol(c)
        return x.outputs[2]

    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = im
    L(vec("MULTIPLY", uv("st"), (1 / tile, 1 / tile, 1)), tex.inputs[0])
    col, n = tex.outputs["Color"], tex.outputs["Alpha"]
    near, far = uv("near"), uv("far")                 # studs to the (left, bottom) and (right, top) edges
    c0, c1 = uv("e0"), uv("e1")                       # what those edges are (SEAM / WORN / DIRT)

    def dist(d, c, code):                             # distance, pushed away when the edge is something else
        off = vec("ABSOLUTE", vec("SUBTRACT", c, (code, code, 0)))
        return xy(vec("ADD", d, vec("MULTIPLY", off, (999, 999, 0))))
    if dirt:
        g = 0.0
        for d in dist(near, c0, DIRT) + dist(far, c1, DIRT):
            g = mth("ADD", g, mth("EXPONENT", mth("MULTIPLY", d, -1.0 / dirt)))       # two edges add up: corners
        f = mth("MULTIPLY", mth("SUBTRACT", mth("MULTIPLY_ADD", n, 0.75, g), 1.06), 7.0, clamp=True)
        col = mix(mth("MULTIPLY", f, 0.8), col, tones[0])
    if wear:
        a, c = dist(near, c0, WORN), dist(far, c1, WORN)
        d = mth("MINIMUM", mth("MINIMUM", *a), mth("MINIMUM", *c))
        reach = mth("MULTIPLY", mth("SUBTRACT", n, 0.22), wear * 2.2)
        col = mix(mth("MULTIPLY", mth("SUBTRACT", reach, d), 14.0, clamp=True), col, tones[-1])
    L(col, b.inputs["Base Color"])
    if glow:
        L(col, b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = glow
    _MATS[name] = m
    return m


def paint(tone, pattern, **kw):
    """Shortcut: painted material from a named palette, e.g. paint("brick", "bricks")."""
    return painted("%s_%s" % (tone, pattern), pattern, TONES[tone], **kw)


# ------------------------------------------------------------------ the mesh collector


class Kit:
    """Collects faces per material. Every face carries its size and edge codes for painted()."""

    def __init__(self, name):
        self.name, self.parts = name, {}

    def quad(self, p0, p1, p2, p3, m, e=(WORN, WORN, WORN, WORN)):
        """Corners bottom-left, bottom-right, top-right, top-left seen from the front. e = (left, right, bottom, top)."""
        P = np.array([p0, p1, p2, p3], float)
        du, dv = P[1] - P[0], P[3] - P[0]
        w, h = np.linalg.norm(du), np.linalg.norm(dv)
        if w < 1e-6 or h < 1e-6:
            return
        du, dv = du / w, dv / h
        o = (float(P[0] @ du), float(P[0] @ dv))              # texture runs on across neighbouring faces
        V, F, U = self.parts.setdefault(m, ([], [], []))
        F.append(tuple(range(len(V), len(V) + 4)))
        V.extend(map(tuple, P))
        for a, c in ((0, 0), (w, 0), (w, h), (0, h)):
            U.append((o[0] + a, o[1] + c, a, c, w - a, h - c, e[0], e[2], e[1], e[3]))

    def box(self, c, size, m, yaw=0.0, e=(WORN, WORN, DIRT, WORN), top=None, bottom=False):
        """Box centred on c. Sides use e; the top is worn all round (or `top` material)."""
        ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
        x, y, z = (s / 2.0 for s in size)

        def p(a, b, d):
            return c[0] + a * ca - b * sa, c[1] + a * sa + b * ca, c[2] + d
        for (a0, b0), (a1, b1) in (((-x, -y), (x, -y)), ((x, -y), (x, y)), ((x, y), (-x, y)), ((-x, y), (-x, -y))):
            self.quad(p(a0, b0, -z), p(a1, b1, -z), p(a1, b1, z), p(a0, b0, z), m, e)
        self.quad(p(-x, -y, z), p(x, -y, z), p(x, y, z), p(-x, y, z), top or m)
        if bottom:
            self.quad(p(-x, y, -z), p(x, y, -z), p(x, -y, -z), p(-x, -y, -z), m)

    def tube(self, c, r0, r1, h, m, sides=10, cap=True, e=(SEAM, SEAM, DIRT, WORN), rot=0.0):
        """Round(ish) upright piece standing on c: r0 at the bottom, r1 at the top."""
        A = [rot + 2 * math.pi * i / sides for i in range(sides + 1)]
        lo = [(c[0] + r0 * math.cos(a), c[1] + r0 * math.sin(a), c[2]) for a in A]
        r1 = max(r1, 0.01)
        hi = [(c[0] + r1 * math.cos(a), c[1] + r1 * math.sin(a), c[2] + h) for a in A]
        for i in range(sides):
            self.quad(lo[i], lo[i + 1], hi[i + 1], hi[i], m, e)
        if cap and r1 > 0.02:
            self.fan(hi[:-1], m)

    def fan(self, pts, m):
        """Flat n-sided top (no worn edge)."""
        V, F, U = self.parts.setdefault(m, ([], [], []))
        F.append(tuple(range(len(V), len(V) + len(pts))))
        for p in pts:
            V.append(tuple(p))
            U.append((p[0], p[1], 9, 9, 9, 9, 0, 0, 0, 0))

    def build(self, shadows=True):
        obs = []
        for m, (V, F, U) in self.parts.items():
            me = bpy.data.meshes.new(self.name)
            me.from_pydata(V, [], F)
            me.materials.append(m)
            A = np.array(U, np.float32)                       # one loop per vertex, in order
            for i, nm in enumerate(("st", "near", "far", "e0", "e1")):
                me.uv_layers.new(name=nm).data.foreach_set("uv", A[:, 2 * i:2 * i + 2].ravel())
            me.update()
            ob = S._link(bpy.data.objects.new(self.name, me))
            ob.visible_shadow = shadows
            obs.append(ob)
        self.parts = {}
        return obs


def flat(name, color, rough=0.6):
    """Plain material for tiny parts (handles, bulbs' cages)."""
    if name not in _MATS:
        _MATS[name] = S.mat(name, color, rough)
    return _MATS[name]


def glow(name, color, strength=2.0):
    if name not in _MATS:
        _MATS[name] = emit_mat(name, color, strength)
    return _MATS[name]


# ------------------------------------------------------------------ floors, walls, roofs


def floor(k, x0, y0, x1, y1, m, z=0.0, e=(DIRT, DIRT, DIRT, DIRT), overrun=0.0):
    """Floor with grime along its edges. overrun: carries on past the walls (closed rooms)."""
    k.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), m, e)
    o = overrun
    if o:
        for a, b, c, d in ((x0 - o, y0 - o, x1 + o, y0), (x0 - o, y1, x1 + o, y1 + o), (x0 - o, y0, x0, y1), (x1, y0, x1 + o, y1)):
            k.quad((a, b, z), (c, b, z), (c, d, z), (a, d, z), m, (SEAM,) * 4)


def wall(k, p0, p1, h, m, t=1.0, z=0.0, openings=(), overrun=0.0, low=None, low_h=3.4, trim=None, top=WORN, ends=DIRT):
    """Wall from p0 to p1 (x, y); the room is on the LEFT of p0 -> p1, so walk round a room anticlockwise.
    openings: [(s0, s1, z0, z1)] studs along the wall: doors and windows. low: another material up to low_h.
    overrun: both ends run on that far past the corners. trim: skirting, rail and opening frames."""
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0)
    d = ((x1 - x0) / L, (y1 - y0) / L)
    n = (d[1], -d[0])                                           # outward (away from the room)

    def P(s, zz, back=0.0):
        return x0 + d[0] * s + n[0] * back, y0 + d[1] * s + n[1] * back, z + zz
    S_ = sorted({-overrun, 0.0, L, L + overrun} | {v for o in openings for v in o[:2]})
    Z_ = sorted({0.0, h} | ({low_h} if low and low_h < h else set()) | {v for o in openings for v in o[2:]})

    def hole(s, q):
        return any(o[0] < s < o[1] and o[2] < q < o[3] for o in openings)
    for a, b in zip(S_, S_[1:]):
        for q, r in zip(Z_, Z_[1:]):
            s, c = (a + b) / 2, (q + r) / 2
            if b - a < 1e-6 or hole(s, c):
                continue
            edge = ((ends if a == 0 else WORN if hole(a - 0.01, c) else SEAM), (ends if b == L else WORN if hole(b + 0.01, c) else SEAM),
                    (DIRT if q == 0 else WORN if hole(s, q - 0.01) else SEAM), (top if r == h else WORN if hole(s, r + 0.01) else SEAM))
            mm = low if low and r <= low_h + 1e-6 else m
            k.quad(P(a, q), P(b, q), P(b, r), P(a, r), mm, edge)
            k.quad(P(b, q, t), P(a, q, t), P(a, r, t), P(b, r, t), mm, (edge[1], edge[0], edge[2], edge[3]))
    k.quad(P(-overrun, h), P(L + overrun, h), P(L + overrun, h, t), P(-overrun, h, t), m)
    if not overrun:
        k.quad(P(0, 0, t), P(0, 0), P(0, h), P(0, h, t), m)
        k.quad(P(L, 0), P(L, 0, t), P(L, h, t), P(L, h), m)
    yaw = math.degrees(math.atan2(d[1], d[0]))

    def bar(s0, s1, q, r, out, mm):                             # a strip standing `out` proud of the wall face
        c = P((s0 + s1) / 2, (q + r) / 2, (t - out) / 2)
        k.box(c, (s1 - s0, t + out, r - q), mm, yaw, e=(WORN,) * 4, bottom=True)
    for o in openings:                                          # the thickness seen through the hole
        k.quad(P(o[0], o[2]), P(o[0], o[2], t), P(o[0], o[3], t), P(o[0], o[3]), m)
        k.quad(P(o[1], o[2], t), P(o[1], o[2]), P(o[1], o[3]), P(o[1], o[3], t), m)
        k.quad(P(o[0], o[3]), P(o[0], o[3], t), P(o[1], o[3], t), P(o[1], o[3]), m)
        if o[2] > 0:
            k.quad(P(o[0], o[2], t), P(o[0], o[2]), P(o[1], o[2]), P(o[1], o[2], t), m)
        if trim:
            w = 0.45
            bar(o[0] - w, o[0], o[2], o[3] + w, 0.3, trim)
            bar(o[1], o[1] + w, o[2], o[3] + w, 0.3, trim)
            bar(o[0], o[1], o[3], o[3] + w, 0.3, trim)
            if o[2] > 0:
                bar(o[0] - w, o[1] + w, o[2] - w, o[2], 0.6, trim)
    if trim:
        cuts = [-overrun] + [v for o in sorted(openings) if o[2] <= 0 for v in (o[0] - 0.45, o[1] + 0.45)] + [L + overrun]
        for a, b in zip(cuts[::2], cuts[1::2]):
            bar(a, b, 0.0, 0.6, 0.25, trim)
        if low:
            bar(-overrun, L + overrun, low_h - 0.15, low_h + 0.2, 0.2, trim) if not openings else None
    return (x0, y0, z), (-n[0], -n[1], 0.0)                     # a point on it and the inward normal (for cutaway)


def parapet(k, x0, y0, x1, y1, h, m, cap, t=1.0):
    """Low wall with a capstone all the way round a roof or yard. Corners overlap, so there is no open end."""
    c = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for i in range(4):
        wall(k, c[i], c[(i + 1) % 4], h, m, t=t)
    for (cx, cy, sx, sy) in (((x0 + x1) / 2, y0 - t / 2, x1 - x0 + 2 * t + 0.5, t + 0.5), ((x0 + x1) / 2, y1 + t / 2, x1 - x0 + 2 * t + 0.5, t + 0.5),
                             (x0 - t / 2, (y0 + y1) / 2, t + 0.5, y1 - y0 - 0.5), (x1 + t / 2, (y0 + y1) / 2, t + 0.5, y1 - y0 - 0.5)):
        k.box((cx, cy, h + 0.2), (sx, sy, 0.4), cap, e=(WORN,) * 4, bottom=True)


def column(k, x, y, h, m, r=1.3, sides=10, broken=0.0, z=0.0):
    """Stone column in drums on a square base. broken 0..1: how much of it is missing."""
    k.box((x, y, z + 0.5), (r * 3, r * 3, 1.0), m)
    top, q, i = z + h * (1 - broken), z + 1.0, 0
    while q < top - 0.1:
        dh = min(3.2, top - q)
        k.tube((x, y, q), r * (1 - 0.02 * i), r * (0.98 - 0.02 * i), dh, m, sides, e=(SEAM, SEAM, DIRT if i == 0 else WORN, WORN))
        q, i = q + dh, i + 1
    if not broken:
        k.box((x, y, z + h + 0.5), (r * 2.9, r * 2.9, 1.0), m, e=(WORN,) * 4, bottom=True)


def steps(k, x, y, w, n, m, rise=0.6, run=1.3, yaw=0.0, z=0.0):
    """n solid steps climbing away from the front (y) in the direction yaw (0: toward -y)."""
    a = math.radians(yaw)
    for i in range(n):
        dd = (i + 0.5) * run
        k.box((x + math.sin(a) * dd, y - math.cos(a) * dd, z + rise * (i + 1) / 2), (w, run + 0.02, rise * (i + 1)), m, yaw)


def roof_flat(k, x0, y0, x1, y1, z, m, t=0.6, overrun=0.0, beams=None, every=6.0):
    """Ceiling / slab: its underside is at z. beams: material for cross beams underneath."""
    o = overrun
    k.quad((x1, y0, z), (x0, y0, z), (x0, y1, z), (x1, y1, z), m, (DIRT,) * 4)
    if o:
        for a, b, c, d in ((x0 - o, y0 - o, x1 + o, y0), (x0 - o, y1, x1 + o, y1 + o), (x0 - o, y0, x0, y1), (x1, y0, x1 + o, y1)):
            k.quad((c, b, z), (a, b, z), (a, d, z), (c, d, z), m, (SEAM,) * 4)
    k.box(((x0 + x1) / 2, (y0 + y1) / 2, z + t / 2 + 0.01), (x1 - x0 + 2 * o, y1 - y0 + 2 * o, t), m, e=(WORN,) * 4)
    if beams:
        x = x0 + every / 2
        while x < x1:
            k.box((x, (y0 + y1) / 2, z - 0.45), (0.9, y1 - y0 + 2 * o, 0.9), beams, e=(WORN,) * 4, bottom=True)
            x += every


def roof_gable(k, x0, y0, x1, y1, z, h, m, side, over=1.0):
    """Pitched roof, ridge along x. side: gable wall material."""
    ym, s = (y0 + y1) / 2, over * h / max(1e-6, (y1 - y0) / 2)
    X0, X1 = x0 - over, x1 + over
    for t in (0.0, 0.5):
        a, b, r = (y0 - over, z - s + t), (y1 + over, z - s + t), z + h + t
        k.quad((X0, a[0], a[1]), (X1, a[0], a[1]), (X1, ym, r), (X0, ym, r), m)
        k.quad((X1, b[0], b[1]), (X0, b[0], b[1]), (X0, ym, r), (X1, ym, r), m)
    for x in (x0, x1):
        k.quad((x, y0, z), (x, y1, z), (x, ym + 0.01, z + h), (x, ym - 0.01, z + h), side, (SEAM,) * 4)


def roof_cone(k, x, y, z, r, h, m, sides=12):
    k.tube((x, y, z), r, 0.0, h, m, sides, e=(SEAM, SEAM, WORN, SEAM))


def room(name, x0, y0, x1, y1, h, floor_m, wall_m, roof_m, low=None, trim=None, beams=None, openings=None, dress=None, overrun=40.0):
    """A closed room in one call: floor, four walls and roof, each wall and the roof a cutaway.
    openings / dress: {"back" | "left" | "right" | "front": ...}; dress functions get that wall's Kit, so what hangs on a
    wall leaves with it. Everything runs on `overrun` studs past the corners: no wall ends in the picture."""
    k = Kit(name + "_floor")
    floor(k, x0, y0, x1, y1, floor_m, overrun=overrun)
    k.build()
    c = {"back": ((x1, y0), (x0, y0)), "right": ((x0, y0), (x0, y1)), "front": ((x0, y1), (x1, y1)), "left": ((x1, y1), (x1, y0))}
    for side, (a, b) in c.items():
        k = Kit("%s_%s" % (name, side))
        q, n = wall(k, b, a, h, wall_m, openings=[(math.dist(a, b) - o[1], math.dist(a, b) - o[0], o[2], o[3]) for o in (openings or {}).get(side, ())],
                    overrun=overrun, low=low, trim=trim, top=DIRT)
        if (dress or {}).get(side):
            dress[side](k)
        cutaway(k.build(), q, n)
    k = Kit(name + "_roof")
    roof_flat(k, x0, y0, x1, y1, h, roof_m, overrun=overrun, beams=beams)
    cutaway(k.build(shadows=False), (0, 0, h), (0, 0, -1))


# ------------------------------------------------------------------ lamps (mesh + light)


def _light(p, color, energy, r=0.6):
    ob = point(p, color, energy, r)
    ob.data.use_shadow = False                                  # cheap: the key light makes the shadows
    return ob


def lamp_post(k, x, y, m, color="#ffd58a", h=9.0, energy=420.0, z=0.0):
    k.tube((x, y, z), 0.75, 0.5, 0.8, m, 8)
    k.tube((x, y, z + 0.8), 0.22, 0.18, h - 0.8, m, 8)
    k.box((x, y, z + h + 0.1), (1.3, 1.3, 0.25), m, e=(WORN,) * 4, bottom=True)
    k.box((x, y, z + h + 0.85), (0.95, 0.95, 1.25), glow("lamp" + color, color, 3.0))
    k.tube((x, y, z + h + 1.48), 1.0, 0.1, 0.7, m, 4, rot=math.pi / 4)
    _light((x, y, z + h + 0.8), color, energy)


def lamp_wall(k, x, y, z, m, out=(0, 1), color="#ffd58a", energy=260.0):
    """Shaded lamp on a bracket; out = direction it sticks out of the wall."""
    a = (x + out[0] * 0.9, y + out[1] * 0.9)
    k.box((x + out[0] * 0.5, y + out[1] * 0.5, z + 0.7), (0.2 + abs(out[0]), 0.2 + abs(out[1]), 0.2), m, e=(WORN,) * 4, bottom=True)
    k.tube((a[0], a[1], z), 0.85, 0.25, 0.7, m, 10)
    k.tube((a[0], a[1], z - 0.3), 0.3, 0.42, 0.4, glow("lamp" + color, color, 3.0), 8)
    _light((a[0] + out[0] * 0.6, a[1] + out[1] * 0.6, z - 0.6), color, energy)


def lamp_hang(k, x, y, z, m, drop=2.5, color="#ffd58a", energy=380.0):
    """Ceiling lamp: z = the ceiling."""
    k.box((x, y, z - drop / 2), (0.1, 0.1, drop), m)
    k.tube((x, y, z - drop - 0.7), 1.3, 0.3, 0.8, m, 12)
    k.tube((x, y, z - drop - 0.85), 0.4, 0.5, 0.4, glow("lamp" + color, color, 3.0), 8)
    _light((x, y, z - drop - 1.2), color, energy)


def lamp_string(k, a, b, m, n=9, sag=1.6, colors=("#ffd58a", "#ff8fa3", "#8fe3ff"), energy=60.0):
    """String of bulbs hanging between two points."""
    pts = [tuple(a[i] + (b[i] - a[i]) * u - (sag * 4 * u * (1 - u) if i == 2 else 0) for i in range(3)) for u in (j / (n + 1.0) for j in range(n + 2))]
    for p, q in zip(pts, pts[1:]):
        k.quad((p[0], p[1], p[2] - 0.05), (q[0], q[1], q[2] - 0.05), (q[0], q[1], q[2] + 0.05), (p[0], p[1], p[2] + 0.05), m, (SEAM,) * 4)
    for j, p in enumerate(pts[1:-1]):
        c = colors[j % len(colors)]
        k.tube((p[0], p[1], p[2] - 0.55), 0.2, 0.26, 0.45, glow("bulb" + c, c, 2.6), 6)
    _light(pts[len(pts) // 2], colors[0], energy * n / 2, 2.0)


def brazier(k, x, y, m, color="#ff9a3c", energy=420.0, z=0.0, h=3.2):
    """Stone bowl of fire on a stand."""
    k.tube((x, y, z), 0.8, 0.45, h - 1.0, m, 8)
    k.tube((x, y, z + h - 1.0), 0.6, 1.4, 1.0, m, 8)
    for i, (r, hh, c) in enumerate(((1.0, 1.9, "#ff6a2b"), (0.7, 1.6, "#ffb13d"), (0.4, 1.1, "#fff0a8"))):
        k.tube((x, y, z + h - 0.05 + 0.02 * i), r, 0.0, hh, glow("fire%d" % i, c, 2.0), 6, rot=i)
        k.tube((x + 0.4 * (i - 1), y + 0.35, z + h - 0.05), r * 0.6, 0.0, hh * 0.7, glow("fire%d" % i, c, 2.0), 5, rot=i)
    _light((x, y, z + h + 1.2), color, energy)


def crystal(k, x, y, color="#b58cff", s=1.0, energy=200.0, z=0.0, rng=None):
    """Cluster of glowing crystals."""
    c = [int(color[j:j + 2], 16) for j in (1, 3, 5)]
    tones = tuple("#%02x%02x%02x" % tuple(int(v * f + 255 * w) for v in c) for f, w in ((0.42, 0), (0.68, 0), (0.95, 0), (0.45, 0.55)))
    core = painted("crystal_" + color[1:], "plaster", tones, tile=5.0, rough=0.3, wear=0.1, dirt=0.8, glow=0.45)
    for i, (a, d, h) in enumerate(((0.3, 0.0, 3.4), (1.7, 0.8, 2.1), (3.9, 0.9, 2.5), (5.2, 0.7, 1.5))):
        px, py = x + math.cos(a) * d * s, y + math.sin(a) * d * s
        k.tube((px, py, z - 0.2), 0.45 * s, 0.6 * s, h * s * 0.6, core, 6, rot=i)
        k.tube((px, py, z - 0.2 + h * s * 0.6), 0.6 * s, 0.0, h * s * 0.4, core, 6, rot=i)
    if energy:
        _light((x, y + 0.5, z + 2.5 * s), color, energy)


# ------------------------------------------------------------------ props


def solo(name, fn, *a, **kw):
    """Build one free-standing prop on its own, hidden on shots where it would block the hero: solo("tank", water_tank, x, y, ...)."""
    k = Kit(name)
    fn(k, *a, **kw)
    obs = k.build()
    occluder(obs)
    return obs


def crate(k, x, y, m, s=2.4, yaw=0.0, z=0.0, edge=None):
    k.box((x, y, z + s / 2), (s, s, s), m, yaw)
    for q in (0.16, s - 0.16):
        k.box((x, y, z + q), (s + 0.2, s + 0.2, 0.32), edge or m, yaw, e=(WORN,) * 4, bottom=True)


def barrel(k, x, y, m, hoop, h=3.0, r=1.05, z=0.0):
    k.tube((x, y, z), r * 0.85, r, h / 2, m, 12)
    k.tube((x, y, z + h / 2), r, r * 0.85, h / 2, m, 12, e=(SEAM, SEAM, SEAM, WORN))
    for q in (0.25, h - 0.5):
        k.tube((x, y, z + q), r * 0.95, r * 0.95, 0.28, hoop, 12, cap=False)


def pipe(k, pts, m, r=0.35):
    """Square-cut pipe along points (axis-aligned runs)."""
    for a, b in zip(pts, pts[1:]):
        c = tuple((a[i] + b[i]) / 2 for i in range(3))
        k.box(c, tuple(abs(b[i] - a[i]) + 2 * r for i in range(3)), m, e=(WORN,) * 4, bottom=True)
    for p in pts:
        k.box(p, (r * 2.7,) * 3, m, e=(WORN,) * 4, bottom=True)


def vent(k, x, y, m, dark, w=4.0, d=3.4, h=3.0, yaw=0.0):
    """Air-conditioner box with a slatted front and a round fan on top."""
    k.box((x, y, h / 2), (w, d, h), m, yaw)
    a = math.radians(yaw)
    for i in range(5):
        k.box((x - math.sin(a) * (d / 2 + 0.03), y + math.cos(a) * (d / 2 + 0.03), 0.6 + i * (h - 1.0) / 4), (w * 0.8, 0.1, 0.22), dark, yaw, e=(WORN,) * 4)
    k.tube((x, y, h), d * 0.36, d * 0.36, 0.3, dark, 14)


def ladder(k, x, y, z0, z1, m, w=1.4):
    for s in (-w / 2, w / 2):
        k.box((x + s, y, (z0 + z1) / 2), (0.16, 0.16, z1 - z0), m)
    z = z0 + 0.6
    while z < z1:
        k.box((x, y, z), (w, 0.13, 0.13), m, e=(WORN,) * 4, bottom=True)
        z += 0.9


def water_tank(k, x, y, wood, metal, roof, r=4.2, h=7.0, legs=5.0):
    """Rooftop water tower: legs, braces, plank tank with hoops, cone roof, ladder."""
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.box((x + sx * r * 0.66, y + sy * r * 0.66, legs / 2), (0.55, 0.55, legs), metal)
        k.box((x + sx * r * 0.66, y, legs * 0.55), (0.3, r * 1.32, 0.3), metal, e=(WORN,) * 4, bottom=True)
        k.box((x, y + sx * r * 0.66, legs * 0.55), (r * 1.32, 0.3, 0.3), metal, e=(WORN,) * 4, bottom=True)
    k.box((x, y, legs + 0.2), (r * 2, r * 2, 0.4), metal, e=(WORN,) * 4, bottom=True)
    k.tube((x, y, legs + 0.4), r, r * 0.96, h, wood, 16)
    for q in (0.8, h * 0.5, h - 0.8):
        k.tube((x, y, legs + 0.4 + q), r * 1.02, r * 1.02, 0.3, metal, 16, cap=False)
    roof_cone(k, x, y, legs + 0.4 + h, r * 1.15, 3.0, roof, 16)
    ladder(k, x, y + r + 0.3, 0.0, legs + h, metal)


def antenna(k, x, y, m, h=12.0, z=0.0):
    k.tube((x, y, z), 0.25, 0.1, h, m, 6)
    for i, w in enumerate((3.4, 2.6, 1.8)):
        k.box((x, y, z + h * (0.6 + 0.14 * i)), (w, 0.14, 0.14), m, e=(WORN,) * 4, bottom=True)
    k.tube((x, y, z + h), 0.25, 0.25, 0.4, glow("beacon", "#ff4d5e", 3.0), 6)


def door(k, x, y, m, knob, w=4.0, h=7.2, out=1, z=0.0):
    """Closed door standing just proud of a wall that faces +y (out=1) or -y (out=-1)."""
    k.box((x, y + out * 0.12, z + h / 2), (w, 0.24, h), m)
    for q in (0.27, 0.72):
        k.box((x, y + out * 0.27, z + h * q), (w * 0.66, 0.1, h * 0.32), m, e=(WORN,) * 4)
    k.box((x + w * 0.38, y + out * 0.42, z + h * 0.48), (0.3, 0.3, 0.3), knob)


def window(k, x, y, z, frame, w=3.4, h=3.6, color="#ffcf7a", out=1, strength=1.3):
    """Lit window with a cross frame and a sill, on a wall facing +y (out=1) or -y."""
    k.box((x, y + out * 0.05, z), (w, 0.1, h), glow("pane" + color, color, strength), e=(SEAM,) * 4)
    for cx, cz, sx, sz in ((0, h / 2, w + 0.5, 0.3), (-w / 2, 0, 0.3, h), (w / 2, 0, 0.3, h), (0, 0, 0.18, h), (0, 0, w, 0.18)):
        k.box((x + cx, y + out * 0.12, z + cz), (sx, 0.24, sz), frame, e=(WORN,) * 4, bottom=True)
    k.box((x, y + out * 0.3, z - h / 2 - 0.15), (w + 0.8, 0.7, 0.3), frame, e=(WORN,) * 4, bottom=True)


def banner(k, x, y, z, m, w=2.6, h=6.0, out=1):
    """Cloth hanging from z on a wall, with a cut point."""
    yy = y + out * 0.15
    a = [(x - w / 2, yy, z - h), (x + w / 2, yy, z - h), (x + w / 2, yy, z), (x - w / 2, yy, z)]
    if out < 0:
        a = [a[1], a[0], a[3], a[2]]
    k.quad(*a, m)
    b = [(a[0][0], yy, z - h), (x, yy, z - h - 1.3), (a[1][0], yy, z - h)]
    k.fan(b, m)
    k.box((x, yy, z), (w + 0.8, 0.3, 0.3), m, e=(WORN,) * 4, bottom=True)


def boulder(k, x, y, z, s, m, rng, below=False):
    """Chunky rock: a tapered lump. below=True: also hangs down to a point (floating rock)."""
    n, r = rng.choice((5, 6, 7)), rng.uniform(0, 6)
    k.tube((x, y, z), s, s * rng.uniform(0.55, 0.8), s * rng.uniform(0.6, 1.1), m, n, rot=r, e=(WORN, WORN, SEAM if below else DIRT, WORN))
    if below:
        A = [r + 2 * math.pi * i / n for i in range(n + 1)]
        tip, q = z - s * rng.uniform(1.1, 2.0), 0.16 * s
        for a, b in zip(A, A[1:]):
            k.quad((x + q * math.cos(a), y + q * math.sin(a), tip), (x + q * math.cos(b), y + q * math.sin(b), tip),
                   (x + s * math.cos(b), y + s * math.sin(b), z), (x + s * math.cos(a), y + s * math.sin(a), z), m, (WORN, WORN, DIRT, SEAM))


def rubble(k, x, y, r, n, m, rng, s=(0.4, 1.3)):
    """Scatter of fallen blocks."""
    for _ in range(n):
        a, d, q = rng.uniform(0, 6.28), r * rng.random() ** 0.5, rng.uniform(*s)
        k.box((x + d * math.cos(a), y + d * math.sin(a), q * 0.35), (q * 1.4, q, q * 0.7), m, rng.uniform(0, 90))


def plant_box(k, x, y, m, leaf, rng, w=6.0, d=2.2, h=1.5):
    k.box((x, y, h / 2), (w, d, h), m)
    for i in range(int(w * 1.3)):
        px = x - w / 2 + 0.5 + (w - 1) * (i + 0.5) / int(w * 1.3)
        k.tube((px, y + rng.uniform(-0.5, 0.5), h), rng.uniform(0.5, 0.8), 0.0, rng.uniform(1.0, 2.3), leaf, 5, rot=i)


# ------------------------------------------------------------------ scenery all the way round


def ring(rng, r, n, fn, jitter=0.2, cx=0.0, cy=0.0):
    """Call fn(x, y, yaw facing the middle) n times round a full circle: no side is ever empty."""
    for i in range(n):
        a = 2 * math.pi * (i + rng.uniform(-jitter, jitter)) / n
        q = r * rng.uniform(0.95, 1.08)
        fn(cx + q * math.cos(a), cy + q * math.sin(a), math.degrees(a) + 90)


def skyline(k, rng, mats, base=-70.0, near=86.0, far=135.0, cy=0.0, low=(2, 16), high=(20, 58), valley=None):
    """Two overlapping circles of buildings: low ones near, towers behind them closing the gaps.
    mats: a few window materials to mix. valley=(x half-width, top): towers at the back (-y) stay that low, to open a
    view of something in the sky."""
    for r, n, hh, w in ((near, 20, low, 30.0), (far, 26, high, 36.0)):
        def b(x, y, yaw, hh=hh, w=w):
            m, top = rng.choice(mats), rng.uniform(*hh)
            if valley and y < 0 and abs(x) < valley[0]:
                top = min(top, valley[1] * rng.uniform(0.6, 1.0))
            k.box((x, y, (base + top) / 2), (w * rng.uniform(0.95, 1.15), w * 0.8, top - base), m, yaw, e=(SEAM,) * 4)
            if rng.random() < 0.5:
                k.box((x, y, top + 3), (w * 0.45, w * 0.4, 6), m, yaw, e=(SEAM,) * 4)
        ring(rng, r, n, b, cy=cy)


def dunes(k, rng, m, r0=70.0, r1=230.0, rows=4, n=48, h=(5.0, 24.0), cy=0.0):
    """Rolling sand, closed all the way round: ridges that rise with distance."""
    R = [r0 + (r1 - r0) * i / (2.0 * rows) for i in range(2 * rows + 1)]
    Z = []
    for i in range(len(R)):
        top = h[0] + (h[1] - h[0]) * i / len(R)
        Z.append([0.0 if i == 0 else top * (rng.uniform(0.75, 1.15) if i % 2 else rng.uniform(0.25, 0.45)) for _ in range(n)])

    def p(i, j):
        a = 2 * math.pi * j / n
        return R[i] * math.cos(a), cy + R[i] * math.sin(a), Z[i][j % n]
    for i in range(len(R) - 1):
        for j in range(n):
            k.quad(p(i, j + 1), p(i, j), p(i + 1, j), p(i + 1, j + 1), m, (SEAM,) * 4)


def island(k, x, y, r, m, rng, top=None, z=0.0, deep=1.1, sides=22):
    """Floating ground: flat walkable top with a ragged edge, tapering to a point underneath."""
    A = [2 * math.pi * i / sides for i in range(sides)]
    R = [r * rng.uniform(0.9, 1.08) for _ in A]
    rim = [(x + q * math.cos(a), y + q * math.sin(a), z) for a, q in zip(A, R)]
    k.fan(rim, top or m)
    levels = [(1.0, 0.0)] + [(f, -r * deep * d) for f, d in ((0.86, 0.14), (0.55, 0.45), (0.22, 0.85), (0.02, 1.0))]
    L = [[(x + (p[0] - x) * f * (1 if i == 0 else rng.uniform(0.9, 1.1)), y + (p[1] - y) * f, z + dz) for p in rim] for i, (f, dz) in enumerate(levels)]
    for i in range(len(L) - 1):
        for j in range(sides):
            j2 = (j + 1) % sides
            k.quad(L[i + 1][j], L[i + 1][j2], L[i][j2], L[i][j], m, (WORN, WORN, SEAM, WORN if i == 0 else SEAM))


def sky_crack(x, y, z, length, rng, width=7.0, tilt=18.0, colors=("#7a3cff", "#ff5fd2", "#fff4ff"), yaw=0.0):
    """Glowing jagged split in the sky, drawn as three nested shapes, with side cracks. Faces +y when yaw is 0."""
    ca, sa, ct, st = (f(math.radians(v)) for v, f in ((yaw, math.cos), (yaw, math.sin), (tilt, math.cos), (tilt, math.sin)))

    def strip(pts, w, m, d):
        V, F, rng2 = [], [], random.Random(len(pts))             # same outline for the three nested shapes
        for i, (a, b) in enumerate(pts):
            q = w * math.sin(math.pi * i / (len(pts) - 1)) ** 0.7 * rng2.uniform(0.7, 1.15) / 2
            for s in (-q, q):
                u, v = (a + s) * ct - b * st, (a + s) * st + b * ct
                V.append((x + u * ca - d * sa, y + u * sa + d * ca, z + v))
        F = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(pts) - 1)]
        me = bpy.data.meshes.new("sky_crack")
        me.from_pydata(V, [], F)
        me.materials.append(m)
        ob = S._link(bpy.data.objects.new("sky_crack", me))
        ob.visible_shadow = False

    def line(x0, z0, ang, ln, n, jag):
        return [(x0 + math.sin(ang) * ln * i / n + (jag * rng.uniform(-1, 1) if 0 < i < n else 0),
                 z0 + math.cos(ang) * ln * i / n) for i in range(n + 1)]
    main = line(0, -length / 2, 0.0, length, 15, width * 0.42)
    arms = [line(main[i][0], main[i][1], a, length * f, 5, width * 0.2) for i, a, f in ((4, 1.0, 0.24), (6, -0.9, 0.3), (9, 0.8, 0.3), (11, -0.7, 0.22))]
    for i, c in enumerate(colors):
        m = glow("crack" + c, c, (1.0, 1.2, 1.8)[i])
        strip(main, width * (1.0, 0.62, 0.3)[i], m, 0.4 * i)
        for a in arms:
            strip(a, width * (0.45, 0.28, 0.12)[i], m, 0.4 * i)
