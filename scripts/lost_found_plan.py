"""Builds bounce/clips/lost_found/plan.json (LOST and Found). The camera looks along -y, so +x is screen LEFT."""
import json, os
H, BED = "school_hall", "bedroom"
B = []
BX, BY, BS = 0, -3.4, 1.45                       # the box: place and size; its mouth is at z 5
MOUTH = [BX, BY, 3.2]


def d(who, do, at=0, **k):
    return dict(who=who, do=do, at=at, **k)


def bx(faces, x=BX, y=BY, scale=BS, **k):
    return dict(id="box", style="lostbox", at=[x, y, k.pop("yaw", 0)], scale=scale, faces=faces, solid=k.pop("solid", True), **k)


def shot(at, on, size="group", az=0, height="chest", **k):
    s = dict(at=at, on=on, size=size, az=az, height=height, **k)
    if size == "group":
        s["world_az"] = True
    return s


def fr(name, x, y, w, h, dy=3, z=0):
    return dict(name=name, pos=[x, y, z], size=[w, dy, h])


FULL, FACE, WIDE = fr("box", BX, BY + 1, 9, 9.4), fr("face", BX, BY + 1, 8.4, 6, z=3.4), fr("wide", 0, 0, 12.5, 9.4, 8)


def gulp_item(prop, name, x, y, t, z=0.0, scale=1.0, show=0.0, drop=None, yaw=0):
    """An item on the floor that flies into the box's mouth; it is swallowed at `t`."""
    p = [[drop, x, y - 0.2, yaw, 3.0], ["%s+0.22" % drop, x, y, yaw, z]] if drop else [[0, x, y, yaw, z]]
    p += [["%s-0.36" % t, x, y, yaw, z], ["%s-0.18" % t, x * 0.6, (y + BY) / 2 + .6, yaw + 160, 6.3], [t, BX, BY, yaw + 330, 5.2]]
    r = dict(prop=prop, name=name, pos=[x, y, z], scale=scale, path=p, hide=t)
    if drop or show:
        r["show"] = drop or show
    return r


def spit_item(prop, name, to, t, scale=1.0):
    return dict(prop=prop, name=name, pos=MOUTH, scale=scale, show=t,
                path=[[t, BX, BY, 0, 5.2], ["%s+0.2" % t, to[0] * .5, (BY + to[1]) / 2, 200, 8.2], ["%s+0.42" % t, to[0], to[1], 360, to[2]]])


def sign(text, over, show, z=7.4, size=0.55, **k):
    return dict(text=text, over=over, show=show, z=z, size=size, **k)


def feet(x, y, left="shoe_on", right="shoe_on"):
    """What Leo wears on his feet (he stands still, facing the camera): his left foot is at +0.5."""
    return [dict(prop=left, name="leftfoot", pos=[x - 0.5, y, 0]), dict(prop=right, name="rightfoot", pos=[x + 0.5, y, 0])]


def burp(t, n=3):
    return [dict(prop="burp_cloud", name="burp%d" % i, pos=[0, 0, 5], scale=0.4, show="%s+%g" % (t, i * .07), hide="%s+%g" % (t, .75 + i * .07),
                 path=[["%s+%g" % (t, i * .07), 0, -1.2, 0, 4.9, 0, .35], ["%s+%g" % (t, .75 + i * .07), (i - 1) * 2.4, 3.4, 60, 4.6 + i % 2, 0, 1.15]]) for i in range(n)]


def beat(text, set_, place, do, shots, life=(0, 0), **k):
    B.append(dict(text=text, set=set_, place=place, do=do, shots=shots, life=list(life), **k))


