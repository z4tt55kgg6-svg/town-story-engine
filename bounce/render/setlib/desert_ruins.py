"""desert_ruins: a giant ruined temple yard in the desert (areas in desert_ruins.json). Pieces from setkit.

Yard (middle), temple steps (back), roofed colonnade (screen left), fallen giant (screen right), great gate (behind the
camera). The yard wall goes all the way round, its broken top never reaches the ground, and dunes close the horizon.
"""
import setkit as Q

X0, Y0, X1, Y1 = -58.0, -26.0, 58.0, 48.0


def broken_wall(k, p0, p1, m, rng, h=9.0, openings=()):
    """Closed wall with a crumbled top: full-length base, then blocks of different heights along it."""
    Q.wall(k, p0, p1, h, m, t=3.0, openings=openings, overrun=3.0)
    n = int(max(abs(p1[0] - p0[0]), abs(p1[1] - p0[1])) // 6)
    ux, uy = (p1[0] - p0[0]) / n, (p1[1] - p0[1]) / n
    L = (ux * ux + uy * uy) ** 0.5
    for i in range(n):
        q = rng.choice((0, 2, 2, 4, 6))
        if q:
            k.box((p0[0] + ux * (i + 0.5) + uy / L * 1.5, p0[1] + uy * (i + 0.5) - ux / L * 1.5, h + q / 2),
                  (abs(ux) + (3 if abs(uy) > abs(ux) else 0), abs(uy) + (3 if abs(ux) > abs(uy) else 0), q), m, e=(Q.WORN,) * 4)


def giant_head(k, x, y, m, dark, yaw=25.0):
    """Half-buried stone face."""
    import math
    a = math.radians(yaw)

    def p(u, v, z):
        return x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a), z
    k.box(p(0, 0, 4.5), (10, 9, 9), m, yaw)
    k.box(p(0, 0, 10), (12, 10, 2.2), m, yaw, e=(Q.WORN,) * 4, bottom=True)
    k.box(p(0, 5.0, 4.6), (1.8, 1.6, 3.4), m, yaw, e=(Q.WORN,) * 4, bottom=True)
    k.box(p(0, 4.7, 7.4), (8.6, 1.0, 0.9), m, yaw, e=(Q.WORN,) * 4, bottom=True)
    for s in (-1, 1):
        k.box(p(s * 2.7, 4.52, 6.0), (2.0, 0.2, 1.1), dark, yaw)
    k.box(p(0, 4.52, 2.0), (4.2, 0.2, 0.7), dark, yaw)


def temple(k, smooth, st):
    """Steps, platform, four columns and the gable: steps aside as one piece when the camera stands behind it."""
    Q.steps(k, 0, -12, 18, 5, smooth)
    k.box((0, -22.5, 1.5), (26, 8, 3), smooth)
    for x in (-10.5, -5.2, 5.2, 10.5):
        Q.column(k, x, -20.5, 12, smooth, z=3.0)
    k.box((0, -21.5, 17.0), (27, 6, 2), st, e=(Q.WORN,) * 4, bottom=True)
    Q.roof_gable(k, -13.5, -24.5, 13.5, -18.5, 18, 4, smooth, st, over=0.6)


def build(rng, lk):
    st, stf = Q.paint("sandstone", "blocks", tile=12.0), Q.paint("sandstone", "tiles", tile=18.0)
    smooth, sand = Q.paint("sandstone", "plaster", tile=8.0), Q.paint("sand", "sand", tile=22.0)
    wood, dark = Q.paint("wood", "planks"), Q.flat("carved_dark", "#5a3530")
    cloth = Q.painted("cloth_teal", "plaster", ("#14505a", "#1d7378", "#2c9690", "#7fd0b8"), tile=5.0)
    k = Q.Kit("yard")
    Q.floor(k, X0, Y0, X1, Y1, sand)
    Q.floor(k, -11, -12, 11, 40, stf, z=0.05, e=(Q.WORN,) * 4)
    broken_wall(k, (X0, Y0), (X1, Y0), st, rng, h=13)
    broken_wall(k, (X0, Y1), (X0, Y0), st, rng)
    broken_wall(k, (X1, Y1), (X0, Y1), st, rng, h=12, openings=[(52, 64, 0, 10)])        # the great gate
    broken_wall(k, (X1, Y0), (X1, Y1), st, rng)
    Q.floor(k, 26, -18, 57, 34, stf, z=0.06, e=(Q.WORN, Q.DIRT, Q.WORN, Q.WORN))         # colonnade
    k.box((0, -25.9, 7.0), (5, 0.4, 8), dark)
    for x in (-7.8, 7.8):
        Q.banner(k, x, -25.9, 14.0, cloth, h=7)
    k.build()
    Q.solo("temple", temple, smooth, st)
    r = Q.Kit("colonnade_roof")
    Q.roof_flat(r, 25, -19, 58, 35, 12.0, st, t=1.2, beams=wood, every=5.0)
    for y in (-8, 8, 24):
        Q.lamp_hang(r, 41, y, 12.0, Q.flat("iron", "#3a3340"), drop=2.0, energy=700)
    Q.cutaway(r.build(), (0, 0, 12.0), (0, 0, -1))
    for i, y in enumerate((-16, -6, 4, 14, 24, 33)):
        Q.solo("col_l%d" % i, Q.column, 27, y, 11, smooth)
    for i, (x, y, b) in enumerate(((-15, -11, 0.0), (15, -11, 0.35), (-16, 24, 0.55), (16, 26, 0.0), (-30, -15, 0.6))):
        Q.solo("col%d" % i, Q.column, x, y, 13, smooth, broken=b)
    for i, (x, y) in enumerate(((-9.6, -9.5), (9.6, -9.5), (-9, 38), (9, 38), (41, 29), (41, -12))):
        Q.solo("fire%d" % i, Q.brazier, x, y, smooth, energy=300)
    Q.solo("giant", giant_head, -27, 0, st, dark)
    b = Q.Kit("rubble")
    for x, y, rr, n in ((15, -14, 4, 9), (-17, 22, 3, 7), (-20, -6, 3, 8), (-31, 12, 5, 10), (30, 40, 4, 8), (-34, 38, 6, 12)):
        Q.rubble(b, x, y, rr, n, st, rng)
    b.build()
    Q.solo("camp", lambda k: [Q.crate(k, 47.5, 3, wood, yaw=12), Q.crate(k, 47.6, 6, wood, s=1.8, yaw=-25), Q.barrel(k, 48, -1, wood, Q.paint("rust", "plaster"))])
    d = Q.Kit("dunes")
    Q.floor(d, -95, -90, 95, 110, sand, z=-0.03, e=(Q.SEAM,) * 4)
    Q.dunes(d, rng, sand, r0=84.0, cy=10.0)
    d.build(shadows=False)
    Q.sky_crack(-22, -190, 78, 80, rng, width=14, tilt=-20)
