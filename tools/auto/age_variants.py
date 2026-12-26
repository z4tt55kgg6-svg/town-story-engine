"""Old and baby versions of the cast, remixed from the pieces already here (no Roblox needed): python tools/auto/age_variants.py"""
import copy, json, math, os
import numpy as np
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
A = os.path.join(R, "assets", "avatars_classic")
load = lambda n: json.load(open(os.path.join(A, n, "avatar.json")))
BEARD = load("santa")["accessories"][1]
STUB = load("pizza_guy")["accessories"][1]


def tex(src, dst, lo, hi):
    """Recolour hair to greys between lo and hi, keeping its shading."""
    m = np.asarray(Image.open(src).convert("RGBA")).astype(float)
    g = m[..., :3].mean(-1)
    g = (g - g.min()) / max(1, g.max() - g.min())
    out = lo + (hi - lo) * g[..., None] * np.ones(3)
    Image.fromarray(np.dstack([out, m[..., 3]]).astype("uint8")).save(dst)


def make(name, base, role, grey=None, beard=None, length=1.0, shade=None, head=1.0, paci=None):
    d = copy.deepcopy(load(base)); d["name"] = name
    dst = os.path.join(A, name); os.makedirs(dst, exist_ok=True)
    for f in ("body.png", "face.png"):
        Image.open(os.path.join(A, base, f)).save(os.path.join(dst, f))
    keep = []
    for a in d["accessories"]:
        if beard is STUB and a["id"] == STUB["id"]:
            continue
        if beard is BEARD and a["id"] == STUB["id"]:
            continue
        src = os.path.join(A, base, a["texture"])
        hair = base != "red" or a["id"] == 10376960504
        if base == "pizza_guy":
            hair = False
        if grey and hair:
            tex(src, os.path.join(dst, a["texture"]), *grey)
        else:
            Image.open(src).save(os.path.join(dst, a["texture"]))
        keep.append(a)
    if beard:
        b = copy.deepcopy(beard); b["texture"] = "beard.png"
        b["verts"] = [[x, -0.05 + (y + 0.05) * length, z] for x, y, z in b["verts"]]
        tex(os.path.join(A, "santa" if beard is BEARD else "pizza_guy", beard["texture"]), os.path.join(dst, "beard.png"), *shade[:2])
        if len(shade) > 2:                                         # tint (brown beard)
            m = np.asarray(Image.open(os.path.join(dst, "beard.png"))).astype(float)
            m[..., :3] *= np.array(shade[2]); Image.fromarray(m.clip(0, 255).astype("uint8")).save(os.path.join(dst, "beard.png"))
        keep.append(b)
    if paci:                                                       # a pacifier over the mouth (front of a head is -z)
        Image.new("RGBA", (8, 8), paci).save(os.path.join(dst, "paci.png"))
        v, n, u, f = [], [], [], []
        for r, z0, z1 in ((0.24, -0.6, -0.68), (0.11, -0.68, -0.84)):
            k0 = len(v); N = 18
            for zz in (z0, z1):
                for i in range(N):
                    t = 2 * math.pi * i / N
                    v.append([r * math.cos(t), -0.24 + r * math.sin(t), zz]); n.append([math.cos(t), math.sin(t), 0]); u.append([.5, .5])
            c = len(v); v.append([0, -0.24, z1]); n.append([0, 0, -1]); u.append([.5, .5])
            for i in range(N):
                j = (i + 1) % N
                f += [[k0 + i, k0 + j, k0 + N + j], [k0 + i, k0 + N + j, k0 + N + i], [k0 + N + i, k0 + N + j, c]]
        keep.append(dict(id=1, name="pacifier", part="Head", texture="paci.png", tint=[1, 1, 1], verts=v, normals=n, uvs=u, faces=f))
    d["accessories"] = keep
    if head != 1.0:                                                # big baby head, growing up from the neck
        for p in [d["parts"]["Head"]] + [a for a in keep if a["part"] == "Head"]:
            p["verts"] = [[x * head, -0.5 + (y + 0.5) * head, z * head] for x, y, z in p["verts"]]
    json.dump(d, open(os.path.join(dst, "avatar.json"), "w"))
    sp = json.load(open(os.path.join(R, "avatars_classic", base + ".json"))); sp.update(name=name, role=role)
    json.dump(sp, open(os.path.join(R, "avatars_classic", name + ".json"), "w"), indent=2)


BROWN = (70, 150, (1.0, 0.68, 0.42)); BLACK = (18, 60); GREY = (110, 200); WHITE = (190, 252)
make("red_45", "red", "Leo looking 45", beard=STUB, shade=BROWN)
make("red_60", "red", "Leo looking 60", grey=GREY, beard=STUB, shade=GREY)
make("red_80", "red", "Leo looking 80", grey=WHITE, beard=BEARD, length=1.7, shade=WHITE)
make("red_baby", "red", "Leo as a baby", head=1.35, paci=(56, 189, 248, 255))
make("mia_old", "mia", "Mia as a tiny old lady", grey=(150, 235))
make("mia_baby", "mia", "Mia as a baby", head=1.35, paci=(244, 114, 182, 255))
make("kai_21", "kai", "Kai with a beard", beard=STUB, shade=BLACK)
make("pizza_old", "pizza_guy", "pizza guy, 60 years later", beard=BEARD, length=2.6, shade=(150, 230))
make("dex_old", "dex", "Dex as an old man", grey=WHITE, beard=BEARD, length=1.2, shade=WHITE)
make("fogg_baby", "fogg", "the uncle, a baby with a moustache", head=1.35)