D = "hall_dusk"
# ---- the rule
beat("In this town, the Lost and Found keeps lost kids forever.", H, {"jax": [1.9, 2.6, 0], "dex": [-2.2, 2.6, 0]},
     [d("jax", "face", 0, face="scream"), d("jax", "pose", 0, pose="hands_on_head", face="scream"), d("dex", "face", 0, face="shock"), d("dex", "shock", "w2", face="terror"),
      d("jax", "gulped", "w2+0.2", to=MOUTH), d("dex", "gulped", "w8", to=MOUTH)],
     [shot(0, "prop:wide", width=0.96), shot("w4", "prop:box", kick="w8+0.02", width=0.92), shot("w9", "prop:face", width=0.92, punch="w10")],
     turkeys=[bx([["w0", "open"], ["w2+0.25", ""], ["w5", "open"], ["w8+0.05", ""], ["w10", "locked"]], y=-7.4, walk=[["w0", BX, BY]], speed=11, face_yaw=0,
                 scale_keys=[[0, .8], [.3, 1.1], [.5, 1], ["w8", 1], ["w8+0.1", 1.12], ["w8+0.3", 1]])], frames=[FULL, FACE, WIDE],
     sfx=[["thud", 0.35, 0.8], ["wood_knock", "w10", 0.9]])

beat("It's a giant hungry box in the school hallway, and it eats anything nobody is holding.", H, {"milo": [4.6, 2.4, -25], "ivy": [-4.6, 2.2, 25]},
     [d("milo", "face", 0, face="shock"), d("ivy", "face", 0, face="worried"), d("milo", "shock", "w11"), d("ivy", "pose", "w12", pose="hands_on_face", face="shock")],
     [shot(0, ["milo", "ivy", "prop:box"], width=0.96), shot("w5", "prop:box", width=0.92, height=2.5), shot("w10", "prop:wide", width=0.96, kick="w14")],
     turkeys=[bx([["w0", ""], ["w3", "open"], ["w4", ""], ["w10", "open"], ["w12", ""], ["w12+0.15", "open"], ["w14", ""]])], frames=[FULL, FACE, WIDE], life=(0, 1),
     props=[gulp_item("dodgeball", "ball", 2.2, 2.2, "w12"), gulp_item("backpack", "backpack", -1.8, 2.4, "w14")])

beat("Put down your pizza? Gulp. Put down your phone? Gulp.", H, {"kai": [3.5, 2.6, 0], "zoe": [-3.5, 2.6, 0]},
     [d("kai", "hold", 0, item="pizza_slice", until="w1"), d("kai", "face", 0, face="happy"), d("kai", "shock", "w4", face="shock"),
      d("zoe", "hold", 0, item="phone", until="w6"), d("zoe", "face", 0, face="happy"), d("zoe", "shock", "w9", face="scream")],
     [shot(0, "prop:l", width=0.94, kick="w4+0.02"), shot("w5", "prop:r", width=0.94, kick="w9+0.02")],
     turkeys=[bx([["w0", ""], ["w3", "open"], ["w4", ""], ["w8", "open"], ["w9", ""]])], frames=[fr("l", 1.4, 0, 8.6, 9, 8), fr("r", -1.4, 0, 8.6, 9, 8)],
     props=[gulp_item("pizza_slice", "pizza", 1.6, 3.4, "w4", scale=1.5, drop="w1"), gulp_item("smartphone", "phone", -1.6, 3.4, "w9", scale=1.0, drop="w6")])

beat("Let go of your mom's hand? Gulp.", H, {"mom": [3.9, 2.6, 0], "ben": [-0.2, 2.6, 0]},
     [d("mom", "face", 0, face="happy"), d("ben", "face", 0, face="joy"), d("ben", "wave", "w1"), d("ben", "gulped", "w6", to=MOUTH), d("mom", "shock", "w6", face="scream")],
     [shot(0, ["mom", "ben"]), shot("w4", "prop:l", width=0.95, kick="w6+0.02")],
     turkeys=[bx([["w0", ""], ["w3", "open"], ["w6+0.05", ""]])], frames=[fr("l", 1.2, 0, 9, 9, 8)])

beat("And if nobody claims you by sunset, the lid locks.", H, {}, [],
     [shot(0, "prop:box", width=0.92), shot("w7", "prop:face", width=0.9, kick="w9+0.02")], look=D,
     turkeys=[bx([["w0", "open"], ["w5", "half"], ["w8", ""], ["w9", "locked"]])], frames=[FULL, FACE], sfx=[["wood_knock", "w9", 1.0], ["thud", "w9", 0.7]])

