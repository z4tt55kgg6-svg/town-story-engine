"""Builds bounce/clips/picked_last/plan.json (Picked LAST)."""
import json, os
P, H = "playground", "school_hall"
B = []


def d(who, do, at=0, **k):
    return dict(who=who, do=do, at=at, **k)


def fl(x, y, faces, keys=None, id="fl", scale=1.0, **k):
    t = dict(id=id, style="floor", at=[x, y, 0], scale=scale, faces=faces, **k)
    if keys:
        t["scale_keys"] = keys
    return t


def shot(at, on, size="group", az=0, height="chest", world=True, **k):
    s = dict(at=at, on=on, size=size, az=az, height=height, **k)
    if world and size == "group":
        s["world_az"] = True
    return s


def fr(name, x, y, w, h, dy=4, z=0):
    return dict(name=name, pos=[x, y, z], size=[w, dy, h])


def beat(text, set_, place, do, shots, life=(0, 0), **k):
    b = dict(text=text, set=set_, place=place, do=do, shots=shots, life=list(life), **k)
    if set_ == P:
        b["look"] = "day"
    B.append(b)


HI = 7.5
beat("In this town, if you get picked last, the floor swallows you.", P,
     {"rosa": [0, 3, 0], "milo": [0, 3, 0]},
     [d("rosa", "face", 0, face="scream"), d("rosa", "swallowed", 0.3, dur=0.5),
      d("milo", "show", "w3+0.1"), d("milo", "pose", 0, pose="hands_on_head", face="worried"), d("milo", "shock", "w8", face="scream"), d("milo", "swallowed", "w10")],
     [shot(0, "prop:a", height=6.5, kick=0.75, width=0.86), shot("w3+0.1", "milo", "medium", 12),
      shot("w8", "prop:a", height=6, kick="w10+0.4", width=0.86)],
     life=(0, 1),
     turkeys=[fl(0, 3, [["w0", "open"], ["w2", ""]], [[0, 0.5], [0.2, 1.05]], hide="w3+0.1"),
              fl(0, 3, [["w0", "open"], ["w11", ""]], [[0, 0.01], ["w7", 0.01], ["w8", 1.05]], id="f2")],
     frames=[fr("a", 0, 3, 5.6, 6)])

beat("Jax got picked last for dodgeball. Gone.", P, {"jax": [0, 3, 0]},
     [d("jax", "pose", 0, pose="shrug", face="sad"), d("jax", "shock", "w5-0.1"), d("jax", "swallowed", "w6-0.1")],
     [shot(0, "prop:jb", width=0.84), shot("w6-0.25", "prop:a", height=6.5, kick="w6+0.3", width=0.86)], life=(0, 1),
     turkeys=[fl(0, 3, [["w0", "open"], ["w6+0.4", ""]], [[0, 0.01], ["w4", 0.01], ["w5", 1.05]])],
     props=[dict(prop="dodgeball", name="dodgeball", pos=[2.6, 4, 0],
                 path=[[0, 5, 4, 0, 3], ["w2", 3.6, 4, 0, 0], ["w3", 3.1, 4, 0, 1.4], ["w4", 2.8, 4, 0, 0]])],
     frames=[fr("a", 0, 3, 5.6, 6), fr("jb", 1.0, 3, 6.4, 5.6)])

beat("Nora got picked last for a group project. The floor ate her and the glue.", H, {"nora": [0, 3, 0]},
     [d("nora", "hold", 0, item="glue", until="w10"), d("nora", "face", 0, face="sad"), d("nora", "shock", "w9"),
      d("nora", "swallowed", "w10")],
     [shot(0, "prop:g", width=0.92), shot("w4", "nora", "close", -14), shot("w8", "prop:a", height=6.5, kick="w10+0.35", width=0.86),
      shot("w12", "prop:a", height=5.5, kick="w14", width=0.8)],
     turkeys=[fl(0, 3, [["w0", "open"], ["w14+0.05", ""]], [[0, 0.01], ["w7", 0.01], ["w8+0.1", 1.05]])],
     props=[dict(prop="poster_board", name="project", pos=[-4.4, 2.6, 0]),
            dict(prop="glue", name="glue", pos=[0.8, 3.4, 5], scale=1.6, show="w10+0.1",
                 path=[["w10", 0.8, 3.4, 0, 4], ["w12", 0.5, 3.3, 200, 6.6], ["w14", 0, 3, 420, -2.4]])],
     frames=[fr("g", -1.8, 3, 10, 5.6), fr("a", 0, 3, 5.6, 6)])

