"""city_rooftop: a roof high over the city at night (metadata and areas in city_rooftop.json). Pieces from setkit.

Deck (middle), stair house (screen right), water tower (screen left), roof garden (behind the camera), city edge (far
screen left). Parapet all the way round, outside the camera's reach, and a full circle of city behind it.
"""
import setkit as Q

X0, Y0, X1, Y1 = -46.0, -30.0, 46.0, 46.0


def stair_house(k, x, y, brick, trim, tar, door_m, metal, w=13.0, d=9.0, h=10.5):
    k.box((x, y, h / 2), (w, d, h), brick)
    k.box((x, y, h + 0.35), (w + 1.2, d + 1.2, 0.7), trim, e=(Q.WORN,) * 4, top=tar, bottom=True)
    f = y + d / 2
    Q.door(k, x + 2.2, f, door_m, metal)
    Q.window(k, x - 3.4, f, 5.2, trim, w=3.0, h=3.0)
    Q.lamp_wall(k, x + 2.2, f, 8.3, metal)
    Q.antenna(k, x - 3, y, metal, z=h + 0.7)


def build(rng, lk):
    brick, conc = Q.paint("brick", "bricks"), Q.paint("concrete", "plaster")
    slab, tar = Q.paint("concrete", "tiles", tile=16.0), Q.paint("tar", "grit")
    metal, wood = Q.paint("metal", "panels", tile=6.0), Q.paint("wood", "planks")
    rust, roof = Q.paint("rust", "plaster"), Q.paint("roof", "shingles")
    door_m = Q.painted("door_teal", "planks", ("#173f4d", "#1f5f6b", "#2b7d84", "#58a8a3"), tile=5.0)
    leaf = Q.painted("leaf", "plaster", ("#1f4d3f", "#2f7350", "#4c9a5c", "#86c76f"), tile=3.0)
    k = Q.Kit("roof_deck")
    Q.floor(k, X0, Y0, X1, Y1, tar)
    Q.floor(k, -13, -9, 13, 30, slab, z=0.04, e=(Q.WORN,) * 4)                  # the paved middle
    Q.parapet(k, X0, Y0, X1, Y1, 2.6, brick, conc)
    Q.pipe(k, [(30, -28.5, 0.9), (9, -28.5, 0.9), (9, -28.5, 3.2), (-8, -28.5, 3.2)], rust)
    Q.lamp_string(k, (-10.6, -10.6, 11.0), (13.8, -11, 9.6), metal)
    Q.lamp_post(k, 20, 33, metal)
    k.build()
    Q.solo("stair_house", stair_house, -17, -14.5, brick, conc, tar, door_m, metal)
    Q.solo("water_tank", Q.water_tank, 18, -14, wood, metal, roof)
    Q.solo("vent_a", Q.vent, 6.5, -15, metal, Q.flat("vent_dark", "#26344a"))
    Q.solo("vent_b", Q.vent, -33, 2, metal, Q.flat("vent_dark", "#26344a"), w=6, d=4, h=4, yaw=-90)
    Q.solo("vent_c", Q.vent, 0.5, -17, metal, Q.flat("vent_dark", "#26344a"), w=3, d=3, h=2.2)
    Q.solo("crates", lambda k: [Q.crate(k, 11.5, -9.5, wood, yaw=14), Q.crate(k, 11.3, -9.6, wood, s=1.7, yaw=-20, z=2.4), Q.crate(k, 14.2, -8.2, wood, s=1.9, yaw=40)])
    Q.solo("barrels", lambda k: [Q.barrel(k, -8.2, -11.2, rust, metal), Q.barrel(k, -5.9, -12.4, rust, metal)])
    for i, (x, y) in enumerate(((-9, 40), (0, 42), (9, 40))):                   # the garden
        Q.solo("garden%d" % i, Q.plant_box, x, y, wood, leaf, rng, w=7.5)
    Q.solo("garden_shed", lambda k: [k.box((-19, 39, 3.5), (9, 7, 7), wood), Q.roof_gable(k, -23.5, 35.5, -14.5, 42.5, 7, 3, roof, wood),
                                     Q.door(k, -19, 35.5, door_m, metal, w=3.2, h=5.8, out=-1)])
    Q.solo("garden_crates", lambda k: [Q.crate(k, 15, 41, wood, s=2.0, yaw=10), Q.barrel(k, 17.6, 41.5, wood, metal, h=2.4)])
    c = Q.Kit("city")
    fronts = [Q.painted("city_%d" % i, "windows", walls + ("#ffcf7a", "#9fe3ff"), tile=t, wear=0, dirt=0, glow=0.5)
              for i, (walls, t) in enumerate(((("#151a3a", "#1b2147", "#2b3566"), 30.0), (("#2a1f52", "#332760", "#4b3a82"), 36.0),
                                              (("#12304a", "#173a56", "#265574"), 26.0)))]
    Q.skyline(c, rng, fronts, cy=12.0, valley=(75, 24))
    Q.floor(c, -400, -400, 400, 400, tar, z=-70, e=(Q.SEAM,) * 4)
    c.build(shadows=False)
    Q.sky_crack(6, -165, 62, 74, rng, width=15)