beat("Theo has been in there since second grade. Sometimes he waves.", H, {"theo": [0, BY, 0]},
     [d("theo", "face", 0, face="neutral"), d("theo", "look", "w1", turn=20), d("theo", "wave", "w8+0.05", face="happy")],
     [shot(0, "prop:box", width=0.9), shot("w4", "prop:in", width=0.86), shot("w8", "prop:in", width=0.7, punch="w10")],
     turkeys=[bx([["w0", "open"]], solid=False)], flying=dict(theo=1.7), inside=["theo"], frames=[FULL, fr("in", 0, BY + 1, 6.6, 6, z=3.6)])

# ---- me
beat("I'm Leo, and I lose everything.", H, {"leo": [0, 3, 0]},
     [d("leo", "wave", 0, face="happy"), d("leo", "pose", "w4", pose="shrug", face="worried")],
     [shot(0, "leo", "medium", 10), shot("w3", "leo", "close", -8, punch="w5")], life=(1, 1))

IT = [bx([["w0", "open"], ["w1", ""], ["w2", "open"], ["w3", ""], ["w4", "open"], ["w6", ""]])]
beat("My homework. My backpack. My other homework.", H, {"leo": [3.6, 2.8, -12]},
     [d("leo", "face", 0, face="shock"), d("leo", "shock", "w1"), d("leo", "pose", "w3", pose="hands_on_head", face="scream"), d("leo", "pose", "w6", pose="facepalm", face="cry")],
     [shot(0, "prop:l", width=0.95), shot("w4", "prop:l", width=0.88, kick="w6+0.02")], turkeys=IT, frames=[fr("l", 1.2, 0, 9.4, 9, 8)],
     props=[gulp_item("homework", "homework", 1.2, 3.2, "w1+0.2", scale=1.3), gulp_item("backpack", "backpack", -0.6, 3.0, "w3+0.2"), gulp_item("homework", "homework2", -2.4, 3.2, "w6+0.2", scale=1.3)])

beat("I've visited that box 211 times.", H, {"leo": [2.7, 3.2, 0]},
     [d("leo", "pose", 0, pose="hips", face="sus"), d("leo", "pose", "w4", pose="shrug", face="smug")],
     [shot(0, "prop:l", width=0.95), shot("w4", "leo", "medium", 6, punch="w4+0.1")], turkeys=[bx([["w0", ""], ["w3", "left"]])], frames=[fr("l", 1.0, 0, 9, 9, 8)],
     signs=[sign("VISIT #211", "leo", "w4", size=0.5, z=6.9)])

# ---- the box's one rule
beat("But the box has one rule. It has to give back anything you describe perfectly.", H, {"leo": [3.0, 3.0, -8]},
     [d("leo", "face", 0, face="sus"), d("leo", "point", "w5", xy=[0, 0]), d("leo", "face", "w6", face="talk"), d("leo", "pose", "w11", pose="hold_forward", face="joy", hold=4)],
     [shot(0, "prop:l", width=0.95), shot("w6", "prop:l", width=0.88, height=2.5, kick="w12")],
     turkeys=[bx([["w0", ""], ["w5", "worried"], ["w9", "burp"], ["w12", "worried"]])], frames=[FULL, fr("l", 1.2, 0, 9.4, 9.2, 8)],
     props=[spit_item("backpack", "backpack", (3.0, 4.5, 2.4), "w10")], sfx=[["boing", "w10", 0.6], ["ding", "w12", 0.6]])