beat("Our teacher got picked last for teacher of the year. We have a substitute now.", H,
     {"teacher": [0, 3, 0], "sub": [11, 3.6, 90]},
     [d("teacher", "pose", 0, pose="ta-da", face="happy"), d("teacher", "shock", "w8"), d("teacher", "swallowed", "w9"),
      d("sub", "walk", "w8", to=[4.6, 3.6]), d("sub", "turn", "w10+0.1", yaw=0), d("sub", "wave", "w13", face="happy")],
     [shot(0, ["teacher", "prop:trophy"]), shot("w4", "teacher", "close", 12),
      shot("w7", "prop:a", height=6.5, kick="w9+0.35", width=0.86), shot("w11", ["prop:a", "sub"], height=6, width=0.86)],
     turkeys=[fl(0, 3, [["w0", "open"], ["w10", ""]], [[0, 0.01], ["w6", 0.01], ["w7+0.1", 1.05]])],
     props=[dict(prop="trophy", name="trophy", pos=[-3.6, 3.2, 0], scale=1.5)],
     signs=[dict(text="TEACHER OF THE YEAR", pos=[-1.2, 2, 7.0], size=0.5, hide="w6")],
     frames=[fr("a", 0, 3, 5.6, 6)])

beat("And me? I'm Leo, and I'm always second to last.", P, {"leo": [-1.8, 3, 0], "mia": [2.4, 3, 0]},
     [d("leo", "wave", "w1", face="happy"), d("mia", "face", 0, face="happy"), d("leo", "pose", "w6", pose="shrug", face="sus"),
      d("mia", "wave", "w8")],
     [shot(0, "leo", "close", 10), shot("w4", ["leo", "mia"])], life=(0, 2))

beat("That's because my best friend Mia is even slower than me.", P, {"leo": [-11, 0.6, -90], "mia": [-8.5, 4.9, -90]},
     [d("leo", "run", "w1", to=[4.6, 0.9]), d("leo", "turn", "w7", yaw=0), d("leo", "pose", "w8", pose="arms_crossed", face="smug"), d("mia", "walk", 0, to=[-0.6, 4.9]), d("mia", "turn", "w7", yaw=-20), d("mia", "face", 0, face="dizzy"),
      d("leo", "face", 0, face="joy")],
     [shot(0, "mia", "medium", 12, follow=True), shot("w6", "prop:f", width=0.92)], life=(0, 1), frames=[fr("f", 0.6, 3, 10.5, 5.6)])

beat("She once lost a race to a tree.", "park", {"mia": [2.6, -6.5, 0]},
     [d("mia", "run", 0, to=[2.6, 1.0]), d("mia", "face", 0, face="scream"), d("mia", "shock", "w6")],
     [shot(0, "prop:trk", height="chest", kick="w6", width=0.9)],
     props=[dict(prop="tree", name="tree", pos=[-2.2, -4, 0],
                 path=[[0, -2.2, -4.5, 0, 0], ["w1", -2.2, -2, 0, 1.5], ["w2", -2.2, 0, 0, 0], ["w3", -2.2, 2, 0, 1.5],
                       ["w4", -2.2, 4, 0, 0], ["w5", -2.2, 5.5, 0, 1.5], ["w6", -2.2, 7, 0, 0], ["w7", -2.2, 7, 0, 1.2],
                       ["w7+0.2", -2.2, 7, 0, 0]]),
            dict(prop="finish_ribbon", name="finish", pos=[0, 5.6, 0], scale=1.15, hide="w5+0.1")],
     frames=[fr("trk", 0, 3, 10, 8)])

beat("The janitor told us a secret once.", H, {"janitor": [0, 3.6, 0], "leo": [-3.8, 3.8, -25], "mia": [3.8, 3.8, 25]},
     [d("janitor", "hold", 0, item="mop"), d("janitor", "look", "w2", turn=25), d("janitor", "face", "w2", face="sus"),
      d("leo", "face", 0, face="neutral"), d("mia", "face", 0, face="neutral")],
     [shot(0, ["leo", "janitor", "mia"])],
     props=[dict(prop="mop_bucket", name="bucket", pos=[2.0, 1.2, 0])])

