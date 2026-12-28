"""Leo from other days: the same Leo in another colour (Tuesday blue, Wednesday green, Thursday purple, Saturday orange)."""
import colorsys, copy, json, os
import numpy as np
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
A = os.path.join(R, "assets", "avatars_classic")
base = "red"


def shift(src, dst, hue, sat=1.0, val=1.0):
    """Only strong red pixels change colour; skin, hair and jeans stay."""
    im = np.asarray(Image.open(src).convert("RGBA")).astype(float) / 255
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    mx, mn = im[..., :3].max(-1), im[..., :3].min(-1)
    s = (mx - mn) / np.maximum(mx, 1e-6)
    m = (r == mx) & (s > .62) & (np.abs(g - b) < .22 * np.maximum(mx, .15) + .02)
    c = np.array(colorsys.hsv_to_rgb(hue, 1, 1))
    new = mx[..., None] * val * (1 - np.clip(s * sat, 0, 1)[..., None] * (1 - c))
    out = im.copy(); out[..., :3] = np.where(m[..., None], new, im[..., :3])
    Image.fromarray((out * 255).clip(0, 255).astype("uint8")).save(dst)
    return m.mean()


def make(name, role, *look):
    d = copy.deepcopy(json.load(open(os.path.join(A, base, "avatar.json")))); d["name"] = name
    dst = os.path.join(A, name); os.makedirs(dst, exist_ok=True)
    for f in os.listdir(os.path.join(A, base)):
        if f.endswith(".png"):
            p, q = os.path.join(A, base, f), os.path.join(dst, f)
            if f.startswith("face"):
                Image.open(p).save(q)
            else:
                print(name, f, "%.2f" % shift(p, q, *look))
    json.dump(d, open(os.path.join(dst, "avatar.json"), "w"))
    sp = json.load(open(os.path.join(R, "avatars_classic", base + ".json"))); sp.update(name=name, role=role)
    json.dump(sp, open(os.path.join(R, "avatars_classic", name + ".json"), "w"), indent=2)


make("red_tue", "Leo from Tuesday, in blue", .60, 1.0, 1.15)
make("red_wed", "Leo from Wednesday, in green", .37, .95, .95)
make("red_thu", "Leo from Thursday, in purple", .77, .9, 1.1)
make("red_sat", "Leo from Saturday, in orange", .085, 1.0, 1.25)
