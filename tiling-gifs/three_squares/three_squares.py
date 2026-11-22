"""Tiled three-squares animation using Gizeh and MoviePy.

This module reproduces the classic three-squares tiling animation and updates
the implementation to use MoviePy v2-style APIs (with_fps, effects), clearer
structure, and documented helpers. It mirrors the approach used in
`rotating_squares.py` for consistency.

Overview:
- Shapes are created with Gizeh on a `W x H` surface (one tile).
- We generate three moving squares; then we tile them to neighboring tiles.
- A horizontal translation is applied over time to ensure seamless looping.
- The result is rendered as a GIF and optimized with gifsicle.
"""

import os
import subprocess
import sys
from pathlib import Path

import gizeh as gz
import numpy as np
from moviepy import VideoClip
from moviepy.video.fx import MultiplySpeed

_HERE = Path(__file__).resolve().parent
_FULL_GIF = _HERE / ".temp.gif"
_OPT_GIF = _HERE / "three_squares.gif"

CANVAS_SIZE = W, H = 128, 128
CENTER = CX, CY = (W / 2, H / 2)
D = 1
SQUARE_SIZE = W / 4


def tiled(elements):
    """Return a tiling of input elements across neighboring tiles.

    We replicate each element horizontally across five columns
    (x in [-2W, -W, 0, W, 2W]) and vertically across three rows
    (y in [-H, 0, H]). This extra width ensures continuous coverage
    while the scene translates by up to one tile over time.

    Args:
        elements: Iterable of Gizeh drawables positioned for the central tile.

    Returns:
        list: Translated drawables covering the specified neighborhood.
    """
    return [
        element.translate([dx, dy])
        for element in elements
        for dx in [-2 * W, -W, 0, W, 2 * W]
        for dy in [-H, 0, H]
    ]


def square_center(tile_xy, pos_xy):
    """Compute a square center position within a given tile and grid offset.

    The returned position is used to place one of the three moving squares.

    Args:
        tile_xy: Tuple[int, int] tile coordinates (tx, ty).
        pos_xy: Tuple[int, int] positional offset (-1, 0, 1) in each axis.

    Returns:
        numpy.ndarray: The (x, y) pixel coordinates for the square center.
    """
    tx, ty = tile_xy
    x, y = pos_xy
    return np.array(
        [
            W * tx + CX + x * 1.3 * SQUARE_SIZE / 2,
            H * ty + CY + y * 1.3 * SQUARE_SIZE / 2,
        ]
    )


def interpolated_position(t, points):
    """Piecewise-linear interpolation between time-keyed points.

    Args:
        t: Time in seconds (0 <= t <= D), used to interpolate between points.
        points: Sequence of (time, position) pairs where position is a numpy
            array [x, y]. Times must be non-decreasing.

    Returns:
        numpy.ndarray: Interpolated position at time t. If t exceeds the last
            time key, returns the last position.
    """
    for (t1, p1), (t2, p2) in zip(points, points[1:]):
        if t1 <= t < t2:
            coef = (t - t1) / (t2 - t1)
            return p1 * (1 - coef) + p2 * coef
    return points[-1][-1]


def moving_squares_elements(t):
    """Return the time-indexed list of drawables for the three squares.

    The three squares move along piecewise-linear paths defined via
    `interpolated_position`. We then tile those three squares to neighboring
    tiles and apply a horizontal translation proportional to t to maintain
    seamless looping at tile boundaries.

    Args:
        t: Time in seconds (0 <= t <= D).

    Returns:
        list: Gizeh drawables for the frame at time t.
    """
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
    # Apply tiling and a time-based horizontal shift of one tile across [0, 1].
    return [elem.translate((-W * t, 0)) for elem in tiled(three_squares)]


def clip_from_elements(elements_generator, bg=(1, 1, 1)):
    """Create a MoviePy clip from a time-indexed element generator.

    The callable should accept time ``t`` (0 <= t <= D) and return an iterable
    of Gizeh drawables. We draw them onto a `W x H` surface and yield frames.

    Args:
        elements_generator: Callable[[float], Iterable[gz.Drawable]] yielding
            drawables to render for a given time t.
        bg: RGB triple in [0, 1] specifying the background color.

    Returns:
        moviepy.VideoClip: A clip of duration D at 25 fps (before any effects).
    """

    def make_frame(t):
        surface = gz.Surface(W, H, bg_color=bg)
        for element in elements_generator(t):
            element.draw(surface)
        return surface.get_npimage()

    return VideoClip(make_frame, duration=D).with_duration(D).with_fps(25)


scene = clip_from_elements(moving_squares_elements).with_effects([MultiplySpeed(0.5)])
resized_scene = scene.resized(width=64).with_effects([MultiplySpeed(105 / 120)])
resized_scene.with_fps(24).write_gif(str(_FULL_GIF))
os.system(f'gifsicle -i "{_FULL_GIF}" -O2 -o "{_OPT_GIF}" --colors 8')
# Drop frames evenly until the GIF is under Slack's 128KB emoji limit.
subprocess.run(
    [sys.executable, str(_HERE.parent / "fit_gif_size.py"), str(_OPT_GIF)],
    check=True,
)