beat("\"The floor only wants whoever's left over.\"", H, {"janitor": [0, 3.6, 0], "leo": [-3.8, 3.8, -25], "mia": [3.8, 3.8, 25]},
     [d("janitor", "hold", 0, item="mop"), d("janitor", "face", 0, face="talk"), d("leo", "shock", "w4"), d("mia", "shock", "w4")],
     [shot(0, "janitor", "close", 12), shot("w4", ["leo", "janitor", "mia"], punch="w5")],
     props=[dict(prop="mop_bucket", name="bucket", pos=[2.0, 1.2, 0])])

beat("Then he went back to mopping.", H, {"janitor": [-2.8, 3, -20]},
     [d("janitor", "hold", 0, item="mop"), d("janitor", "face", 0, face="neutral"),
      d("janitor", "loop", 0, kind="scrub")],
     [shot(0, ["janitor", "prop:a"], height=6)],
     turkeys=[fl(2.4, 3, [["w0", "asleep"], ["w4", ""]])], frames=[fr("a", 2.4, 3, 5.4, 3)],
     props=[dict(prop="mop_bucket", name="bucket", pos=[-6, 1.4, 0])])

beat("On Friday, Brock was captain. Brock is always captain.", P, {"brock": [0, 3, 0]},
     [d("brock", "pose", 0, pose="hips", face="smug", hold=4), d("brock", "pose", "w6", pose="flex_r", face="evil")],
     [shot(0, "brock", "medium", 15), shot("w5", "brock", "close", -12, punch="w7")], life=(0, 2),
     signs=[dict(text="CAPTAIN", over="brock", show="w3+0.2", z=7.0, size=0.6, hide="w5")])

beat("He picked the fast kids.", P, {"brock": [-4.2, 3.4, -20], "zoe": [12, -6, 60], "theo": [18, -5, 60]},
     [d("brock", "point", 0, xy=[8, 6], face="smug"), d("zoe", "run", 0, to=[0.6, 2.4]), d("theo", "run", 0, to=[3.8, 4.4]),
      d("zoe", "face", 0, face="joy"), d("theo", "face", 0, face="joy")],
     [shot(0, "prop:all", width=0.9)], life=(0, 1), frames=[fr("all", 0, 3, 11.5, 5.6)])

beat("He picked the tall kids.", P, {"brock": [-3.6, 3.4, -20], "ben": [2.6, 3, 0], "kai": [2.6, 3, 0]},
     [d("brock", "point", 0, xy=[4, 7], face="smug"), d("ben", "face", 0, face="worried"), d("kai", "face", 0, face="joy"),
      d("kai", "pose", 0.2, pose="both_arms_up", face="joy")],
     [shot(0, "prop:all", width=0.86)], life=(0, 1), flying={"kai": 5.0}, frames=[fr("all", 0, 3, 9.4, 11)])

beat("He picked a trash can.", P, {"brock": [-3.4, 3.4, -20]},
     [d("brock", "point", 0, xy=[3, 7], face="smug"), d("brock", "face", "w3", face="joy")],
     [shot(0, "prop:all", width=0.86, punch="w3")], life=(0, 1),
     props=[dict(prop="trash_can", name="trash", pos=[4, 3.2, 0],
                 path=[[0, 4.4, 3.2, 0, 0], ["w1", 4.4, 3.2, 0, 0], ["w2", 3.4, 3.2, -8, 1.3], ["w3", 2.4, 3.2, 0, 0],
                       ["w4", 1.4, 3.2, 8, 1.3], ["w4+0.25", 0.8, 3.2, 0, 0]])],
     frames=[fr("all", 0.2, 3, 10, 5.6)])

beat("Then it was just me and Mia.", P, {"leo": [-1.9, 3, 0], "mia": [1.9, 3, 0]},
     [d("leo", "face", 0, face="worried"), d("mia", "face", 0, face="worried"), d("leo", "look", "w3", turn=-28), d("mia", "look", "w4", turn=28)],
     [shot(0, ["leo", "mia"])])

beat("\"Leo,\" said Brock. Mia waved at me, and the floor swallowed her.", P,
     {"brock": [-16, 3, 0], "leo": [-3.6, 3.4, -15], "mia": [3, 3, 0]},
     [d("brock", "point", 0, xy=[-15, 9], face="smug"), d("mia", "face", 0, face="sad"), d("mia", "wave", "w3", face="sad"),
      d("leo", "face", 0, face="worried"), d("leo", "shock", "w8"), d("mia", "swallowed", "w10"),
      d("leo", "pose", "w10+0.1", pose="hands_on_head", face="scream")],
     [shot(0, "brock", "medium", 12), shot("w3", "mia", "medium", 10), shot("w7", ["leo", "prop:a"], height=6, kick="w10+0.35", width=0.86)],
     turkeys=[fl(3, 3, [["w0", "open"], ["w11+0.1", ""]], [[0, 0.01], ["w7", 0.01], ["w8+0.1", 1.05]])],
     frames=[fr("a", 3, 3, 5.4, 6)])

