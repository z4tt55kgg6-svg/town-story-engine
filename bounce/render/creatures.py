"""Bug creatures for the cooties story (2026-11-19): chunky Roblox-style bugs built from bevelled parts.

Styles (all face +y at yaw 0, base at z = 0, kid-sized so `scale` sets the size the same way turkeys do):
  beetle      a kid turned into a beetle: green shell, big cartoon eyes      ("beetle:#ef4444" adds a cap in that colour)
  ladybug     red shell with black dots                                       ("ladybug:sash" adds the mayor's sash)
  firefly     dark body, glowing yellow tail, flapping wings (fly it with "z")
  cootie      the small cootie bug that spreads it (green, big eyes); scale 0.3-0.5 for swarms
  queen       the Cootie Queen: crowned, angry face, purple-spotted, big wings; use scale 3.5-4.5
  dog         a friendly brown dog with floppy ears and a red collar (scale 0.8)
  gatekeeper  the maze's stone giant ("gatekeeper[:reach|:wide][:red]"); use scale 3.5-4.5

  meatball / cookie / pizza / sandwich / pudding   hungry lunch with a face (finish_lunch). Options after ":":
              "open" (mouth wide open), "asleep" (eyes shut), "worried". meatball is about 2.3 studs tall at scale 1
  floor       the hungry floor (picked_last): a toothy mouth lying flat in the ground, two big eyes behind it.
              The person stands in the middle of the mouth; pair with the "swallowed" / "spat" verbs.
              "floor" grins shut, "floor:open" gapes, "floor:sick" has a tummy ache, "floor:asleep"
  clock       the Town Clock (five_minutes): a big round clock with arms, legs and a toothy grin, about 5.7 tall at
              scale 1. "clock:open" (mouth wide open), "clock:worried", "clock:asleep"
  lostbox     the hungry Lost and Found box (lost_found): a chunky orange crate, 5.4 wide, 4.9 tall at scale 1, hollow
              (a person can stand inside when it is open). Its lid is the top jaw and holds the eyes. Options: "open",
              "half" (closing), "locked" (padlock), "burp", "worried", "left" / "right" (looks that way), "grin"

Wing pivots are empties named "bugwing_L/R"; sets.prop() keyframes their flap along the prop's path.
Used through the turkey/creature system: plan beat "turkeys": [{"id": "q", "style": "queen", "scale": 4, ...}].
"""
import math

import proplib

STYLES = ("beetle", "ladybug", "firefly", "cootie", "queen", "dog", "gatekeeper",
          "meatball", "cookie", "pizza", "sandwich", "pudding", "floor", "clock", "lostbox")


def _eyes(k, x0, y, z, r=0.32, angry=False):
    for sx in (-1, 1):
        k.sphere(r, (sx * x0, y, z), "#ffffff", scale=(1, 0.55, 1.15), rough=0.3)
        k.sphere(r * 0.48, (sx * x0 * 0.92, y + r * 0.42, z - r * 0.15), "#111111", scale=(1, 0.5, 1), rough=0.2)
        k.sphere(r * 0.14, (sx * x0 * 0.86, y + r * 0.62, z), "#ffffff", rough=0.2)           # catch-light
        if angry:
            k.box((r * 2.2, 0.18, 0.2), (sx * x0, y + 0.05, z + r * 1.25), "#111111", rot=(0, sx * 22, 0), bevel=0.05)


def _legs(k, color, n=3, half_w=1.1, ys=(0.9, 0.0, -0.9), z=0.75, thick=0.22, reach=0.9):
    for sx in (-1, 1):
        for y in ys[:n]:
            k.box((reach, thick, thick), (sx * (half_w + reach / 2 - 0.1), y, z), color, rot=(0, sx * -20, 0), bevel=0.06)
            k.box((thick, thick, z + 0.1), (sx * (half_w + reach - 0.15), y, (z + 0.1) / 2), color, bevel=0.06)


def _antennae(k, x0, y, z, color, tip, length=1.1):
    for sx in (-1, 1):
        k.box((0.1, 0.1, length), (sx * x0, y + 0.25, z + length / 2), color, rot=(-25, sx * 20, 0), bevel=0.03)
        k.sphere(0.16, (sx * (x0 + 0.2), y + 0.55, z + length * 0.95), tip)


