"""Builds bounce/clips/five_minutes/plan.json (Five More MINUTES)."""
import json, os
P, K, BED, D = "playground", "park", "bedroom", "dining_room"
B = []


def d(who, do, at=0, **k):
    return dict(who=who, do=do, at=at, **k)


def ck(x, y, faces, scale=1.25, id="ck", **k):
    return dict(id=id, style="clock", at=[x, y, k.pop("yaw", 0)], scale=scale, faces=faces, **k)


def shot(at, on, size="group", az=0, height="chest", **k):
    s = dict(at=at, on=on, size=size, az=az, height=height, **k)
    if size == "group":
        s["world_az"] = True
    return s


def fr(name, x, y, w, h, dy=4, z=0):
    return dict(name=name, pos=[x, y, z], size=[w, dy, h])


def coin(path, scale=1.6, **k):
    return dict(prop="minutes", name="minutes", pos=path[0][1:3] + [path[0][4]], scale=scale, path=path, **k)


def sign(text, over, show, z=7.4, size=0.6, **k):
    return dict(text=text, over=over, show=show, z=z, size=size, **k)


def tower(x=0, y=-6):
    return dict(prop="clock_tower", name="tower", pos=[x, y, 0])


def beat(text, set_, place, do, shots, life=(0, 0), **k):
    b = dict(text=text, set=set_, place=place, do=do, shots=shots, life=list(life), **k)
    if set_ in (P, K):
        b["look"] = "day"
    if text.startswith(("I talk", "That night", "Then a tiny")):
        b["look"] = "bedroom_night"
    b["stash"] = dict({"leo": True} if "leo" in place else {}, **(k.get("stash") or {}))
    B.append(b)


Mi = dict(mia=40)
beat('In this town, if you say "five more minutes," you get ten years older.', K, {"jax": [0, 3.4, 0]},
     [d("jax", "hop", 0), d("jax", "face", 0, face="joy"), d("jax", "age", 0.12, to=20), d("jax", "hop", "w4"), d("jax", "age", "w4+0.1", to=30),
      d("jax", "face", "w4", face="shock"), d("jax", "age", "w8", to=40), d("jax", "pose", "w8", pose="hands_on_head", face="scream"),
      d("jax", "age", "w11+0.1", to=60), d("jax", "shock", "w11+0.1", face="terror")],
     [shot(0, "prop:all", width=0.9), shot("w4", "jax", "medium", 10), shot("w8", "prop:all", kick="w8+0.05", width=0.8), shot("w11", "jax", "close", -8, punch="w12")],
     turkeys=[ck(0, -12, [["w0", "open"], ["w3", ""], ["w8", "open"]], 1.9, walk=[["w0", 0, -4.5]], speed=11, scale_keys=[[0, 0.45], [0.35, 1.12], [0.55, 1], ["w8", 1], ["w8+0.15", 1.12], ["w9", 1]])], frames=[fr("all", 0, 1, 7.4, 10.5)],
     signs=[sign("AGE 20", "jax", 0.12, hide="w4"), sign("AGE 30", "jax", "w4+0.1", hide="w8"), sign("AGE 40", "jax", "w8", hide="w11")])

beat("Theo said it in bed. Now his alarm clock calls him sir.", BED, {"theo": [-5.9, -3, -90]},
     [d("theo", "sit", 0, on="bed", face="happy"), d("theo", "wave", 0.1), d("theo", "age", "w4", to=80), d("theo", "face", "w4", face="shock"), d("theo", "look", "w8", turn=30), d("theo", "face", "w9", face="smug")],
     [shot(0, "theo", "medium", 8), shot("w5", ["theo", "prop:alarm"], az=-90), shot("w9", "prop:al", az=-90, width=0.8)], frames=[fr("al", -6.2, 0.9, 3.6, 3, 3.6, 2.2)],
     props=[dict(prop="alarm_clock", name="alarm", on="bed", x=-6.2, y=0.9, yaw=-90, scale=1.2)])

