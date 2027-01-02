"""Leo's baby brother Max: the baby with a gold crown, with (baby_king) and without (baby_talk) his pacifier, and fired (baby_plain). Blond, so he isn't mistaken for Leo."""
import copy, json, os
import numpy as np
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
A = os.path.join(R, "assets", "avatars_classic")
base = json.load(open(os.path.join(A, "red_baby", "avatar.json")))
crown = [a for a in json.load(open(os.path.join(A, "jax_king", "avatar.json")))["accessories"] if a.get("name") == "crown"][0]
lo = min(p[1] for p in crown["verts"])
for name, paci, king in (("baby_king", True, True), ("baby_talk", False, True), ("baby_plain", False, False)):
    d = copy.deepcopy(base); d["name"] = name
    dst = os.path.join(A, name); os.makedirs(dst, exist_ok=True)
    for f in os.listdir(os.path.join(A, "red_baby")):
        if f.endswith(".png"):
            Image.open(os.path.join(A, "red_baby", f)).save(os.path.join(dst, f))
    Image.open(os.path.join(A, "jax_king", "crown.png")).save(os.path.join(dst, "crown.png"))
    im = np.asarray(Image.open(os.path.join(dst, "acc_10376960504.png")).convert("RGBA")).astype(float)
    g = im[..., :3].mean(-1); g = (g - g.min()) / max(1, g.max() - g.min())
    col = np.array([150, 95, 30]) + g[..., None] * np.array([105, 115, 75])
    Image.fromarray(np.dstack([col, im[..., 3]]).clip(0, 255).astype("uint8")).save(os.path.join(dst, "acc_10376960504.png"))
    for f in ("body.png", "acc_6413944746.png"):             # red shirt and hat -> light blue
        im = np.asarray(Image.open(os.path.join(dst, f)).convert("RGBA")).astype(float)
        r, g, b = im[..., 0], im[..., 1], im[..., 2]
        red = np.clip((r - np.maximum(g, b) * 1.45) / 30, 0, 1)[..., None] * (np.abs(g - b) < 45)[..., None]
        new = np.stack([r * .45 + 20, r * .95 + 40, r * 1.15 + 60], -1).clip(0, 255)
        im[..., :3] = im[..., :3] * (1 - red) + new * red
        Image.fromarray(im.astype("uint8")).save(os.path.join(dst, f))
    d["accessories"] = [a for a in d["accessories"] if paci or a.get("name") != "pacifier"]
    top = max(p[1] for a in d["accessories"] if a["part"] == "Head" for p in a["verts"])
    c = copy.deepcopy(crown); c["id"] = 3
    c["verts"] = [[x * 1.2, top - .42 + (y - lo) * 1.25, z * 1.2] for x, y, z in c["verts"]]
    if king:
        d["accessories"].append(c)
    json.dump(d, open(os.path.join(dst, "avatar.json"), "w"))
    sp = json.load(open(os.path.join(R, "avatars_classic", "red_baby.json"))); sp.update(name=name, role="Leo's baby brother, the boss")
    json.dump(sp, open(os.path.join(R, "avatars_classic", name + ".json"), "w"), indent=2)
print("ok")