beat("Get one thing wrong, and it burps in your face.", H, {"milo": [0.4, 3.0, 0]},
     [d("milo", "face", 0, face="talk"), d("milo", "pose", 0, pose="shrug", face="talk"), d("milo", "shock", "w6", face="dizzy"), d("milo", "pose", "w8", pose="hands_on_face", face="cry", hold=3)],
     [shot(0, ["milo", "prop:box"], width=0.95), shot("w5", "prop:l", width=0.95, kick="w6"), shot("w8", "milo", "close", 8)],
     turkeys=[bx([["w0", "worried"], ["w3", ""], ["w6", "burp"], ["w9", ""]], x=1.2)], frames=[fr("box", 1.2, BY + 1, 9, 9.4), fr("l", 0.8, 0, 9, 9.4, 8)], props=burp("w6"), sfx=[["boing", "w6", 0.8], ["thud", "w6", 0.5]])

# ---- Friday
TR = {"mom": [4.2, 2.8, 0], "leo": [0.4, 2.8, 0], "mia": [-3.7, 2.8, 0]}
beat("On Friday, Mom said, \"Leo, hold your little sister's hand.\"", H, TR,
     [d("mom", "face", 0, face="talk"), d("mom", "point", "w4", xy=[-3.7, 3.4]), d("leo", "face", 0, face="neutral"), d("leo", "look", "w4", turn=-30), d("mia", "face", 0, face="joy"), d("mia", "wave", "w7")],
     [shot(0, ["mom", "leo", "mia"], width=0.94), shot("w5", ["leo", "mia"], width=0.8)], life=(1, 1))

beat("I held it for nine whole seconds.", H, {"leo": [1.85, 3, 0], "mia": [-1.85, 3, 0]},
     [d("leo", "face", 0, face="smug"), d("mia", "face", 0, face="happy"), d("mia", "hop", "w4"), d("mia", "face", "w4", face="joy")],
     [shot(0, ["leo", "mia"], width=0.8), shot("w4", ["leo", "mia"], width=0.8, punch="w6")], life=(0, 1),
     signs=[dict(text="%d" % n, pos=[0, 3, 7.6], show="w%d%s" % (w, o), hide=("w%d%s" % h) if h else None, size=0.8) for n, w, o, h in
            ((3, 1, "", (3, "")), (6, 3, "", (4, "")), (9, 4, "", None))])

beat("Then I sneezed. Gulp. Mia was gone,", H, {"leo": [2.4, 3, 0], "mia": [-0.8, 3, 0]},
     [d("leo", "face", 0, face="dizzy"), d("leo", "look", 0, nod=-24), d("leo", "look", "w2", nod=40), d("leo", "face", "w2", face="scream"), d("leo", "sfx", "w2", name="whoosh", gain=0.8),
      d("mia", "face", 0, face="joy"), d("mia", "gulped", "w3", to=MOUTH), d("leo", "look", "w4", turn=-40), d("leo", "face", "w4", face="shock"), d("leo", "pose", "w6", pose="hands_on_head", face="scream")],
     [shot(0, "prop:l", width=0.95, kick="w3+0.02"), shot("w4", "leo", "medium", 8, punch="w6")],
     turkeys=[bx([["w0", ""], ["w1", "open"], ["w3+0.05", ""]])], frames=[fr("l", 0.6, 0, 9, 9, 8)])

beat("and the sun was going down.", "school_front", {}, [], [shot(0, "prop:sky", width=0.95)], look="dusk",
     props=[dict(prop="setting_sun", name="sun", pos=[0, -60, 6], path=[[0, 0, -60, 0, 25], ["w5+0.5", 0, -60, 0, 13]])], frames=[fr("sky", 0, -8, 22, 26)])

# ---- nobody can describe her
beat('Mom ran in. "She\'s small! She\'s cute!" Burp.', H, {"mom": [11, 3, 90]},
     [d("mom", "run", 0, to=[2.8, 3], stop=True), d("mom", "face", 0, face="terror"), d("mom", "turn", "w3-0.1", yaw=0), d("mom", "pose", "w3", pose="hands_on_face", face="cry"), d("mom", "pose", "w5", pose="both_arms_up", face="scream"), d("mom", "shock", "w7", face="dizzy")],
     [shot(0, "mom", "medium", -35, follow=True), shot("w3", "prop:l", width=0.95, kick="w7")], look=D,
     turkeys=[bx([["w0", "open"], ["w4", "burp"], ["w5", "open"], ["w7", "burp"]])], frames=[fr("l", 1.0, 0, 9, 9.4, 8)], props=burp("w7"), sfx=[["boing", "w7", 0.8]])