beat("Zoe said it in the bathtub. She came out wrinkly, and it wasn't the water.", "bathroom", {"zoe": [0, 0, 0]},
     [d("zoe", "pose", 0, pose="both_arms_up", face="joy"), d("zoe", "age", "w5", to=80), d("zoe", "face", "w5", face="shock"),
      d("zoe", "jump", "w7", dx=0, dy=4.4, height=3), d("zoe", "pose", "w9", pose="hands_on_face", face="scream"), d("zoe", "pose", "w12", pose="shrug", face="worried")],
     [shot(0, "prop:tub", width=0.92), shot("w6", "prop:tub2", height=6, width=0.9), shot("w10", "zoe", "close", 8, punch="w13")],
     props=[dict(prop="bathtub", name="bathtub", pos=[0, 0, 0])], frames=[fr("tub", 0, 0, 7, 6), fr("tub2", 0, 2, 7, 7.5)])

beat("Kai said it to his video game six times. Now he only plays bingo.", BED, {"kai": [0, 2.5, 0]},
     [d("kai", "hold", 0, item="controller", until="w9-0.05"), d("kai", "face", 0, face="joy")]
     + [d("kai", "age", "w%d" % w, to=a) for w, a in ((3, 20), (4, 30), (5, 40), (6, 50), (7, 60), (8, 70))]
     + [d("kai", "face", "w6", face="shock"), d("kai", "hold", "w9", item="bingo_card"), d("kai", "face", "w9", face="neutral"), d("kai", "face", "w13", face="joy"), d("kai", "hop", "w13")],
     [shot(0, "kai", "medium", 10), shot("w4", ["kai", "prop:console"], width=0.86), shot("w9", ["kai", "prop:cage"], width=0.88)],
     props=[dict(prop="console", name="console", pos=[3.6, 2.0, 0], hide="w9"), dict(prop="bingo_cage", name="cage", pos=[4.0, 2.2, 0], show="w9")],
     signs=[sign("x6", "kai", "w7", hide="w9", size=0.8), sign("BINGO!", "kai", "w13", size=0.7)])

beat("And me? I'm Leo. I'm ten, and I have a mustache.", "driveway", {"leo": [0, 4, 0]},
     [d("leo", "wave", "w1", face="happy"), d("leo", "pose", "w5", pose="hips", face="smug"), d("leo", "face", "w10", face="sus")],
     [shot(0, "leo", "medium", 10), shot("w4", "leo", "close", -6, punch="w10")],
     signs=[sign("AGE 10", "leo", "w4+0.1", size=0.5, z=7.0, hide="w8")])

beat("I talk in my sleep.", BED, {"leo": [-8.6, -3.6, 0]}, [d("leo", "sleep", 0, on="bed")],
     [shot(0, "prop:b", az=-12, height="high", width=0.86)], frames=[fr("b", -8.2, -3.2, 5, 5, 6, 2)],
     signs=[dict(text="5 more minutes...", pos=[-8.4, -5.6, 6.6], show="w1", size=0.42)])

beat("My best friend Mia never says it. She's too careful.", K, {"leo": [-1.9, 3, 0], "mia": [1.9, 3, 0]},
     [d("leo", "look", 0, turn=-25), d("mia", "wave", "w3", face="happy"), d("leo", "face", 0, face="happy"),
      d("mia", "pose", "w7", pose="cover", face="worried", hold=3)],
     [shot(0, ["leo", "mia"]), shot("w4", "mia", "close", 10)], life=(1, 1))

beat("The big town clock loves it. Every time somebody asks for more time, it grins and eats their years.", K, {"dex": [2.6, 4, 0]},
     [d("dex", "face", 0, face="happy"), d("dex", "pose", "w8", pose="both_arms_up", face="talk"), d("dex", "age", "w12", to=60), d("dex", "face", "w12", face="shock")],
     [shot(0, "prop:tw", width=0.95), shot("w3", "prop:top", height=8, width=0.86), shot("w7", "dex", "medium", 10), shot("w12+0.25", "prop:top", height=8, width=0.86, punch="w16+0.1")],
     turkeys=[ck(0, -4.6, [["w0", ""], ["w13+0.1", "open"], ["w17", ""], ["w18", "open"]], 1.15, z=9, scale_keys=[[0, 1], ["w4", 1], ["w4+0.2", 1.1], ["w5", 1], ["w16", 1], ["w17", 1.14], ["w17+0.25", 1]])],
     props=[tower()] + [coin([[0, 2.6, 4, 0, 5], ["w12+%g" % (i * .16), 2.6, 4, 0, 5], ["w13+%g" % (.35 + i * .3), 1.6 - i * .8, 0, 0, 13], ["w14+%g" % (.4 + i * .3), 0, -3.4, 0, 10.7]],
                             show="w12+%g" % (i * .16), hide="w14+%g" % (.42 + i * .3)) for i in range(3)],
     frames=[fr("tw", 0, -5, 11.5, 20), fr("top", 0, -4.6, 7, 8.6, z=9)])

