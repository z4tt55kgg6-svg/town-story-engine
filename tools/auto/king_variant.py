"""King Jax: the normal Jax plus a gold crown that sits on his hair. Run: python tools/auto/king_variant.py"""
import copy, json, math, os
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
A = os.path.join(R, "assets", "avatars_classic")
base, name = "jax", "jax_king"
d = copy.deepcopy(json.load(open(os.path.join(A, base, "avatar.json")))); d["name"] = name
dst = os.path.join(A, name); os.makedirs(dst, exist_ok=True)
for f in os.listdir(os.path.join(A, base)):
    if f.endswith(".png"):
        Image.open(os.path.join(A, base, f)).save(os.path.join(dst, f))
im = Image.new("RGBA", (32, 8), (250, 190, 20, 255))
for x in range(16, 32):
    for y in range(8):
        im.putpixel((x, y), (225, 29, 72, 255))
im.save(os.path.join(dst, "crown.png"))
top = max(p[1] for a in d["accessories"] if a["part"] == "Head" for p in a["verts"])
y0, r, N = top - 0.32, 0.62, 40
v, n, u, f = [], [], [], []
def ring(rad, y, sgn, h=None):
    k = len(v)
    for i in range(N):
        t = 2 * math.pi * i / N
        yy = y if h is None else y + h[i % 8]
        v.append([rad * math.cos(t), yy, rad * math.sin(t)]); n.append([sgn * math.cos(t), 0, sgn * math.sin(t)]); u.append([.2, .5])
    return k
H = [0, .1, .2, .3, .4, .3, .2, .1]                      # five points around the top
a, b = ring(r, y0, 1), ring(r * 1.08, y0 + .42, 1, H)
c, e = ring(r - .07, y0, -1), ring(r * 1.08 - .07, y0 + .42, -1, H)
for i in range(N):
    j = (i + 1) % N
    f += [[a + i, b + j, a + j], [a + i, b + i, b + j], [c + i, c + j, e + j], [c + i, e + j, e + i],
          [b + i, e + i, e + j], [b + i, e + j, b + j]]
for q in range(5):                                       # a red jewel under every point
    t = 2 * math.pi * (q * 8 + 4) / N
    ox, oz = math.cos(t), math.sin(t); k = len(v)
    cx, cz, cy = r * 1.05 * ox, r * 1.05 * oz, y0 + .3
    for du, dy, dr in ((-.11, 0, 0), (0, .13, 0), (.11, 0, 0), (0, -.13, 0), (0, 0, .09)):
        v.append([cx - oz * du + ox * dr, cy + dy, cz + ox * du + oz * dr]); n.append([ox, 0, oz]); u.append([.75, .5])
    for i in range(4):
        f.append([k + i, k + (i + 1) % 4, k + 4]); f.append([k + (i + 1) % 4, k + i, k + 4])
d["accessories"].append(dict(id=2, name="crown", part="Head", texture="crown.png", tint=[1, 1, 1], verts=v, normals=n, uvs=u, faces=f))
json.dump(d, open(os.path.join(dst, "avatar.json"), "w"))
sp = json.load(open(os.path.join(R, "avatars_classic", base + ".json"))); sp.update(name=name, role="Jax with a crown")
json.dump(sp, open(os.path.join(R, "avatars_classic", name + ".json"), "w"), indent=2)
print("ok, hair top", round(top, 2))