beat("\"Give her back!\" I yelled. The floor burped.", P, {"leo": [-3.8, 3.8, -30]},
     [d("leo", "point", 0, xy=[1, 7], face="furious"), d("leo", "sfx", "w7", name="boing", gain=0.9), d("leo", "shock", "w7+0.1")],
     [shot(0, "leo", "close", 20, punch=0.1), shot("w3", ["leo", "prop:a"], height=6, width=0.86), shot("w5+0.1", "prop:a", height=5.5, kick="w7", width=0.8)],
     turkeys=[fl(2, 3, [["w0", ""], ["w7", "open"]], [[0, 1], ["w6", 0.92], ["w7", 1.12], ["w7+0.3", 1.0]])],
     frames=[fr("a", 2, 3, 5.4, 4.6)], not_shown={"give": "he demands her back; nothing is handed over"})

beat("\"Next game!\" said Brock. This time, he picked everybody but me.", P,
     {"brock": [-1.6, 4.2, -10], "zoe": [-6.0, 3.4, -10], "ben": [2.4, 3.4, -10], "kai": [2.4, 3.4, -10], "leo": [12, 3.6, 10]},
     [d("brock", "pose", 0, pose="both_arms_up", face="evil"), d("brock", "pose", "w6", pose="arms_crossed", face="smug", hold=4),
      d("zoe", "hop", "w7"), d("kai", "pose", "w7", pose="both_arms_up", face="joy"), d("kai", "face", 0, face="joy"), d("ben", "face", 0, face="worried"), d("leo", "pose", "w9", pose="shrug", face="sad")],
     [shot(0, "brock", "medium", 12), shot("w4", "prop:all", height=6, width=0.92), shot("w9", "leo", "close", 10)],
     props=[dict(prop="trash_can", name="trash", pos=[-8.6, 3.6, 0])], frames=[fr("all", -2.9, 3.4, 13.6, 10.5)], flying={"kai": 5.0})

beat("The floor started shaking. It swallowed my shoes. Then my knees.", P, {"leo": [0, 3, 0]},
     [d("leo", "shock", "w2"), d("leo", "sink", "w5", to=0.75, dur=0.3), d("leo", "face", "w5", face="terror"),
      d("leo", "sink", "w10-0.1", to=1.75, dur=0.3), d("leo", "pose", "w10", pose="both_arms_up", face="scream"),
      d("leo", "sfx", "w1", name="thud", gain=0.8), d("leo", "sfx", "w3", name="thud", gain=0.9)],
     [shot(0, "leo", "medium", 10, kick="w1"), shot("w4", "prop:low", height=5, kick="w7", width=0.86),
      shot("w8", "prop:a", height=6, kick="w10", width=0.86)],
     turkeys=[fl(0, 3, [["w0", "open"]], [[0, 0.01], ["w2", 0.01], ["w4", 1.0]])],
     frames=[fr("low", 0, 3, 5.0, 3.4), fr("a", 0, 3, 5.4, 5.4)])

beat("Brock laughed. \"Bye, Leo.\"", P, {"brock": [0, 3.2, 0]},
     [d("brock", "face", 0, face="joy"), d("brock", "wave", "w2", face="joy")],
     [shot(0, "brock", "close", 12)], life=(0, 1))

beat("That's when I remembered the janitor.", P, {"leo": [0, 3, 0, 1.75]},
     [d("leo", "face", 0, face="worried"), d("leo", "shock", "w3", face="shock")],
     [shot(0, "prop:a", height=5.5, width=0.8), shot("w3", "leo", "close", 8, punch="w3")],
     turkeys=[fl(0, 3, [["w0", "open"]])], frames=[fr("a", 0, 3, 5.2, 4)])

beat("Whoever's left over.", H, {"janitor": [0, 3, 0]},
     [d("janitor", "hold", 0, item="mop"), d("janitor", "face", 0, face="talk")],
     [shot(0, "janitor", "close", 10, punch=0.1)])