beat("But Grandma told me a secret.", D, {"grandma": [-2.3, 3, -14], "leo": [2.5, 3, 14]},
     [d("grandma", "look", "w1", turn=-15), d("grandma", "face", 0, face="sus"), d("leo", "face", 0, face="happy"), d("leo", "shock", "w5")],
     [shot(0, ["grandma", "leo"])])

beat('"That clock only takes time from people who ask.', K, {"milo": [2.6, 4, 0]},
     [d("milo", "pose", "w3", pose="both_arms_up", face="talk"), d("milo", "age", "w8", to=60), d("milo", "face", "w8", face="shock")],
     [shot(0, "prop:top", height=8, width=0.86), shot("w4", "milo", "medium", 8, punch="w8")],
     turkeys=[ck(0, -4.6, [["w0", ""]], 1.15, z=9)], props=[tower()], frames=[fr("top", 0, -4.6, 7, 8.6, z=9)])

beat("It can't touch time you give away.\"", D, {"grandma": [-1.8, 3, 0], "leo": [1.8, 3, 0]},
     [d("grandma", "hold", 0, item="minutes", until="w4"), d("grandma", "face", 0, face="talk"), d("grandma", "give", "w5", to="leo", item="minutes"), d("leo", "face", 0, face="happy")],
     [shot(0, "grandma", "medium", 12), shot("w3", ["grandma", "leo"], punch="w5")])

beat("Then she gave me five minutes to finish my cookie.", D, {"grandma": [-1.8, 3, 0], "leo": [1.8, 3, 0]},
     [d("grandma", "face", 0, face="happy"), d("grandma", "give", "w2", to="leo", item="minutes", until="w6"), d("leo", "eat", "w7", item="cookie"), d("leo", "face", "w7", face="joy")],
     [shot(0, ["grandma", "leo"]), shot("w6", "leo", "close", -18)])

SW = dict(prop="swing_set", name="swing", pos=[0, 1, 0])
beat("On Saturday, Mia was on the swings.", K, {"mia": [2.2, 1, 0]}, [d("mia", "sit", 0, on="swing2", already=True, face="joy")],
     [shot(0, "prop:sw", width=0.95), shot("w3", "prop:m", width=0.84)], props=[SW], frames=[fr("m", 2.2, 1.6, 5.2, 7), fr("sw", 0, 1, 10, 7.4)], life=(0, 1))

beat('"Time to go!" yelled Mom. And Mia forgot.', K, {"mom": [-5.6, 5, -20], "mia": [2.2, 1, 0]},
     [d("mia", "sit", 0, on="swing2", already=True, face="joy"), d("mom", "wave", 0, face="talk"), d("mia", "face", "w5", face="happy")],
     [shot(0, "mom", "medium", 10), shot("w5", "prop:h", width=0.8)], props=[SW], frames=[fr("h", 2.2, 1.6, 4, 4.4, z=2.4)])

beat('"Five more minutes!" Poof. Mia was twenty.', K, {"mia": [2.2, 1, 0]},
     [d("mia", "sit", 0, on="swing2", already=True, face="joy"), d("mia", "face", 0, face="talk"), d("mia", "age", "w3", to=20), d("mia", "face", "w3", face="shock")],
     [shot(0, "prop:h", width=0.8), shot("w2+0.2", "prop:m", width=0.84, punch="w6")], props=[SW], frames=[fr("m", 2.2, 1.6, 5.2, 7.4), fr("h", 2.2, 1.6, 4, 4.4, z=2.4)],
     signs=[dict(text="AGE 20", pos=[2.2, 2.6, 7.2], show="w5", size=0.55)])

beat('"Wait, I only wanted five more minutes!" Poof. Thirty.', K, {"mia": [0, 4.4, 0], "leo": [-4.2, 4.4, -10]}, ages=dict(mia=20),
     do=[d("mia", "pose", 0, pose="hands_on_head", face="worried"), d("mia", "pose", "w4", pose="shrug", face="talk"), d("mia", "age", "w7", to=30), d("mia", "shock", "w7"),
         d("leo", "face", 0, face="worried"), d("leo", "shock", "w7")],
     shots=[shot(0, "mia", "medium", 8), shot("w5", ["mia", "leo"], kick="w7+0.05")], signs=[sign("AGE 30", "mia", "w8", size=0.55)])