beat('The principal tried. "She\'s, um, a student?" Burp.', H, {"principal": [-2.8, 3, 0]},
     [d("principal", "pose", 0, pose="hips", face="smug"), d("principal", "pose", "w3", pose="think", face="sus"), d("principal", "pose", "w5", pose="shrug", face="worried"), d("principal", "shock", "w7", face="dizzy")],
     [shot(0, "principal", "medium", -8), shot("w4", "prop:r", width=0.95, kick="w7")], look=D,
     turkeys=[bx([["w0", "open"], ["w7", "burp"]])], frames=[fr("r", -1.0, 0, 9, 9.4, 8)], props=burp("w7"), sfx=[["boing", "w7", 0.8]])

beat("The lid started to close.", H, {"mia": [0, BY, 0]}, [d("mia", "face", 0, face="terror"), d("mia", "pose", "w1", pose="both_arms_up", face="scream", hold=4)],
     [shot(0, "prop:box", width=0.88, punch="w4")], look=D, flying=dict(mia=1.05), inside=["mia"], frames=[FULL],
     turkeys=[bx([["w0", "open"], ["w3+0.1", "half"]], solid=False)], sfx=[["wood_knock", "w3+0.1", 0.8]])

# ---- Leo steps up
beat("So I stepped up. I had practiced for this 211 times.", H, {"leo": [6.5, 3.2, 90]},
     [d("leo", "walk", 0, to=[0.2, 3.2]), d("leo", "face", 0, face="furious"), d("leo", "turn", "w4", yaw=0), d("leo", "pose", "w5", pose="arms_crossed", face="smug", hold=4)],
     [shot(0, "leo", "medium", -35, follow=True), shot("w4", ["leo", "prop:box"], width=0.95, height=2), shot("w8", "leo", "close", 8, punch="w9")], look=D,
     turkeys=[bx([["w0", "half"]], x=-2.6)], frames=[fr("box", -2.6, BY + 1, 9, 9.4)], signs=[sign("211", "leo", "w9", size=0.6, z=6.9)])

beat('"Yellow striped shirt. Blue shorts. White sneakers.', "school_front", {"mia": [0, 3.4, 0]},
     [d("mia", "pose", 0, pose="both_arms_up", face="joy", hold=1.2), d("mia", "hop", "w3"), d("mia", "hop", "w5")],
     [shot(0, "prop:shirt", width=0.8), shot("w3", "prop:shorts", width=0.8, height=1.8), shot("w5", "prop:feet", width=0.8, height=0.9)], look="day",
     frames=[fr("shirt", 0, 3.4, 3.9, 3.6, 1, 2), fr("shorts", 0, 3.4, 2.7, 2.2, 1, 0.5), fr("feet", 0, 3.4, 2.5, 1.4, 1, 0)],
     signs=[dict(text=t, pos=[0, 3.6, z], show=s, hide=h, size=sz) for t, z, s, h, sz in ()])

beat("She snores like a truck,", BED, {"mia": [-8.6, -3.6, 0]}, [d("mia", "sleep", 0, on="bed"), d("mia", "sfx", "w1", name="rise", gain=0.5)],
     [shot(0, "prop:b", az=-12, height="high", width=0.86, punch="w4")], look="bedroom_night", frames=[fr("b", -8.2, -3.2, 5, 5, 6, 2)],
     signs=[dict(text="Z", pos=[-8.0, -5.4, 5.6], show="w1", size=0.6), dict(text="ZZZ", pos=[-8.4, -5.6, 7.0], show="w3", size=0.9)])