beat("\"Hey, Brock,\" I said. \"Who picked you?\"", P, {"leo": [-3.2, 3, -20, 1.75], "brock": [3.8, 3.4, 15]},
     [d("leo", "point", 0.05, xy=[2, 8], face="smug"), d("brock", "face", 0, face="joy"), d("brock", "face", "w5", face="shock"),
      d("leo", "face", "w4", face="smug")],
     [shot(0, ["prop:a", "brock"], height=6, width=0.88), shot("w4", "leo", "close", 20)],
     turkeys=[fl(-3.2, 3, [["w0", "open"]])], frames=[fr("a", -3.2, 3, 5.0, 4)])

beat("Brock stopped laughing. He looked at his team. His team looked at the sky.", P,
     {"brock": [0, 4.6, 0], "zoe": [-3.7, 3, 0], "theo": [0, 3, 0], "ben": [3.7, 3, 0]},
     [d("brock", "hide", "w8"), d("zoe", "show", "w8"), d("theo", "show", "w8"), d("ben", "show", "w8"), d("brock", "face", 0, face="joy"), d("brock", "shock", "w1"), d("brock", "turn", "w4", yaw=-50), d("brock", "face", "w4", face="worried"),
      d("zoe", "look", "w9+0.1", nod=-28), d("theo", "look", "w10", nod=-28), d("ben", "look", "w10+0.1", nod=-28),
      d("zoe", "face", 0, face="neutral"), d("theo", "face", 0, face="neutral"), d("ben", "face", 0, face="neutral")],
     [shot(0, "brock", "close", 10), shot("w4", "brock", "medium", -20), shot("w8", ["zoe", "theo", "ben"])], life=(0, 1))

beat("In six years, nobody had ever picked Brock.", P, {"brock": [0, 3, 0]},
     [d("brock", "face", 0, face="sad"), d("brock", "look", "w3", nod=16)],
     [shot(0, "brock", "medium", 0), shot("w3", "brock", "close", 14)],
     signs=[dict(text="6 YEARS", over="brock", show="w1", z=7.0, size=0.6, hide="w3")])

beat("The floor let go of my knees. Gulp. No more Brock.", P, {"leo": [-3.6, 3, 0, 1.75], "brock": [3.6, 3, 0]},
     [d("leo", "sink", "w2", to=0, dur=0.35), d("leo", "hop", "w3+0.1"), d("leo", "face", "w3", face="joy"), d("leo", "face", "w6", face="shock"),
      d("brock", "face", 0, face="worried"), d("brock", "shock", "w5"), d("brock", "swallowed", "w7-0.1"),
      d("leo", "pose", "w9", pose="shrug", face="smug")],
     [shot(0, ["prop:a", "prop:b"], height=6.5, kick="w7+0.25", width=0.93), shot("w8", ["leo", "prop:b"], height=6, width=0.88)],
     turkeys=[fl(-3.6, 3, [["w0", "open"]], [[0, 1], ["w2+0.3", 1], ["w4", 0.01]]),
              fl(3.6, 3, [["w0", "open"], ["w8", ""]], [[0, 0.01], ["w4", 0.01], ["w5+0.1", 1.05]], id="f2")],
     frames=[fr("a", -3.6, 3, 4.6, 5.6), fr("b", 3.6, 3, 5.2, 5.6)])

beat("But the floor had never eaten a captain before. It got a tummy ache.", P, {"leo": [-4.4, 3.8, -20]},
     [d("leo", "look", 0, turn=-20), d("leo", "face", "w9", face="shock")],
     [shot(0, ["leo", "prop:a"], height=6, width=0.86), shot("w4", "prop:a", height=5.5, width=0.82),
      shot("w9", ["leo", "prop:a"], height=6, kick="w12", width=0.86)],
     turkeys=[fl(1.6, 3, [["w0", ""], ["w9", "sick"]],
                 [[0, 1], ["w9", 1], ["w10", 1.1], ["w11", 0.94], ["w12", 1.12], ["w13", 0.94], ["w13+0.3", 1.1]])],
     frames=[fr("a", 1.6, 2.4, 5.6, 4)], not_shown={"captain": "he is inside the floor"})