beat('"Stop making me say five more minutes!" Poof. Forty.', K, {"mia": [0, 4.4, 0]}, ages=dict(mia=30),
     do=[d("mia", "pose", 0, pose="both_arms_up", face="furious"), d("mia", "pose", "w4", pose="hands_on_head", face="scream"), d("mia", "age", "w7", to=40), d("mia", "shock", "w7", face="terror")],
     shots=[shot(0, "mia", "close", 10, punch="w2"), shot("w5", "mia", "medium", -8, kick="w7+0.05")], signs=[sign("AGE 40", "mia", "w8", size=0.55)])

beat("Her knees cracked. She asked me about my taxes.", K, {"mia": [1.8, 4.4, 8], "leo": [-1.9, 4.4, -8]}, ages=Mi,
     do=[d("mia", "look", "w1", nod=30), d("mia", "sfx", "w1", name="wood_knock", gain=0.9), d("mia", "sfx", "w2", name="wood_knock", gain=0.9), d("mia", "hop", "w1"),
         d("mia", "hold", "w3", item="homework"), d("mia", "face", "w3", face="talk"), d("leo", "face", 0, face="worried"), d("leo", "face", "w8", face="dizzy")],
     shots=[shot(0, "prop:kn", height=1.8, width=0.8, kick="w1"), shot("w3", ["mia", "leo"]), shot("w7", "leo", "close", -10)], frames=[fr("kn", 1.8, 4.4, 2.6, 2.4)],
     not_shown={"knees": "close shot of her knees with a crack sound"})

beat('The clock climbed down from its tower. "Delicious," it said.', K, {}, [],
     [shot(0, "prop:tw", width=0.95), shot("w6", "prop:lo", width=0.86, kick="w7", height=2)],
     turkeys=[ck(0, -4.6, [["w0", ""], ["w7", "open"], ["w8", ""]], 1.3, z=9, walk=[["w1", 0, 0.4], ["w6", 0, 1.6]], z_keys=[[0, 9], ["w2", 9], ["w5+0.2", 0], ["w9", 0]], pecks=[])],
     props=[tower()], frames=[fr("tw", 0, -4, 13.5, 17), fr("lo", 0, 1, 7.4, 8.4)], sfx=[["thud", "w5+0.2", 0.9]], life=(0, 1))

beat("It chased us across town. I ran. Mia power walked.", "school_front", {"leo": [-9, 3.4, -90], "mia": [-13, 0.6, -90]}, ages=Mi,
     do=[d("leo", "run", 0, to=[30, 3.4], stop=False), d("mia", "walk", 0, to=[14, 0.6], stop=False), d("leo", "face", 0, face="scream"), d("mia", "face", 0, face="furious")],
     shots=[shot(0, "prop:ch", width=0.95), shot("w5", "leo", "medium", 25, follow=True), shot("w7", "mia", "medium", 30, follow=True)],
     turkeys=[ck(-19, -1.6, [["w0", "open"]], 1.2, walk=[["w0", 6, -1.6]], speed=8.0, face_yaw=-50)], frames=[fr("ch", -11, 1.5, 18, 8)], life=(0, 0))

beat('The clock opened its mouth. "Go on," it said. "Beg me for more time."', K, {"leo": [-4.4, 5, -30], "mia": [4.4, 5, 30]}, ages=Mi,
     do=[d("leo", "face", 0, face="terror"), d("mia", "face", 0, face="terror"), d("leo", "shock", "w2"), d("mia", "shock", "w2"), d("leo", "pose", "w9", pose="hands_on_head", face="terror")],
     shots=[shot(0, "prop:c", width=0.95), shot("w5", "prop:f", width=0.8, height=2.5), shot("w9", "prop:c", width=0.95, punch="w13")],
     turkeys=[ck(0, -1, [["w0", ""], ["w2", "open"], ["w5", ""], ["w6", "open"], ["w7", ""], ["w9", "open"], ["w10", ""], ["w11", "open"]], 1.7)],
     frames=[fr("c", 0, 2, 14, 10.4), fr("f", 0, -1, 7.4, 6, z=3.4)])