beat('and she\'s scared of pigeons."', "park", {"mia": [1.6, 3.4, 0]},
     [d("mia", "face", 0, face="terror"), d("mia", "shock", "w2", face="scream"), d("mia", "pose", "w3", pose="hands_on_head", face="scream")],
     [shot(0, "prop:p", width=0.94, punch="w4")], frames=[fr("p", 0, 3, 8, 6.4)],
     turkeys=[dict(id="pg%d" % i, style="pigeon", at=[x, y, 0], scale=s, face_yaw=yw, pecks=["w%d" % p]) for i, (x, y, s, yw, p) in enumerate(((-1.7, 3.4, .5, -40, 2), (-3.3, 2.6, .4, -30, 3), (-2.4, 5.2, .35, -60, 4)))])

beat('The box shook. Then it grinned.', H, {}, [], [shot(0, "prop:box", width=0.92), shot("w3", "prop:face", width=0.9, height=3, punch="w5")], look=D,
     turkeys=[bx([["w0", "worried"], ["w4", ""]], face_yaw=0, speed=7,
                 walk=[["w1+%g" % (i * .07), (.22 if i % 2 else -.22), BY] for i in range(10)] + [["w1+0.75", 0, BY]])], frames=[FULL, FACE], sfx=[["wood_knock", "w1", 0.8], ["wood_knock", "w2", 0.8]])
beat('"You forgot one thing," it said.', H, {"leo": [3.0, 3.2, -10]},
     [d("leo", "face", 0, face="smug"), d("leo", "pose", 0, pose="arms_crossed", face="smug", hold=1), d("leo", "shock", "w3", face="shock")],
     [shot(0, "prop:l", width=0.95, punch="w3")], look=D, turkeys=[bx([["w0", ""], ["w1", "burp"], ["w2", ""], ["w3", "burp"], ["w4", ""]])], frames=[fr("l", 1.2, 0, 9.4, 9.2, 8)])
beat('"What is she holding?"', H, {}, [], [shot(0, "prop:face", width=0.9, height=3, punch="w3")], look=D,
     turkeys=[bx([["w0", "burp"], ["w1", ""], ["w2", "burp"], ["w3", "open"], ["w3+0.3", ""]])], frames=[FACE])

beat("I looked down. I was only wearing one shoe.", H, {"leo": [0, 3, 0]},
     [d("leo", "look", "w1", nod=34), d("leo", "face", 0, face="sus"), d("leo", "face", "w6", face="shock")],
     [shot(0, "leo", "medium", 8), shot("w3", "prop:feet", width=0.82, height=1.2, punch="w8")], look=D, frames=[fr("feet", 0, 3.3, 3.2, 2.0, 1.5)], props=feet(0, 3, "sock_on", "shoe_on"))

beat("That's when I realized Mia didn't get lost.", H, {"leo": [0, 3, 0]},
     [d("leo", "face", 0, face="shock"), d("leo", "pose", "w4", pose="hands_on_head", face="shock")], [shot(0, "leo", "close", 8, punch="w3"), shot("w4", "leo", "medium", -8)], look=D)

beat("She went in there to get my shoe.", H, {"mia": [2.6, 3, -20]},
     [d("mia", "face", 0, face="shock"), d("mia", "point", 0, xy=[0, 0]), d("mia", "face", "w2", face="furious"), d("mia", "gulped", "w5", to=MOUTH, dur=0.5)],
     [shot(0, "prop:l", width=0.95, kick="w5+0.05"), shot("w6-0.1", "prop:face", width=0.92)],
     turkeys=[bx([["w0", "open"], ["w2+0.1", ""], ["w3", "open"], ["w5+0.1", ""]])], frames=[FACE, fr("l", 0.8, 0, 9, 9, 8)],
     props=[gulp_item("shoe", "shoe", -0.4, 3.6, "w2+0.1", scale=1.6)])

beat('"She\'s holding my left shoe!"', H, {"leo": [0, 3, 0]},
     [d("leo", "face", 0, face="talk"), d("leo", "pose", "w3", pose="both_arms_up", face="scream", hold=3)], [shot(0, "leo", "medium", 8, height=2.2), shot("w3", "leo", "close", -8, punch="w4")], look=D,
     signs=[], props=feet(0, 3, "sock_on", "shoe_on"), not_shown={"shoe": "Leo has one shoe on; Mia pops out holding the other in the next shot"})

