"""sky_rift: floating islands inside the crack in the sky (areas in sky_rift.json). Pieces from setkit.

Main island (middle), broken stairs up to the light (back), a torn-off piece of Leo's street (screen left island), crystal
garden (screen right), the far stones (behind the camera). Rocks float all the way round and a cloud sea closes the bottom.
"""
import math

import setkit as Q


def street_bit(k, x, y, brick, plaster, roof, wood, metal, tar):
    """A corner of home that fell in: half a house, its door and lit window."""
    k.box((x, y - 5, 5), (13, 8, 10), plaster)
    k.box((x, y - 5, 1.2), (13.3, 8.3, 2.4), brick)
    Q.roof_gable(k, x - 6.5, y - 9, x + 6.5, y - 1, 10, 4.5, roof, plaster)
    Q.door(k, x + 2.5, y - 0.85, Q.painted("door_home", "planks", ("#5a1f2b", "#8a3038", "#b0484a", "#e08a6a"), tile=5.0), metal, w=3.4, h=6.6)
    Q.window(k, x - 3.2, y - 0.85, 5.4, wood, w=3.0, h=3.0)


def build(rng, lk):
    rock, top = Q.paint("rock", "rock", tile=14.0), Q.painted("rift_moss", "grit", ("#2d2a5c", "#3f4580", "#55639c", "#7d93c4"), tile=13.0)
    brick, plaster = Q.paint("brick", "bricks"), Q.paint("plaster", "plaster")
    roof, wood = Q.paint("roof", "shingles"), Q.paint("wood", "planks")
    metal, tar = Q.paint("metal", "panels", tile=6.0), Q.paint("tar", "grit")
    step = Q.painted("rift_step", "blocks", ("#453a78", "#6a5ca0", "#8a7cc0", "#b9aee6"), tile=8.0)
    k = Q.Kit("islands")
    Q.island(k, 0, 6, 27, rock, rng, top=top)
    Q.island(k, 54, 2, 23, rock, rng, top=tar, z=0.3)
    Q.island(k, -51, 4, 21, rock, rng, top=top, z=-1.0)
    for x, y, r, z in ((29.3, 4, 2.0, 0.15), (-29, 6, 2.0, -0.4)):                          # stepping stones
        Q.island(k, x, y, r, rock, rng, top=top, z=z, sides=8)
    st = Q.Kit("rift_stairs")
    for i in range(7):                                                                    # stairs breaking apart as they rise
        q = 1.2 + i * 1.5
        st.box((math.sin(i * 0.9) * 0.7 * i * 0.4, -13 - i * 3.4, q - 0.5 - 0.5), (9 - i * 0.5, 3.0, 1.2), step, yaw=i * i * 0.6, e=(Q.WORN,) * 4, bottom=True)
    Q.occluder(st.build())
    Q.rubble(k, -9, -10, 4, 9, rock, rng)
    Q.rubble(k, 14, 19, 5, 10, rock, rng)
    k.build()
    Q.solo("home", street_bit, 54, -4, brick, plaster, roof, wood, metal, tar)
    Q.solo("home_lamp", Q.lamp_post, 45, -1, metal, z=0.3)
    for i, (x, y, s, c) in enumerate(((-11, -8, 1.5, "#b58cff"), (11.5, -9, 1.1, "#7fe0ff"), (-17, 14, 1.2, "#ff8ad8"), (16, 9, 0.9, "#b58cff"),
                                      (-8, 27, 1.4, "#7fe0ff"), (9, 28, 1.2, "#ff8ad8"),
                                      (-54, -6, 2.4, "#b58cff"), (-60, -1, 1.6, "#7fe0ff"), (-44, -6, 1.4, "#ff8ad8"))):
        Q.solo("crystal%d" % i, Q.crystal, x, y, c, s, 170 if i < 6 else 260, z=-1.0 if x < -30 else 0.0)
    for i, (x, y, s) in enumerate(((-20, -6, 2.6), (19, -7, 3.0), (-19, 23, 2.4), (20, 21, 2.2), (2, 29.5, 2.0))):
        Q.solo("boulder%d" % i, Q.boulder, x, y, -0.2, s, rock, rng)
    f = Q.Kit("floating")
    for r, n, zz, ss in ((88, 15, (-16, 24), (3, 7)), (118, 26, (-34, 46), (7, 15)), (150, 34, (-50, 60), (16, 30))):
        def rockfn(x, y, yaw, zz=zz, ss=ss):
            if abs(x) < 22 and y < 0 and zz[1] < 50:                                       # keep the light clear
                return
            Q.boulder(f, x, y, rng.uniform(*zz), rng.uniform(*ss), rock, rng, below=True)
        Q.ring(rng, r, n, rockfn, cy=6.0)
    f.build(shadows=False)
    c = Q.Kit("cloud_sea")
    cloud = Q.painted("cloud_sea", "plaster", ("#5a2a9a", "#8a3fb8", "#c05fd0", "#ff9ade"), tile=120.0, wear=0, dirt=0, glow=0.7)
    Q.floor(c, -900, -900, 900, 900, cloud, z=-58, e=(Q.SEAM,) * 4)
    c.tube((0, 0, -58), 700, 700, 100, cloud, 40, cap=False, e=(Q.SEAM,) * 4)                # cloud bank closing the horizon
    c.build(shadows=False)
    Q.sky_crack(0, -120, 42, 70, rng, width=22, tilt=6, colors=("#ff5fd2", "#ffc2f0", "#ffffff"))