beat("That's when I remembered", K, {"leo": [0, 4, 0]}, [d("leo", "face", 0, face="worried"), d("leo", "shock", "w3", face="shock")],
     [shot(0, "leo", "close", 8, punch="w3")])
beat("Grandma.", D, {"grandma": [0, 3, 0]}, [d("grandma", "hold", 0, item="minutes"), d("grandma", "face", 0, face="happy")], [shot(0, "grandma", "medium", 10)])

beat('I turned to Mia. "Here. Take five of my minutes." Ding. Mia was thirty.', K, {"leo": [-1.9, 4, 0], "mia": [1.9, 4, 0]}, ages=Mi,
     do=[d("leo", "face", 0, face="smug"), d("mia", "face", 0, face="terror"), d("leo", "give", "w5", to="mia", item="minutes", until="w10"), d("mia", "age", "w10", to=30), d("mia", "turn", "w10-0.1", yaw=0), d("mia", "face", "w10", face="joy")],
     frames=[fr("m", 1.6, 4, 5, 7.4)], shots=[shot(0, ["leo", "mia"]), shot("w4", "leo", "close", -25), shot("w6", ["leo", "mia"]), shot("w10-0.15", "prop:m", width=0.86, punch="w10")], signs=[sign("AGE 30", "mia", "w12", size=0.55)])

beat("The clock stopped smiling.", K, {}, [], [shot(0, "prop:f", width=0.84, punch="w2")], turkeys=[ck(0, 0, [["w0", ""], ["w2", "worried"]], 1.6)], frames=[fr("f", 0, 0, 8, 9)])

beat('"Take five of mine!" yelled Mom. Ding. Twenty.', K, {"mom": [-3.2, 4, -15], "mia": [3.0, 4, 10]}, ages=dict(mia=30),
     do=[d("mom", "hold", 0, item="minutes", until="w3"), d("mom", "face", 0, face="talk"), d("mia", "face", 0, face="happy"), d("mia", "age", "w6", to=20), d("mia", "face", "w6", face="joy")],
     shots=[shot(0, "mom", "medium", 10), shot("w3-0.1", ["mom", "mia"], kick="w6+0.05")],
     props=[coin([[0, -2.2, 5, 0, 3.6], ["w3", -2.2, 5, 0, 3.6], ["w5", 0.4, 5, 200, 6.4], ["w6", 3, 5, 360, 3.4]], 1.2, show="w3", hide="w6")], signs=[sign("AGE 20", "mia", "w7", size=0.55)])

T = dict(mom=[-4.8, 3, 0], grandma=[0, 3, 0], ben=[4.8, 3, 0], zoe=[-7.2, -1.2, 0], kai=[-2.4, -1.2, 0], dex=[2.4, -1.2, 0], milo=[7.2, -1.2, 0])
beat("Then the whole town yelled it. Ding. Ding. Ding.", K, T, ages=dict(zoe=80, kai=70, dex=60, milo=60),
     do=[d(n, "pose", 0.05 * i, pose="both_arms_up", face="joy", hold=5) for i, n in enumerate(T)] + [d(n, "hop", "w%d" % w) for n, w in (("mom", 2), ("ben", 3), ("zoe", 4), ("milo", 4), ("grandma", 6), ("kai", 7), ("dex", 8))],
     shots=[shot(0, "prop:all", width=0.96), shot("w6-0.1", "prop:all", width=0.96, height=2, kick="w8")],
     props=[coin([[0, v[0], v[1] + 1, 0, 5.8], ["w%d" % (4 + i % 3), v[0], v[1] + 1, 0, 5.8], ["w%d+0.35" % (6 + i % 3), v[0] * .6, v[1] + 1, 360, 13]], 1.2, show="w%d" % (4 + i % 3)) for i, v in enumerate(T.values())],
     frames=[fr("all", 0, 1.5, 15, 9)], life=(2, 2))