# ---- everybody out
beat("The box spat her out.", H, {"mia": [0, BY, 0], "leo": [3.2, 3, -15]},
     [d("mia", "burst", "w2", **{"from": [0, BY, 3.2], "to": [-0.6, 3.2], "dur": .55}), d("mia", "hold", "w2", item="shoe"), d("mia", "face", "w2", face="joy"), d("leo", "face", 0, face="shock"), d("leo", "pose", "w4", pose="both_arms_up", face="joy")],
     [shot(0, "prop:l", width=0.95, kick="w2+0.5")], turkeys=[bx([["w0", "worried"], ["w2-0.1", "open"], ["w4", "worried"]])], frames=[fr("l", 1.0, 0, 9.4, 9.6, 8)])

beat("Then I described Theo.", H, {"theo": [0, BY, 0], "leo": [3.2, 3, -15]},
     [d("leo", "point", 0, xy=[0, 0]), d("leo", "face", 0, face="talk"), d("theo", "burst", "w3", **{"from": [0, BY, 3.2], "to": [-0.9, 3.2]}), d("theo", "face", "w3", face="joy")],
     [shot(0, "prop:l", width=0.95, kick="w3+0.4")], turkeys=[bx([["w0", "worried"], ["w3-0.1", "open"]])], frames=[fr("l", 1.0, 0, 9.4, 9.6, 8)])

OUT = dict(jax=[5.4, 3.4], dex=[-5.4, 3.2], ben=[2.6, 4.0], kai=[-2.6, 4.2], zoe=[7.8, 1.4], lily=[-7.8, 1.6])
beat("Then I described everybody. Kids flew down the hallway.", H, {n: [0, BY, 0] for n in OUT},
     [d(n, "burst", "w%s" % w, **{"from": [0, BY, 3.2], "to": v, "dur": .5}) for (n, v), w in zip(OUT.items(), ("1", "2", "3", "4", "5", "6"))] + [d(n, "face", "w1", face="joy") for n in OUT]
     + [d("kai", "pose", "w8", pose="both_arms_up", face="joy")],
     [shot(0, "prop:box", width=0.86), shot("w3", "prop:all", width=0.97, height=3, kick="w5")], turkeys=[bx([["w0", "worried"], ["w1-0.1", "open"]])], frames=[FULL, fr("all", 0, 1, 14, 9.6, 8)])

beat('"Stop!" yelled the box. "I\'ll be empty!"', H, {}, [], [shot(0, "prop:face", width=0.92, punch="w0+0.1"), shot("w4", "prop:box", width=0.92, height=2.5)],
     turkeys=[bx([["w0", "burp"], ["w1", "worried"], ["w4", "burp"], ["w5", "worried"], ["w6", "open"]], face_yaw=0, scale_keys=[[0, 1.1], [.3, 1], ["w6", 1], ["w6+0.15", 1.08], ["w6+0.3", 1]])], frames=[FULL, FACE])

# ---- who's holding the box?
beat("And that's when Mia noticed something.", H, {"mia": [0, 3, 0]}, [d("mia", "face", 0, face="happy"), d("mia", "pose", "w3", pose="think", face="sus"), d("mia", "face", "w5", face="smug")],
     [shot(0, "mia", "medium", 10), shot("w4", "mia", "close", -8)], life=(0, 1))
beat('"Leo," she said, "who\'s holding the box?" Nobody.', H, {"leo": [4.0, 3, -20], "mia": [-4.0, 3, 20]},
     [d("mia", "face", 0, face="talk"), d("mia", "point", "w3", xy=[0, 0]), d("leo", "face", 0, face="happy"), d("leo", "look", "w1", turn=-20), d("leo", "face", "w7", face="shock"), d("mia", "pose", "w7", pose="arms_crossed", face="smug", hold=3)],
     [shot(0, "mia", "medium", 6), shot("w3", ["leo", "mia", "prop:box"], width=0.97)], turkeys=[bx([["w0", ""], ["w6", "worried"]])], frames=[FULL])

