"""ruin_chamber: a closed, torchlit stone room under the ruins (areas in ruin_chamber.json). One setkit.room() call.

Altar (back), map wall (screen left), treasure corner (screen right), sealed door (behind the camera)."""
import setkit as Q
import sets_school as K


def altar(k, smooth, st):
    Q.steps(k, 0, -7.2, 12, 2, smooth)
    k.box((0, -11.8, 0.6), (12, 4, 1.2), smooth)
    k.box((0, -11.6, 2.3), (4.2, 2.2, 2.2), st)


def build(rng, lk):
    st, tiles = Q.painted("vault_block", "blocks", ("#3b2b45", "#6b4c56", "#855f5d", "#a37a66", "#cfa47c"), tile=11.0), \
        Q.painted("vault_tile", "tiles", ("#33263f", "#5b4150", "#745558", "#96735f"), tile=12.0, rough=0.6)
    smooth, wood = Q.paint("sandstone", "plaster", tile=8.0), Q.paint("wood", "planks")
    metal, dark = Q.paint("metal", "panels", tile=6.0), Q.flat("carved_dark", "#2a1b30")
    cloth = Q.painted("cloth_red", "plaster", ("#4a1630", "#7d2340", "#a83850", "#dd7a68"), tile=5.0)
    X0, Y0, X1, Y1, H = -18.0, -14.0, 18.0, 15.0, 14.0

    def back(k):
        for x in (-9, 9):
            Q.banner(k, x, Y0, 12.2, cloth, w=3.4, h=7)
        k.box((0, Y0 + 0.3, 7.2), (7, 0.6, 7.6), smooth, e=(Q.WORN,) * 4, bottom=True)        # carved sun
        k.box((0, Y0 + 0.66, 7.2), (6.0, 0.12, 0.35), dark)
        for i, s in enumerate((4.6, 3.2, 1.8)):
            k.box((0, Y0 + 0.7 + 0.1 * i, 7.2), (s, 0.2, s), (dark, smooth, Q.glow("sun_gem", "#b58cff", 1.6))[i], e=(Q.WORN,) * 4, bottom=True)

    def left(k):                                                                          # map wall, x = X1
        k.box((X1 - 0.2, -2, 6.5), (0.4, 11, 6), smooth, e=(Q.WORN,) * 4, bottom=True)
        for y, z, a, b in ((-4.5, 7.4, 2.4, 1.6), (-0.8, 6.2, 3.0, 2.2), (1.8, 8.0, 1.4, 1.2), (-3.2, 5.0, 1.6, 1.0)):
            k.box((X1 - 0.45, y, z), (0.16, a, b), dark)
        for y, z in ((-4.5, 7.4), (-0.8, 6.2), (1.8, 8.0)):
            k.box((X1 - 0.6, y, z), (0.2, 0.5, 0.5), Q.glow("map_dot", "#ffb13d", 2.0))

    def front(k):                                                                         # sealed stone door, y = Y1
        k.box((0, Y1 - 0.4, 5), (9, 0.8, 10), smooth, e=(Q.WORN,) * 4)
        k.box((0, Y1 - 0.85, 4.6), (0.25, 0.1, 9.2), dark)
        Q.banner(k, -9, Y1, 11.5, cloth, out=-1)
        Q.banner(k, 9, Y1, 11.5, cloth, out=-1)

    Q.room("vault", X0, Y0, X1, Y1, H, tiles, st, Q.painted("vault_roof", "blocks", ("#2c2038", "#4a3548", "#5d4550", "#745a5c"), tile=12.0),
           trim=smooth, beams=wood, dress={"back": back, "left": left, "front": front})
    Q.solo("altar", altar, smooth, st)
    for i, (x, y) in enumerate(((-15, -11), (15, -11), (-15, 12), (15, 12))):
        Q.solo("vault_col%d" % i, Q.column, x, y, H - 2, smooth)
    for i, (x, y) in enumerate(((-8.2, -11), (8.2, -11), (-11, 12.3), (11, 12.3))):
        Q.solo("vault_fire%d" % i, Q.brazier, x, y, smooth, energy=420)
    Q.solo("vault_gem", Q.crystal, 0, -11.6, s=0.6, energy=160, z=3.4)
    gold = Q.painted("gold", "grit", ("#8a4b1f", "#c98a2b", "#edbb45", "#ffe48a"), tile=3.0, rough=0.4)
    Q.solo("vault_loot", lambda k: [Q.crate(k, -14.6, -2, wood, yaw=8, edge=metal), Q.crate(k, -15.2, 1.8, wood, s=2, yaw=-15, edge=metal), Q.barrel(k, -15.6, -5.4, wood, metal)])
    Q.solo("vault_gold", lambda k: [k.tube((-11.8, 0.4, 0), 2.0, 0.3, 1.5, gold, 9), Q.rubble(k, -11.5, 0.6, 2.8, 14, gold, rng, s=(0.25, 0.5))])
    K.area_light((0, 3.0, H - 1.5), (12.0, 12.0), 900.0, "#ffd9b0", shadow=True, square=True)