beat("Mia was ten again. Theo was ten again. My mustache fell off.", K, {"mia": [0, 4, 0], "theo": [0, 4, 0], "leo": [0, 4, 0]}, ages=dict(mia=20, theo=80),
     stash=dict(leo="w9+0.1"),
     do=[d("mia", "age", "w2", to=10), d("mia", "pose", "w2", pose="both_arms_up", face="joy"), d("mia", "hide", "w4"), d("theo", "show", "w4"), d("theo", "age", "w6", to=10), d("theo", "face", "w4", face="happy"), d("theo", "pose", "w6", pose="both_arms_up", face="joy"),
         d("theo", "hide", "w8"), d("leo", "show", "w8"), d("leo", "face", "w8", face="happy"), d("leo", "face", "w10", face="shock"), d("leo", "look", "w10", nod=24), d("leo", "sfx", "w11", name="boing", gain=0.6)],
     shots=[shot(0, "mia", "medium", 8), shot("w4", "theo", "medium", -8), shot("w8", "prop:h", width=0.8)], frames=[fr("h", 0, 4.6, 3.4, 4.6, 1, 1.6)],
     props=[dict(prop="mustache", name="mustache", pos=[0, 4.7, 4.02], scale=1.25, show="w9+0.1", path=[["w9+0.1", 0, 4.75, 0, 4.02], ["w10", 0, 4.95, 25, 3.8], ["w11", 0.2, 5.2, -30, 2.6], ["w11+0.3", 0, 5.3, 20, 0.1]])],
     not_shown={"mustache": "it is on Leo's face, then drops", "fell": "the mustache falls to the ground"})

beat("And the clock got smaller, and smaller, until it fit on my wrist.", K, {"leo": [-3.4, 4, 0]}, stash=dict(leo=0),
     do=[d("leo", "look", 0, turn=-28), d("leo", "face", 0, face="shock"), d("leo", "face", "w5", face="joy"), d("leo", "hold", "w8", item="wrist_clock", arm="down"), d("leo", "look", "w8", nod=20)],
     shots=[shot(0, ["leo", "prop:c"], width=0.92), shot("w8", "prop:w", width=0.8)],
     turkeys=[ck(3, 2, [["w0", "worried"]], 1.5, walk=[["w5", -1.0, 4.6]], speed=6, face_yaw=0, scale_keys=[[0, 1], ["w3", 1], ["w4", 0.6], ["w5", 0.6], ["w6", 0.3], ["w8", 0.18]], hide="w8")],
     frames=[fr("c", 3, 2, 6.6, 8.6), fr("w", -2.1, 4.6, 2.8, 2.6, 2, 0.9)], sfx=[["boing", "w4", 0.6], ["boing", "w6", 0.6]])

beat('That night, Mom said, "Bedtime, Leo." I didn\'t say a word.', BED, {"mom": [-1.9, 2.5, -10], "leo": [1.9, 2.5, 10]}, stash=dict(leo=0),
     do=[d("mom", "face", "w3", face="talk"), d("mom", "point", "w4", xy=[-7, 6]), d("leo", "hold", 0, item="wrist_clock", arm="down"), d("leo", "face", 0, face="neutral"), d("leo", "face", "w6", face="sus"), d("leo", "look", "w9", turn=20)],
     shots=[shot(0, ["mom", "leo"]), shot("w6", "leo", "close", 8)])

beat('Then a tiny voice on my wrist said, "Five more minutes?" Poof. Now it\'s a sundial.', BED, {"leo": [0, 2.5, 0]}, stash=dict(leo=0),
     do=[d("leo", "hold", 0, item="wrist_clock", arm="down", until="w11"), d("leo", "hold", "w11", item="wrist_sundial", arm="down"), d("leo", "look", 0, nod=22, turn=-14), d("leo", "face", 0, face="shock"), d("leo", "face", "w12", face="smug")],
     shots=[shot(0, "leo", "medium", 6), shot("w4", "prop:w", width=0.8), shot("w11-0.1", "prop:w", width=0.8)],
     frames=[fr("w", 1.4, 3.1, 2.8, 2.6, 2, 0.9)], sfx=[["ui_pop", "w11", 0.8], ["whoosh", "w11", 0.5], ["ding", "w15", 0.6]])

cast = dict(leo="red", mia="mia", mom="mom", grandma="grandma", theo="theo", zoe="zoe", kai="kai", jax="jax", dex="dex", milo="milo", ben="ben")
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
json.dump(dict(cast=cast, belly=False, beats=B), open(os.path.join(R, "bounce/clips/five_minutes/plan.json"), "w"), indent=1)
print(len(B), "beats", " ".join(b["text"] for b in B).split() == open(os.path.join(R, "bounce/clips/five_minutes/script.txt")).read().split())