def _wings(k, x0, y, z, L, W, color="#dff6ff", emit=0.35, tilt=20):
    """Two wing pivots (bugwing_L / bugwing_R) at the back; each holds a translucent-looking pane + a vein."""
    import bpy
    for sx, nm in ((-1, "L"), (1, "R")):
        piv = bpy.data.objects.new("bugwing_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * x0, y, z)
        piv["side"] = sx
        w = k.sphere(1.0, (0, 0, 0), color, scale=(L / 2, W / 2, 0.05), emit=emit, rough=0.2)   # oval wing
        v = k.box((L * 0.85, 0.08, 0.07), (0, 0, 0), "#7dd3fc", bevel=0.02)                     # vein
        for o in (w, v):
            o.parent = piv
            o.location = (sx * L / 2, -W * 0.3, 0.0 if o is w else 0.05)
            o.rotation_euler = (0, 0, math.radians(sx * -tilt))


def beetle(k, cap=None, shell="#2fa84f", dots=None):
    dark = "#14532d" if not dots else "#111111"
    k.box((2.3, 3.0, 0.6), (0, -0.1, 0.75), "#1f2937", bevel=0.2)                          # belly
    k.sphere(1.45, (0, -0.25, 1.35), shell, scale=(0.95, 1.2, 0.62), rough=0.25)           # shell
    k.box((0.09, 3.2, 0.12), (0, -0.25, 2.25), dark, rot=(0, 0, 0), bevel=0.02)             # wing-case split
    if dots:
        for (x, y) in ((-0.7, 0.4), (0.7, 0.4), (-0.85, -0.7), (0.85, -0.7), (-0.4, -1.5), (0.4, -1.5), (0, 0.9)):
            k.sphere(0.28, (x, y - 0.25, 2.0 - 0.15 * abs(x)), "#111111", scale=(1, 1, 0.45), rough=0.3)
    k.box((1.5, 1.2, 1.15), (0, 1.7, 1.3), "#1f2937", bevel=0.3)                            # head
    _eyes(k, 0.42, 2.25, 1.55, r=0.3)
    k.box((0.5, 0.1, 0.12), (0, 2.32, 0.95), "#111111", bevel=0.03)                         # mouth
    _antennae(k, 0.35, 1.9, 1.85, "#111111", "#111111")
    _legs(k, "#111111", half_w=1.0, ys=(0.8, -0.1, -1.0), z=0.7)
    if cap:                                                                                 # the kid's cap
        k.box((1.3, 1.2, 0.45), (0, 1.65, 2.05), cap, bevel=0.15)
        k.box((1.2, 0.8, 0.12), (0, 2.4, 1.86), cap, bevel=0.04)


def ladybug(k, sash=False):
    beetle(k, shell="#e11d2e", dots=True)
    if sash:
        k.box((0.35, 0.12, 2.6), (0, 0.5, 1.75), "#facc15", rot=(55, 0, 90), bevel=0.04)


def firefly(k):
    k.box((1.3, 1.4, 1.1), (0, 0.4, 1.5), "#3f2a1d", bevel=0.3)                             # thorax
    k.box((1.15, 1.8, 1.0), (0, -1.1, 1.35), "#fde047", emit=3.0, bevel=0.35)               # glowing tail
    k.box((1.1, 1.0, 1.0), (0, 1.5, 1.6), "#1f2937", bevel=0.3)                             # head
    k.box((1.25, 0.5, 0.25), (0, 1.3, 2.15), "#ef4444", bevel=0.08)                         # red head shield
    _eyes(k, 0.32, 2.0, 1.65, r=0.26)
    _antennae(k, 0.25, 1.6, 2.0, "#111111", "#111111", length=1.0)
    _legs(k, "#111111", half_w=0.6, ys=(0.7, 0.2, -0.3), z=0.85, thick=0.16, reach=0.6)
    _wings(k, 0.35, 0.2, 2.1, 2.3, 1.3)


def cootie(k):
    k.sphere(1.0, (0, -0.1, 1.15), "#5fd13f", scale=(1.0, 1.2, 0.85), rough=0.4)            # round body
    for (x, y, z) in ((-0.55, -0.6, 1.7), (0.6, -0.2, 1.8), (0.0, -1.1, 1.3), (0.7, -0.9, 1.1)):
        k.sphere(0.22, (x, y, z), "#3c9a2a", scale=(1, 1, 0.5), rough=0.4)
    k.sphere(0.75, (0, 1.05, 1.4), "#7ee05a", rough=0.4)                                     # head
    _eyes(k, 0.3, 1.62, 1.55, r=0.3)
    k.box((0.45, 0.1, 0.1), (0, 1.78, 1.05), "#14532d", bevel=0.03)
    _antennae(k, 0.3, 1.05, 2.0, "#14532d", "#a3e635", length=0.9)
    _legs(k, "#14532d", half_w=0.85, ys=(0.6, -0.1, -0.8), z=0.6, thick=0.17, reach=0.7)


def queen(k):
    body, spot, dark = "#4fbf35", "#7c3aed", "#14532d"
    k.sphere(1.3, (0, -1.4, 1.5), body, scale=(1.0, 1.35, 0.8), rough=0.35)                 # abdomen
    k.box((2.1, 1.6, 1.6), (0, 0.4, 1.7), body, bevel=0.4)                                   # thorax
    for (x, y, z) in ((-0.7, -1.2, 2.3), (0.75, -1.8, 2.1), (0.1, -2.5, 1.8), (-0.9, -2.2, 1.3), (0.9, -0.7, 2.2)):
        k.sphere(0.3, (x, y, z), spot, scale=(1, 1, 0.5), rough=0.3)
    k.box((2.0, 1.7, 1.7), (0, 1.75, 2.35), "#5fd13f", bevel=0.45)                           # big head
    _eyes(k, 0.48, 2.6, 2.55, r=0.38, angry=True)
    k.box((1.0, 0.12, 0.2), (0, 2.66, 1.85), "#111111", bevel=0.04)                          # frown
    for sx in (-1, 1):                                                                       # mandibles
        k.box((0.25, 0.8, 0.25), (sx * 0.45, 2.75, 1.55), dark, rot=(0, 0, sx * 25), bevel=0.08)
    gold = "#facc15"
    k.box((1.5, 1.2, 0.3), (0, 1.75, 3.35), gold, bevel=0.08)                                # crown band
    for i, x in enumerate((-0.55, 0.0, 0.55)):
        k.cyl(0.22, 0.6, (x, 1.75 + (0.35 if i == 1 else 0.0), 3.75), gold, r2=0.02, sides=4, bevel=0.0)
        k.sphere(0.1, (x, 2.3, 3.4), ("#ef4444", "#3b82f6", "#ef4444")[i])
    _antennae(k, 0.55, 1.75, 3.3, dark, "#a3e635", length=1.3)
    _legs(k, dark, half_w=1.0, ys=(0.9, 0.0, -0.9), z=1.0, thick=0.3, reach=1.2)
    _wings(k, 0.6, -0.2, 2.6, 3.2, 1.8, color="#e9d5ff", emit=0.4, tilt=25)


def dog(k, coat="#c58a50"):
    k.box((1.3, 2.6, 1.2), (0, 0, 1.55), coat, bevel=0.3)                                  # body
    k.box((1.15, 1.1, 1.05), (0, 1.55, 2.35), coat, bevel=0.3)                             # head
    k.box((0.7, 0.7, 0.5), (0, 2.25, 2.15), "#e8c79c", bevel=0.18)                         # snout
    k.sphere(0.16, (0, 2.62, 2.3), "#111111", rough=0.3)                                   # nose
    k.box((0.4, 0.04, 0.12), (0, 2.6, 1.98), "#7f1d1d", bevel=0.03)                        # mouth
    k.box((0.3, 0.15, 0.32), (0, 2.5, 1.8), "#f472b6", bevel=0.08)                         # tongue
    for sx in (-1, 1):
        k.sphere(0.13, (sx * 0.3, 2.1, 2.6), "#111111", rough=0.2)                         # eyes
        k.sphere(0.04, (sx * 0.27, 2.21, 2.65), "#ffffff", rough=0.2)
        k.box((0.3, 0.45, 0.7), (sx * 0.62, 1.4, 2.5), "#7c4a24", rot=(0, sx * -15, 0), bevel=0.1)   # floppy ears
        for y in (0.9, -0.9):
            k.box((0.38, 0.38, 1.0), (sx * 0.4, y, 0.5), coat, bevel=0.1)                  # legs
            k.box((0.42, 0.5, 0.18), (sx * 0.4, y + 0.08, 0.09), "#e8c79c", bevel=0.06)    # paws
    k.box((0.22, 0.9, 0.22), (0, -1.6, 2.2), coat, rot=(-40, 0, 0), bevel=0.08)            # tail
    k.box((1.2, 0.2, 0.25), (0, 1.0, 2.0), "#ef4444", bevel=0.06)                          # collar


def gatekeeper(k, pose="down", red=False):
    """The maze's Gatekeeper (2026-11-20): a hunched stone giant, mossy, heavy brow, glowing eyes (cyan, or red when
    it hunts), a big nose (it sniffs) and arms so long the fists hang by its ankles. Kid-sized like the other
    creatures: about 7.3 tall at scale 1, so scale 3.5-4.5 makes it 26-33 studs (the maze walls are 36).
    pose: "down" (arms hanging), "reach" (both arms straight forward, hands open), "wide" (arms out to the sides,
    wall to wall). Build variants and swap them with show/hide to change pose or eye colour."""
    import bpy
    st, st2, moss = "#a2a6aa", "#b3b6b8", "#4f9a3f"
    eye = "#ff2a2a" if red else "#5ef2ff"
    dark = eye                                                         # cracks glow with the eyes (reads at night)
    for sx in (-1, 1):                                                                    # legs + feet
        k.box((1.2, 1.3, 2.4), (sx * 0.8, -0.1, 1.3), st, rough=0.9, bevel=0.12)
        k.box((1.5, 1.9, 0.6), (sx * 0.8, 0.15, 0.3), st2, rough=0.9, bevel=0.12)
        k.box((0.7, 0.12, 0.07), (sx * 0.8, 0.56, 1.6), dark, emit=2.5, rough=0.9, bevel=0.0)       # knee crack
    k.box((2.9, 1.5, 0.9), (0, -0.1, 2.9), st2, rough=0.9, bevel=0.15)                   # hips
    k.box((3.8, 2.1, 2.9), (0, 0.1, 4.7), st, rot=(10, 0, 0), rough=0.9, bevel=0.2)       # hunched torso
    k.box((1.6, 0.12, 0.08), (0.6, 1.2, 4.2), dark, rot=(10, 0, 20), emit=2.5, rough=0.9, bevel=0.0)    # cracks
    k.box((0.08, 0.12, 1.0), (-0.9, 1.2, 5.2), dark, rot=(10, 12, 0), emit=2.5, rough=0.9, bevel=0.0)
    for sx in (-1, 1):                                                                    # mossy shoulders
        k.box((1.5, 1.9, 0.5), (sx * 1.6, 0.0, 6.25), moss, rough=0.95, bevel=0.15)
    k.box((2.2, 2.0, 1.8), (0, 0.75, 6.8), st2, rough=0.9, bevel=0.2)                     # head
    k.box((2.4, 0.7, 0.55), (0, 1.75, 7.35), st, rough=0.9, bevel=0.12)                   # heavy brow
    for sx in (-1, 1):
        k.box((0.6, 0.12, 0.3), (sx * 0.5, 1.78, 6.95), eye, emit=9.0, rough=0.4, bevel=0.03)   # glowing eyes
    k.box((0.55, 0.7, 0.75), (0, 1.95, 6.55), st, rough=0.9, bevel=0.12)                  # big nose
    k.box((1.3, 0.12, 0.14), (0, 1.77, 6.0), "#2b2f36", rough=0.9, bevel=0.0)                  # stone mouth slit
    k.box((1.2, 1.4, 0.4), (0.2, 0.6, 7.85), moss, rough=0.95, bevel=0.12)                # moss on its head
    for sx, nm in ((-1, "L"), (1, "R")):                                                  # long arms on pivots
        piv = bpy.data.objects.new("gk_arm_" + nm, None)
        bpy.context.scene.collection.objects.link(piv)
        piv.parent = k.root
        piv.location = (sx * 2.35, 0.2, 6.0)
        parts = [k.box((1.1, 1.1, 2.8), (0, 0, -1.4), st, rough=0.9, bevel=0.12),        # upper arm
                 k.box((1.2, 1.2, 2.6), (0, 0.05, -4.0), st2, rough=0.9, bevel=0.12),     # forearm
                 k.box((1.6, 1.4, 1.3), (0, 0.1, -5.9), st, rough=0.9, bevel=0.15),       # big hand
                 k.box((0.35, 0.4, 0.8), (-0.5, 0.55, -6.7), st2, rough=0.9, bevel=0.06),  # fingers
                 k.box((0.35, 0.4, 0.8), (0.0, 0.6, -6.75), st2, rough=0.9, bevel=0.06),
                 k.box((0.35, 0.4, 0.8), (0.5, 0.55, -6.7), st2, rough=0.9, bevel=0.06),
                 k.box((0.6, 0.12, 0.07), (0.1, 0.6, -2.6), dark, emit=2.5, rough=0.9, bevel=0.0)]    # elbow crack
        for o in parts:
            loc = o.location.copy()
            o.parent = piv
            o.location = loc
        if pose == "reach":
            piv.rotation_euler = (math.radians(95), 0, math.radians(sx * 6))
        elif pose == "wide":
            piv.rotation_euler = (math.radians(-15), math.radians(sx * 95), 0)
        else:
            piv.rotation_euler = (math.radians(6), math.radians(sx * 6), 0)


def _angry_brows(k, w, y, z, r):
    for sx in (-1, 1):                                       # low at the nose, high outside
        k.box((r * 2.1, 0.16, 0.14), (sx * w, y + 0.1, z + r * 1.15), "#111111", rot=(0, sx * -24, 0), bevel=0.04)


def _face(k, y, z, w=0.4, r=0.26, opt=""):
    """Cartoon food face on the +y side: eyes + a toothy grin, a wide-open mouth ("open"), or asleep / worried."""
    if "asleep" in opt:
        for sx in (-1, 1):
            k.box((r * 1.7, 0.08, 0.07), (sx * w, y + 0.04, z), "#2b120a", rot=(0, sx * 10, 0), bevel=0.02)
        return
    _eyes(k, w, y, z, r=r)
    if "worried" not in opt:
        _angry_brows(k, w, y, z, r)
    if "worried" in opt:
        for sx in (-1, 1):
            k.box((r * 2.0, 0.14, 0.1), (sx * w, y + 0.05, z + r * 1.5), "#111111", rot=(0, sx * 24, 0), bevel=0.03)
        k.sphere(0.16, (0, y + 0.06, z - r * 2.4), "#3b0a0a", scale=(1.0, 0.5, 1.2))
        return
    big = "open" in opt
    mw, mh = (w * 1.75, r * 1.75) if big else (w * 1.45, r * 0.72)
    mz = z - r * (2.9 if big else 2.2)
    k.sphere(1.0, (0, y, mz), "#3b0a0a", scale=(mw, 0.2, mh), rough=0.6)
    if big:
        k.sphere(1.0, (0, y + 0.08, mz - mh * 0.45), "#f0567a", scale=(mw * 0.6, 0.16, mh * 0.42), rough=0.4)
    n = 5 if big else 4
    for i in range(n):
        x = (i - (n - 1) / 2) * mw * 1.5 / n
        top = mh * math.sqrt(max(0.0, 1 - (x / mw) ** 2))
        k.box((mw * 0.24, 0.14, r * 0.42), (x, y + 0.15, mz + top - r * 0.16), "#ffffff", bevel=0.03)


def meatball(k, opt=""):
    import random
    rng = random.Random(7)
    k.sphere(1.12, (0, 0, 1.12), "#8a4a2b", rough=0.75)
    for i in range(46):                                      # lumps, so it reads as meat and not as a ball
        u, a = rng.uniform(-0.9, 0.95), rng.uniform(0, 2 * math.pi)
        c = math.sqrt(1 - u * u)
        x, y, z = c * math.cos(a), c * math.sin(a), u
        if y > 0.55 and abs(x) < 0.75:
            continue
        k.sphere(rng.uniform(0.13, 0.24), (x * 1.06, y * 1.06, 1.12 + z * 1.06),
                 rng.choice(("#7a3f24", "#9a5633", "#6d3720")), rough=0.8)
    k.sphere(1.0, (0, -0.05, 1.86), "#d62718", scale=(0.92, 0.92, 0.46), rough=0.2)              # tomato sauce cap
    for a, L in ((20, 0.5), (75, 0.28), (115, 0.34), (165, 0.6), (215, 0.45), (265, 0.65), (320, 0.5)):
        r_ = math.radians(a)
        k.sphere(0.17, (0.97 * math.cos(r_), 0.97 * math.sin(r_), 1.82 - L * 0.5), "#d62718", scale=(1, 1, 1.4 + L * 2), rough=0.2)
    for x, y, ro in ((0.2, 0.2, 20), (-0.35, -0.1, 70), (0.4, -0.4, 120), (-0.1, 0.5, 160)):    # parmesan
        k.box((0.24, 0.07, 0.05), (x, y, 2.3 - 0.25 * (x * x + y * y)), "#fff3c4", rot=(0, 0, ro), bevel=0.02)
    _face(k, 0.98, 1.36, w=0.38, r=0.25, opt=opt)


def cookie_monster(k, opt=""):
    import random
    rng = random.Random(4)
    k.cyl(1.35, 0.55, (0, 0, 1.45), "#d29a55", rot=(90, 0, 0), sides=32, bevel=0.16)
    for i in range(13):
        a, d = rng.uniform(0, 2 * math.pi), rng.uniform(0.75, 1.15)
        k.box((0.26, 0.14, 0.24), (d * math.cos(a), 0.3, 1.45 + d * math.sin(a)), "#4a2713", rot=(0, rng.uniform(0, 90), 0), bevel=0.05)
    _face(k, 0.3, 1.75, w=0.4, r=0.27, opt=opt)


def pizza_monster(k, opt=""):
    import bmesh
    bm = bmesh.new()
    pts = ((-1.45, 2.9), (1.45, 2.9), (0.0, 0.0))
    fr = [bm.verts.new((x, 0.2, z)) for x, z in pts]
    bk = [bm.verts.new((x, -0.2, z)) for x, z in pts]
    bm.faces.new(fr)
    bm.faces.new(bk[::-1])
    for i in range(3):
        j = (i + 1) % 3
        bm.faces.new((fr[i], bk[i], bk[j], fr[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    k._ob(bm, "#fbbf3c", (0, 0, 0), (0, 0, 0), 0.5, 0.0, 0.07, False)
    k.cyl(0.32, 3.1, (0, 0, 2.95), "#c9803a", rot=(0, 90, 0), bevel=0.12)
    for x, z in ((-0.95, 2.4), (0.95, 2.45), (0.0, 0.75)):
        k.cyl(0.24, 0.1, (x, 0.23, z), "#c0271b", rot=(90, 0, 0), bevel=0.02)
    _face(k, 0.22, 2.2, w=0.34, r=0.25, opt=opt)


def sandwich(k, opt=""):
    k.box((2.5, 1.5, 0.5), (0, 0, 0.3), "#e2ad66", bevel=0.18)
    k.box((2.7, 1.65, 0.14), (0, 0, 0.62), "#6cc24a", bevel=0.05)
    k.box((2.4, 1.3, 0.8), (0, -0.1, 0.98), "#3b0a0a", bevel=0.05)
    k.box((2.6, 1.6, 0.14), (0, 0, 1.4), "#ffcf3f", bevel=0.05)
    k.box((2.6, 1.55, 0.14), (0, 0, 1.54), "#e8604c", bevel=0.05)
    k.box((2.5, 1.5, 0.75), (0, 0, 1.95), "#e2ad66", bevel=0.28)
    for i in range(6):
        k.box((0.2, 0.12, 0.26), (-1.0 + i * 0.4, 0.62, 1.22), "#ffffff", bevel=0.04)
    _eyes(k, 0.45, 0.72, 2.02, r=0.3)
    _angry_brows(k, 0.45, 0.72, 2.02, 0.3)


def pudding(k, opt=""):
    k.cyl(1.35, 0.12, (0, 0, 0.06), "#f8fafc", sides=32)
    k.cyl(1.1, 1.3, (0, 0, 0.75), "#f7cf6b", r2=0.82, sides=32, rough=0.2, bevel=0.12)
    k.cyl(0.86, 0.22, (0, 0, 1.44), "#8a4513", sides=32, rough=0.15, bevel=0.08)
    k.sphere(0.2, (0, 0, 1.7), "#dc2626", rough=0.2)
    _face(k, 0.98, 0.98, w=0.34, r=0.22, opt=opt)


def floor_mouth(k, opt=""):
    """Lies flat at z = 0, about 5 studs wide; the eyes stand up behind the mouth (-y)."""
    is_open, sick = "open" in opt, "sick" in opt
    lip, lip2 = ("#8fbf4d", "#6f9a37") if sick else ("#b0683f", "#8a4b2b")
    ry = 0.86 if is_open else 0.34                             # how far the mouth gapes toward the camera
    t = k.cyl(2.05, 0.05, (0, 0, 0.07), "#5a0d1c", sides=36, rough=0.7, bevel=0.0)
    t.scale = (1, ry, 1)
    t = k.cyl(1.35, 0.03, (0, 0, 0.1), "#24040b", sides=32, rough=0.9, bevel=0.0)
    t.scale = (1, ry, 1)
    if is_open:
        k.sphere(0.8, (0, 1.05, 0.1), "#f0567a", scale=(1.15, 0.62, 0.2), rough=0.35)         # tongue
    ring = k.torus(2.2, 0.32, (0, 0, 0.12), lip, seg=40)
    ring.scale = (1, ry + 0.02, 1)
    n = 18
    for i in range(n):                                         # teeth all round, leaning in over the hole
        a = 2 * math.pi * (i + 0.5) / n
        x, y = 1.84 * math.cos(a), 1.84 * ry * math.sin(a)
        h = 0.62 if is_open else 0.34
        k.cyl(0.25, h, (x, y, 0.2 + h / 2), "#ffffff", r2=0.05, sides=8,
              rot=(20 * math.sin(a), -20 * math.cos(a), 0), rough=0.25, bevel=0.02)
    for i in range(9):                                         # cracked chunks pushed up round the lips
        a = 2 * math.pi * i / 9 + 0.2
        k.box((0.6, 0.42, 0.24), (2.72 * math.cos(a), 2.72 * (ry + 0.06) * math.sin(a), 0.08), lip2,
              rot=(9 * math.sin(a * 3), 9 * math.cos(a * 2), math.degrees(a)), bevel=0.06)
    ey, r = -2.75, 0.78
    for sx in (-1, 1):
        k.sphere(r * 1.16, (sx * 1.0, ey - 0.14, 0.62), lip, scale=(1, 0.8, 1.15), rough=0.6)    # sockets
    if "asleep" in opt:
        for sx in (-1, 1):
            k.box((1.0, 0.12, 0.12), (sx * 1.0, ey + 0.62, 0.8), "#2b120a", rot=(0, sx * 10, 0), bevel=0.03)
        return
    _eyes(k, 1.0, ey + 0.36, 0.95, r=r)
    if sick:
        for sx in (-1, 1):
            k.box((1.35, 0.3, 0.2), (sx * 1.0, ey + 0.55, 2.0), "#111111", rot=(0, sx * 24, 0), bevel=0.05)
    else:
        for sx in (-1, 1):
            k.box((1.55, 0.34, 0.26), (sx * 0.98, ey + 0.6, 1.78), "#111111", rot=(0, sx * -24, 0), bevel=0.06)


def clock(k, opt=""):
    gold, dgold, ink = "#d99a1c", "#a86f0c", "#1f1720"
    cz, R = 3.35, 1.75
    for sx in (-1, 1):                                                                     # legs + shoes
        k.box((0.42, 0.42, 1.5), (sx * 0.75, 0, 1.0), ink, bevel=0.08)
        k.box((0.85, 1.3, 0.45), (sx * 0.8, 0.25, 0.23), "#7f1d1d", bevel=0.15)
        k.sphere(0.62, (sx * 1.05, -0.05, cz + 1.95), gold, scale=(1, 1, 0.75), rough=0.2)     # alarm bells
        k.box((0.14, 0.14, 0.5), (sx * 0.95, -0.05, cz + 1.6), dgold, bevel=0.03)
    k.box((0.2, 0.2, 0.8), (0, -0.05, cz + 1.9), dgold, bevel=0.03)
    k.box((0.6, 0.3, 0.3), (0, -0.05, cz + 2.25), ink, bevel=0.06)
    up = "open" in opt or "worried" in opt
    for sx in (-1, 1):                                                                     # arms + white gloves
        k.box((1.25, 0.36, 0.36), (sx * 2.15, 0.1, cz + (0.35 if up else -0.35)), ink, rot=(0, sx * (-38 if up else 38), 0), bevel=0.08)
        k.sphere(0.46, (sx * 2.72, 0.2, cz + (0.85 if up else -0.85)), "#ffffff", rough=0.5)
    k.cyl(R + 0.22, 1.1, (0, 0, cz), gold, rot=(90, 0, 0), sides=48, rough=0.25, bevel=0.12)
    k.cyl(R, 0.1, (0, 0.56, cz), "#fff4d6", rot=(90, 0, 0), sides=48, rough=0.6)
    for i in range(12):                                                                    # hour marks
        a = math.radians(i * 30)
        big = i % 3 == 0
        k.box((0.14 if big else 0.08, 0.06, 0.34 if big else 0.2), (1.5 * math.sin(a), 0.63, cz + 1.5 * math.cos(a)), ink,
              rot=(0, math.degrees(a), 0), bevel=0.01)
    ez = cz + 0.55
    if "asleep" in opt:
        for sx in (-1, 1):
            k.box((0.62, 0.1, 0.1), (sx * 0.55, 0.66, ez), ink, rot=(0, sx * 10, 0), bevel=0.02)
    else:
        _eyes(k, 0.55, 0.62, ez, r=0.42)
        tilt = 20 if "worried" in opt else -22
        for sx in (-1, 1):
            k.box((0.95, 0.2, 0.17), (sx * 0.55, 0.85, ez + 0.52), ink, rot=(0, sx * tilt, 0), bevel=0.04)
    for ang, L, w in ((305, 0.62, 0.13), (62, 0.9, 0.09)):                                 # the clock's own hands
        a = math.radians(ang)
        k.box((w, 0.07, L), (math.sin(a) * L / 2, 0.70, cz + math.cos(a) * L / 2), "#b91c1c", rot=(0, ang, 0), bevel=0.02)
    k.sphere(0.17, (0, 0.72, cz), "#b91c1c")
    if "open" in opt:
        m = k.cyl(0.78, 0.08, (0, 0.65, cz - 0.86), "#3a0712", rot=(90, 0, 0), sides=32, bevel=0.0)
        m.scale = (1.12, 0.8, 1)
        k.sphere(0.45, (0, 0.68, cz - 1.18), "#f0567a", scale=(1.1, 0.25, 0.45))
        for i in range(6):
            k.box((0.2, 0.1, 0.22), (-0.55 + i * 0.22, 0.74, cz - 0.42 - 0.05 * abs(i - 2.5)), "#ffffff", bevel=0.03)
    elif "worried" in opt:
        for i in range(5):
            k.box((0.26, 0.08, 0.12), (-0.44 + i * 0.22, 0.68, cz - 0.85 + (0.05 if i % 2 else -0.05)), ink,
                  rot=(0, 25 if i % 2 else -25, 0), bevel=0.02)
        k.sphere(0.13, (1.0, 0.75, ez + 0.35), "#7dd3fc", scale=(0.8, 0.6, 1.4))              # sweat
    else:
        for i in range(8):                                                                  # a wide curved grin
            u = (i - 3.5) / 3.5
            k.box((0.23, 0.09, 0.34), (u * 0.8, 0.67, cz - 1.02 + 0.30 * u * u), "#ffffff", rot=(0, -30 * u, 0), bevel=0.03)
            k.box((0.27, 0.05, 0.46), (u * 0.8, 0.64, cz - 1.02 + 0.30 * u * u), "#3a0712", rot=(0, -30 * u, 0), bevel=0.0)


def lostbox(k, opt=""):
    import bpy
    import sets_school
    wood, dark, trim, inside = "#f07f22", "#b9530f", "#ffd23f", "#4a0d1c"
    W, D, z0, H, T = 5.4, 3.6, 0.35, 2.9, 0.28
    yf = D / 2
    for sx in (-1, 1):                                                                     # stubby feet
        k.box((1.1, 1.5, 0.45), (sx * 1.7, 0.6, 0.22), "#5b2a0c", bevel=0.15)
    k.box((W, D, T), (0, 0, z0 + T / 2), dark, bevel=0.05)                                 # hollow crate: floor + 4 walls
    for sy in (-1, 1):
        k.box((W, T, H), (0, sy * (yf - T / 2), z0 + H / 2), wood, bevel=0.08)
        k.box((W - 0.5, 0.05, H - 0.2), (0, sy * (yf - T - 0.02), z0 + H / 2), inside, bevel=0.0)
    for sx in (-1, 1):
        k.box((T, D, H), (sx * (W / 2 - T / 2), 0, z0 + H / 2), wood, bevel=0.08)
        k.box((0.05, D - 0.5, H - 0.2), (sx * (W / 2 - T - 0.02), 0, z0 + H / 2), inside, bevel=0.0)
        k.box((0.55, 0.16, H + 0.04), (sx * (W / 2 - 0.27), yf + 0.03, z0 + H / 2), dark, bevel=0.05)   # corner posts
    k.box((W, 0.14, 0.3), (0, yf + 0.03, z0 + 0.17), dark, bevel=0.05)
    k.box((4.2, 0.12, 1.55), (0, yf + 0.06, z0 + 1.2), "#fff7e0", bevel=0.08)              # the sign
    for body, z, size in (("LOST &", 1.62, 0.62), ("FOUND", 0.93, 0.62)):
        t = sets_school.text(body, (0, yf + 0.14, z0 + z), size, "#c81e1e", extrude=0.03)
        t.parent = k.root
    shut = not any(o in opt for o in ("open", "half", "burp"))
    tilt = 4 if "locked" in opt else 9 if shut else 20 if "half" in opt else 26 if "burp" in opt else 46
    top = z0 + H
    n = 9
    for i in range(n):                                                                     # bottom teeth on the rim
        k.cyl(0.24, 0.5, (-2.2 + i * 4.4 / (n - 1), yf - 0.16, top + (0.2 if not shut else 0.05)), "#ffffff", r2=0.03, sides=4, bevel=0.0)
    if not shut:                                                                           # tongue hanging over the rim
        k.box((1.5, 2.6, 0.24), (0.9, 0.5, top - 0.12), "#f0567a", rot=(-6, 0, 0), bevel=0.1)
        k.box((1.5, 0.24, 1.0), (0.9, yf + 0.24, top - 0.5), "#f0567a", bevel=0.1)
    lid = bpy.data.objects.new("lid", None)                                                # hinge at the back edge
    bpy.context.scene.collection.objects.link(lid)
    lid.parent = k.root
    lid.location = (0, -yf, top)
    lid.rotation_euler = (math.radians(tilt), 0, 0)
    before = set(k.root.children)
    k.box((W + 0.3, D + 0.3, 0.75), (0, yf, 0.42), wood, bevel=0.14)
    k.box((W + 0.42, 0.5, 0.85), (0, D - 0.05, 0.42), dark, bevel=0.1)
    k.box((W - 0.4, D - 0.4, 0.06), (0, yf, 0.02), inside, bevel=0.0)
    for sx in (-1, 1):
        k.box((0.5, D + 0.4, 0.85), (sx * 1.9, yf, 0.44), trim, bevel=0.08)
    for i in range(n - 1):
        k.cyl(0.24, 0.5, (-1.93 + i * 3.86 / (n - 2), D - 0.1, -0.2), "#ffffff", r2=0.03, sides=4, rot=(180, 0, 0), bevel=0.0)
    for o in set(k.root.children) - before:
        o.parent = lid
    a = math.radians(tilt)                                                                 # eyes ride on the lid, facing front
    ey, ez = -yf + D * math.cos(a) - 0.75 * math.sin(a), top + D * math.sin(a) + 0.8 * math.cos(a)
    before = set(k.root.children)
    r = 0.78
    look = 1 if "left" in opt else -1 if "right" in opt else 0      # the viewer's left = +x
    for sx in (-1, 1):
        k.sphere(r * 1.15, (sx * 1.05, ey - 0.5, ez + 0.3), wood, scale=(1, 0.8, 1.05), rough=0.5)
        k.sphere(r, (sx * 1.05, ey - 0.12, ez + 0.36), "#ffffff", scale=(1, 0.6, 1.1), rough=0.3)
        k.sphere(r * 0.46, (sx * 1.05 * (1 if look else 0.86) + look * 0.36, ey + 0.27, ez + 0.3), "#111111", scale=(1, 0.5, 1), rough=0.2)
        k.sphere(r * 0.13, (sx * 1.05 * (1 if look else 0.86) + look * 0.36 + 0.1, ey + 0.44, ez + 0.42), "#ffffff", rough=0.2)
        soft = "worried" in opt or look
        k.box((1.5, 0.34, 0.27), (sx * 1.05, ey + 0.12, ez + (1.3 if soft else 1.08)), "#3b1404", rot=(0, sx * (20 if soft else -22), 0), bevel=0.06)
    if "worried" in opt or look:
        k.sphere(0.2, (2.1, ey + 0.1, ez + 0.75), "#7dd3fc", scale=(0.8, 0.6, 1.4))         # sweat
    if "locked" in opt:
        k.box((1.15, 0.45, 1.0), (0, yf + 0.36, top - 0.42), "#facc15", bevel=0.12)
        k.torus(0.38, 0.1, (0, yf + 0.36, top + 0.1), "#9ca3af", rot=(90, 0, 0))
        k.box((0.18, 0.1, 0.4), (0, yf + 0.6, top - 0.45), "#1f1720", bevel=0.03)


def build(style_spec, loc=(0, 0, 0), yaw=0.0, scale=1.0):
    style, _, arg = str(style_spec).partition(":")
    k = proplib.Kit("bug_" + style)
    if style == "beetle":
        beetle(k, cap=arg or None)
    elif style == "ladybug":
        ladybug(k, sash=(arg == "sash"))
    elif style == "firefly":
        firefly(k)
    elif style == "cootie":
        cootie(k)
    elif style == "queen":
        queen(k)
    elif style == "dog":
        dog(k)
    elif style == "gatekeeper":                      # "gatekeeper", "gatekeeper:reach", "gatekeeper:wide:red"
        opts = arg.split(":") if arg else []
        gatekeeper(k, pose=next((o for o in opts if o in ("down", "reach", "wide")), "down"), red="red" in opts)
    elif style == "floor":
        floor_mouth(k, arg)
    elif style == "clock":
        clock(k, arg)
    elif style == "lostbox":
        lostbox(k, arg)
    elif style in ("meatball", "cookie", "pizza", "sandwich", "pudding"):
        {"meatball": meatball, "cookie": cookie_monster, "pizza": pizza_monster,
         "sandwich": sandwich, "pudding": pudding}[style](k, arg)
    else:
        raise ValueError("unknown creature style %r" % style_spec)
    k.root.location = loc
    k.root.rotation_euler = (0, 0, math.radians(yaw))
    k.root.scale = (scale, scale, scale)
    return k.root


def is_bug(style_spec):
    return str(style_spec).partition(":")[0] in STYLES