beat("Out popped Mia. Out popped Jax. Out popped Nora, still holding the glue.", P,
     {"mia": [0, 1, 0], "jax": [0, 1, 0], "nora": [0, 1, 0]},
     [d("mia", "spat", "w1-0.1", to=[-3.9, 3.4]), d("jax", "spat", "w4-0.1", to=[0, 5.0]), d("nora", "spat", "w7-0.1", to=[3.9, 3.4]),
      d("mia", "face", "w1", face="dizzy"), d("jax", "face", "w4", face="dizzy"), d("nora", "face", "w7", face="dizzy"),
      d("nora", "hold", "w8", item="glue", face="joy")],
     [shot(0, "prop:all", height=6, kick="w1", width=0.9), shot("w9", "nora", "medium", -10, pose_at="w10")],
     turkeys=[fl(0, 1, [["w0", "sick"]], [[0, 1], ["w1", 1.12], ["w2", 0.95], ["w4", 1.12], ["w5", 0.95], ["w7", 1.12], ["w8", 0.95]])],
     frames=[fr("all", 0, 3, 13.4, 7.5)])

beat("Then I heard Brock crying down there. I sighed.", P, {"leo": [-4, 4, -20], "brock": [2, 3, 0, 2.5]},
     [d("leo", "look", 0, turn=-20), d("brock", "face", 0, face="sob"), d("leo", "face", 0, face="worried"),
      d("leo", "pose", "w7", pose="hips", face="neutral")],
     [shot(0, ["leo", "prop:a"], height=6, width=0.88), shot("w3", "prop:head", height=6, width=0.8), shot("w7", "leo", "close", 20)],
     turkeys=[fl(2, 3, [["w0", "open sick"]])], frames=[fr("a", 2, 3, 5.2, 4), fr("head", 2, 3, 4.4, 3)])

beat("\"Fine. I pick Brock.\" And up he came.", P, {"leo": [-4, 3.8, -25], "brock": [2, 1.6, 0]},
     [d("leo", "face", 0, face="neutral"), d("leo", "point", "w1", xy=[2, 7], face="smug"), d("brock", "spat", "w5", to=[3.2, 4.6]), d("brock", "face", "w5", face="teary"),
      d("leo", "face", "w5", face="happy")],
     [shot(0, "leo", "close", 20), shot("w3", ["leo", "prop:a"], height=6, kick="w5", width=0.9)],
     turkeys=[fl(2, 1.6, [["w0", "open sick"]])], frames=[fr("a", 2.4, 3, 5.6, 7)])

beat("On Monday, the coach asked who wanted to be captain. Nobody moved.", P,
     {"coach": [0, 3, 0], "leo": [-1.8, 3, 0], "mia": [1.8, 3, 0], "brock": [-5.4, 3, 0], "jax": [5.4, 3, 0]},
     [d("coach", "hide", "w10"), d("leo", "show", "w10"), d("mia", "show", "w10"), d("brock", "show", "w10"), d("jax", "show", "w10"), d("coach", "pose", 0, pose="hips", face="talk"), d("coach", "wave", "w5", face="talk"),
      d("leo", "face", 0, face="terror"), d("mia", "face", 0, face="terror"), d("brock", "face", 0, face="terror"), d("jax", "face", 0, face="terror")],
     [shot(0, "coach", "medium", 12), shot("w5", "coach", "close", -12), shot("w10", ["leo", "mia", "brock", "jax"], width=0.92)], life=(0, 1))

beat("So the floor picked.", P, {"coach": [0, 3, 0]},
     [d("coach", "face", 0, face="neutral"), d("coach", "shock", "w1"), d("coach", "swallowed", "w2+0.1", dur=0.32)],
     [shot(0, "prop:a", height=6.5, kick="w2+0.4", width=0.86)],
     turkeys=[fl(0, 3, [["w0", "open"], ["w2+0.5", ""]], [[0, 0.01], [0.04, 0.01], ["w1+0.1", 1.08]])],
     frames=[fr("a", 0, 3, 5.6, 6)])

cast = dict(leo="red", mia="mia", jax="jax", nora="nora", teacher="teacher", sub="lunchlady", janitor="gary", brock="remy", zoe="zoe",
            theo="theo", ben="ben", kai="kai", rosa="rosa", milo="milo", coach="pizza_guy")
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
json.dump(dict(cast=cast, belly=False, beats=B), open(os.path.join(R, "bounce/clips/picked_last/plan.json"), "w"), indent=1)
print(len(B), "beats", " ".join(b["text"] for b in B).split() == open(os.path.join(R, "bounce/clips/picked_last/script.txt")).read().split())
