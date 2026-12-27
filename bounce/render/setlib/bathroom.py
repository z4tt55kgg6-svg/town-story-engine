"""bathroom: a bright family bathroom (saved set; metadata in bathroom.json). Place the "bathtub" prop yourself.

Blue tiles, a mirror over a sink on screen-right, a window, towels and a bath mat. Built for five_minutes.
"""
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway


def build(rng, lk):
    X0, X1, Y0, Y1, H = -12.0, 12.0, -7.0, 10.0, 10.5
    plane("ba_floor", X0 - 30, Y0 - 30, X1 + 30, Y1 + 30, 0.0, mat("ba_floor", "#cfd8dc", 0.4))
    wall, low, grout = mat("ba_wall", "#fdf3dc", 0.8), mat("ba_low", "#58b8d8", 0.3), mat("ba_grout", "#e8f7fc", 0.6)
    trim, sky = mat("ba_trim", "#ffffff", 0.4), emit_mat("ba_window", "#cfeaff", 1.5)

    def wall_group(name, center, size, p, n, extra=None):
        B = Batch(name)
        cx, cy = center
        B.box((cx, cy, 2.6), (size[0], size[1], 5.2), low)
        B.box((cx, cy, 5.2 + (H - 5.2) / 2), (size[0], size[1], H - 5.2), wall)
        if extra:
            extra(B)
        cutaway(B.build(), p, n)

    def back(B):
        for i in range(5):                                                      # tile lines
            B.box((0, Y0 + 0.02, 1.0 + i), (X1 - X0, 0.06, 0.07), grout)
        for i in range(24):
            B.box((X0 + 0.5 + i, Y0 + 0.02, 2.6), (0.07, 0.06, 5.2), grout)
        B.box((0, Y0 + 0.1, 5.25), (X1 - X0, 0.3, 0.25), trim)
        B.box((4.5, Y0 + 0.2, 7.6), (4.0, 0.2, 2.8), trim)                       # window
        B.box((4.5, Y0 + 0.32, 7.6), (3.4, 0.1, 2.2), sky)
        B.box((-6.5, Y0 + 0.2, 6.6), (3.6, 0.2, 3.8), mat("ba_frame", "#d4a017", 0.3))      # mirror + sink
        B.box((-6.5, Y0 + 0.32, 6.6), (3.1, 0.08, 3.3), mat("ba_mirror", "#dbeef5", 0.05))
        B.box((-6.5, Y0 + 1.2, 1.6), (3.6, 2.2, 3.2), mat("ba_cab", "#f8fafc", 0.5))
        B.box((-6.5, Y0 + 1.25, 3.3), (4.0, 2.4, 0.3), trim)
        B.box((-0.8, Y0 + 0.4, 6.3), (2.6, 0.15, 0.15), trim)                    # towel rail
        B.box((-0.8, Y0 + 0.5, 4.9), (1.9, 0.25, 2.8), mat("ba_towel", "#f472b6", 0.95))

    wall_group("ba_back", (0, Y0 - 0.25), (X1 - X0, 0.5), (0, Y0, 0), (0, 1, 0), back)
    wall_group("ba_front", (0, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0))
    wall_group("ba_left", (X0 - 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0))
    wall_group("ba_right", (X1 + 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0))
    M = Batch("ba_mat")
    M.box((0.0, 4.6, 0.06), (6.0, 2.6, 0.12), mat("ba_mat", "#facc15", 0.95))
    M.build()
    C = Batch("ba_ceiling")
    C.box((0, 0, H + 0.2), (X1 - X0 + 60, Y1 - Y0 + 60, 0.4), mat("ba_ceiling", "#f3f4f6", 0.8))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, 0.0, H - 0.4), (8.0, 8.0), 600.0, "#fffaf0", shadow=True, square=True)
    S.point((0, 5.0, 7.0), "#ffffff", 120.0, 1.0)