beat("The box looked left. The box looked right.", H, {}, [], [shot(0, "prop:face", width=0.92), shot("w4", "prop:face", width=0.86, height=3)],
     turkeys=[bx([["w0", "worried"], ["w2", "left"], ["w6", "right"]])], frames=[FACE])

beat("Gulp. It ate itself.", H, {"leo": [4.4, 2.6, -20], "mia": [-4.4, 2.6, 20]},
     [d("leo", "shock", "w0", face="shock"), d("mia", "shock", "w0", face="shock"), d("leo", "pose", "w3", pose="both_arms_up", face="joy"), d("mia", "pose", "w3", pose="both_arms_up", face="joy")],
     [shot(0, "prop:all", width=0.97, kick="w3")], frames=[fr("all", 0, 0, 12, 9.4, 8)],
     turkeys=[bx([["w0", "open"], ["w1", "burp"], ["w2", "worried"]], face_yaw=0, scale_keys=[[0, 1], [.12, 1.18], ["w1", .8], ["w2", .55], ["w3", .25], ["w3+0.2", .02]], hide="w3+0.2")],
     props=[dict(prop="burp_cloud", name="puff", pos=[0, BY + 1, 0], scale=1.2, show="w3+0.15", path=[["w3+0.15", 0, BY + 1, 0, .4, 0, .6], ["w3+0.7", 0, BY + 1, 60, 3.4, 0, 1.5]], hide="w3+0.65")],
     sfx=[["boing", 0.05, 0.9], ["whoosh", "w2", 0.7], ["ui_pop", "w3+0.2", 1.0]])

DUSK_FROM = "The box spat"
i0 = next(i for i, q in enumerate(B) if q["text"].startswith(DUSK_FROM))
for q in B[i0:]:
    q["look"] = D              # still sunset until the box is gone

T = dict(theo=[-5.1, 4, 0], mia=[0, 4, 0], leo=[5.1, 4, 0], mom=[-2.4, 0.2, 0], principal=[2.4, 0.2, 0])
beat("Now nobody in this town gets lost anymore.", "school_front", T,
     [d(n, "pose", 0.06 * i, pose="both_arms_up", face="joy", hold=3) for i, n in enumerate(T)] + [d(n, "hop", "w%d" % (1 + i % 6)) for i, n in enumerate(T)],
     [shot(0, "prop:all", width=0.97), shot("w4", "prop:all", width=0.9, height=2)], frames=[fr("all", 0, 2.4, 13.4, 7)], look="day", life=(0, 1))

beat("But has anyone seen my other shoe?", "school_front", {"leo": [0, 4, 0]},
     [d("leo", "face", 0, face="worried"), d("leo", "look", "w1", nod=28), d("leo", "face", "w3", face="sus"), d("leo", "pose", "w5", pose="shrug", face="worried", hold=3)],
     [shot(0, "leo", "medium", 8), shot("w3", "prop:feet", width=0.82, height=1.2), shot("w5", "prop:leo", width=0.8)], look="day", life=(0, 1),
     frames=[fr("feet", 0, 4.3, 3.2, 2.0, 1.5), fr("leo", 0, 4.2, 5.4, 6.4, 1.5)], props=feet(0, 4, "shoe_on", "sock_on"))

cast = dict(leo="red", mia="mia", mom="mom", principal="principal", theo="theo", jax="jax", dex="dex", milo="milo", ivy="ivy", kai="kai", zoe="zoe", ben="ben", lily="lily")
for b in B:
    for s in b.get("signs", []):
        if s.get("hide", 1) is None:
            del s["hide"]
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(R, "bounce/clips/lost_found")
json.dump(dict(cast=cast, belly=False, beats=B), open(C + "/plan.json", "w"), indent=1)
print(len(B), "beats; words match:", " ".join(b["text"] for b in B).split() == open(C + "/script.txt").read().split())
