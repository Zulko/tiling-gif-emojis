import gizeh as gz
import moviepy.editor as mpe
import numpy as np

CANVAS_SIZE = W, H = 128, 128
CENTER = CX, CY = (W / 2, H / 2)
D = 1
SQUARE_SIZE = W / 4


def tiled(elements):
    return [
        element.translate([dx, dy])
        for element in elements
        for dx in [-2 * W, -W, 0, W, 2 * W]
        for dy in [-H, 0, H]
    ]


def square_center(tile_xy, pos_xy):
    tx, ty = tile_xy
    x, y = pos_xy
    return np.array(
        [
            W * tx + CX + x * 1.3 * SQUARE_SIZE / 2,
            H * ty + CY + y * 1.3 * SQUARE_SIZE / 2,
        ]
    )


def interpolated_position(t, points):
    for (t1, p1), (t2, p2) in zip(points, points[1:]):
        if t1 <= t < t2:
            coef = (t - t1) / (t2 - t1)
            return p1 * (1 - coef) + p2 * coef
    return points[-1][-1]


def moving_squares(t):
    three_squares = [
        gz.square(SQUARE_SIZE, fill=(0, 0, 0)).translate(ipos)
        for ipos in [
            interpolated_position(
                t,
                [
                    (0, square_center((0, 0), (-1, -1))),
                    (1 / 8, square_center((0, -1), (-1, 1))),
                    (6 / 8, square_center((0, -1), (-1, 1))),
                    (7 / 8, square_center((-1, -1), (1, 1))),
                ],
            ),
            interpolated_position(
                t,
                [
                    (0, square_center((0, 0), (1, -1))),
                    (2 / 8, square_center((0, 0), (1, -1))),
                    (3 / 8, square_center((1, 0), (-1, -1))),
                ],
            ),
            interpolated_position(
                t,
                [
                    (0, square_center((0, 0), (1, 1))),
                    (4 / 8, square_center((0, 0), (1, 1))),
                    (5 / 8, square_center((0, 1), (1, -1))),
                ],
            ),
        ]
    ]
    surface = gz.Surface(W, H, bg_color=(1, 1, 1))
    gz.Group(tiled(three_squares)).translate((-W * t, 0)).draw(surface)
    return surface.get_npimage()


scene = mpe.VideoClip(moving_squares, duration=1).speedx(0.5).set_fps(25)

scene.resize(width=64).speedx(105 / 120).set_fps(25).write_gif("three-squares-full.gif")


play(scene.speedx(105 / 120), tile_order=4, resize_width=32)
