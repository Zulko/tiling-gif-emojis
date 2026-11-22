"""Animated tiled squares using Gizeh and MoviePy.

This module generates a sequence of square-based tiling animations by
composing small element generator functions into MoviePy clips.

Constants:
- CANVAS_SIZE (W, H): size of one tile in pixels.
- CENTER: geometric center used for rotations/scales.
- D: clip duration in seconds (also the time domain for t in [0, D]).

Run this module as a script to render 'test-full.gif' and a reduced
'test.gif' optimized with gifsicle.
"""

import os
import subprocess
import sys
from pathlib import Path

import gizeh as gz
import numpy as np
from moviepy import VideoClip, concatenate_videoclips
from moviepy.video.fx import MultiplySpeed

_HERE = Path(__file__).resolve().parent
_FULL_GIF = _HERE / ".temp.gif"
_OPT_GIF = _HERE / "rotating_squares.gif"

CANVAS_SIZE = W, H = 128, 128
CENTER = (W / 2, H / 2)
D = 1


def tiled(elements):
    """Return a 3x3 tiling of the given elements across neighboring tiles.

    Each input element is replicated and translated by offsets in
    [-W, 0, W] x [-H, 0, H], producing nine copies spanning the central
    tile and its immediate neighbors.

    Args:
        elements: Iterable of Gizeh drawables positioned for the central tile.

    Returns:
        list: Translated drawables covering the 3x3 grid of tiles.
    """
    return [
        element.translate([dx, dy])
        for element in elements
        for dx in [-W, 0, W]
        for dy in [-H, 0, H]
    ]


def clip_from_elements(elements_generator, bg=(1, 1, 1)):
    """Create a MoviePy clip from a time-indexed element generator.

    The provided callable is expected to accept a time ``t`` in seconds
    (0 <= t <= D) and return an iterable of Gizeh drawables to be drawn on
    a ``W x H`` surface. The resulting clip has duration ``D`` and 25 fps.

    Args:
        elements_generator: Callable[[float], Iterable[gz.Drawable]] that
            yields drawables for the given time ``t``.
        bg: RGB triple in [0, 1] for the background color.

    Returns:
        moviepy.VideoClip: A video clip rendering the supplied elements.
    """

    def make_frame(t):
        surface = gz.Surface(W, H, bg_color=bg)
        for element in elements_generator(t):  # min(1, (2*t/D))
            element.draw(surface)
        return surface.get_npimage()

    return VideoClip(make_frame, duration=D).with_duration(D).with_fps(25)


def reducing_square(t):
    """Create a shrinking square-like polyline parametrized by ``t``.

    The geometry linearly contracts with ``t`` (assumed normalized in [0, 1]),
    and is drawn as a closed polyline with stroke and fill suitable for tiling
    compositions.

    Args:
        t: Normalized time in [0, 1]. With ``D = 1``, this equals seconds.

    Returns:
        gz.Drawable: A Gizeh polyline representing the current square.
    """
    return gz.polyline(
        [
            (t * W / 2, 0),
            (W, H / 2 * t),
            (W * (1 - t / 2), H),
            (0, H * (1 - t / 2)),
            (W * t / 2, 0),
        ],
        close_path=True,
        stroke_width=8,
        stroke=(0, 0, 0),
        fill=(1, 1, 1),
    )


def reducing_square_2_tiled(t):
    """Return the rotated/scaled square tiled at the four quadrant centers.

    The base shape is the current ``reducing_square(t)`` rotated by 45 degrees
    and uniformly scaled so that copies at the four half-tile offsets meet
    perfectly.

    Args:
        t: Normalized time in [0, 1].

    Returns:
        list: Central drawable plus four translated copies at (+/-W/2, +/-H/2).
    """
    square = (
        reducing_square(t)
        .rotate(np.pi / 4, center=CENTER)
        .scale(1 / np.sqrt(2), center=CENTER)
    )
    return [square] + [
        square.translate((dx, dy)) for dx in [-W / 2, W / 2] for dy in [-H / 2, H / 2]
    ]


def reducing_square_3_tiled(t):
    """Return a 3x3 grid of half-sized squares centered on each sub-tile.

    Args:
        t: Normalized time in [0, 1].

    Returns:
        list: Nine translated copies spaced by (W/2, H/2).
    """
    square = reducing_square(t).scale(1 / 2, center=CENTER)
    return [
        square.translate((x * W / 2, y * H / 2)) for x in [-1, 0, 1] for y in [-1, 0, 1]
    ]


def reducing_square_4_tiled(t):
    """Return a checkerboard of quarter-sized, -45° rotated squares.

    Squares are spaced every quarter tile; only positions with odd
    Manhattan parity are kept to form a checker pattern.

    Args:
        t: Normalized time in [0, 1].

    Returns:
        list: Translated copies laid out in a checkerboard.
    """
    square = (
        reducing_square(t)
        .rotate(-np.pi / 4, center=CENTER)
        .scale(1 / (2 * np.sqrt(2)), center=CENTER)
    )
    return [
        square.translate((dx * W / 4, dy * H / 4 - H / 4))
        for dx in range(-4, 5)
        for dy in range(-4, 5)
        if (abs(dx) + abs(dy)) % 2
    ]


def inverted_reducing_square_4_tiled(t):
    """Animate the checkerboard pattern moving diagonally while expanding.

    Uses ``reducing_square(1 - t)`` and translates each element by a
    time-dependent quarter-tile offset to create motion consistent with
    seamless tiling.

    Args:
        t: Normalized time in [0, 1].

    Returns:
        list: Tiled, time-shifted drawables over the 3x3 neighborhood.
    """
    square = (
        reducing_square(1 - t)
        .rotate(-np.pi / 4, center=CENTER)
        .scale(1 / (2 * np.sqrt(2)), center=CENTER)
    )
    return tiled(
        [
            square.translate((dx * W / 4 + W * t / 4, dy * H / 4 + H / 4 - H * t / 4))
            for dx in range(-4, 5)
            for dy in range(-4, 5)
            if (abs(dx) + abs(dy)) % 2
        ]
    )


def inverted_reducing_square_3_tiled(t):
    """Animate the 3x3 half-sized grid moving along the main diagonal.

    Args:
        t: Normalized time in [0, 1].

    Returns:
        list: Tiled, time-shifted drawables suitable for seamless looping.
    """
    square = reducing_square(1 - t).scale(1 / 2, center=CENTER)
    return tiled(
        [
            square.translate((x * W / 2 + W / 2 * t, y * H / 2 + H / 2 * t))
            for x in [-1, 0, 1]
            for y in [-1, 0, 1]
        ]
    )


def inverted_reducing_square_2_tiled(t):
    """Animate the 4-corner layout moving with a half-tile diagonal shift.

    Args:
        t: Normalized time in [0, 1].

    Returns:
        list: Tiled, time-shifted drawables for the four-quadrant pattern.
    """
    square = (
        reducing_square(1 - t)
        .rotate(np.pi / 4, center=CENTER)
        .scale(1 / np.sqrt(2), center=CENTER)
    )
    return tiled(
        [square.translate((-W * t, H * t))]
        + [
            square.translate((dx - W * t, dy + H * t))
            for dx in [-W / 2, W / 2]
            for dy in [-H / 2, H / 2]
        ]
    )


def inverted_reducing_square(t):
    """Translate the base shrinking square by a full-tile diagonal offset.

    This helper is a minimal example showing how to keep motion seamless
    across periodic tile boundaries by coupling shape evolution with a
    matching spatial shift.

    Args:
        t: Normalized time in [0, 1].

    Returns:
        list: Single drawable replicated to neighboring tiles via ``tiled``.
    """
    return tiled([reducing_square(1 - t).translate((-W * t, -H * t))])


scene = concatenate_videoclips(
    [
        clip_from_elements(lambda t: [reducing_square(t)]),
        clip_from_elements(reducing_square_2_tiled),
        clip_from_elements(reducing_square_3_tiled),
        clip_from_elements(reducing_square_4_tiled),
        clip_from_elements(inverted_reducing_square_4_tiled),
        clip_from_elements(inverted_reducing_square_3_tiled),
        clip_from_elements(inverted_reducing_square_2_tiled),
        clip_from_elements(inverted_reducing_square),
    ]
)

resized_scene = scene.resized(width=64).with_effects([MultiplySpeed(105 / 120)])

resized_scene.with_fps(24).write_gif(str(_FULL_GIF))
os.system(f'gifsicle -i "{_FULL_GIF}" -O2 -o "{_OPT_GIF}" --colors 8')
# Drop frames evenly until the GIF is under Slack's 128KB emoji limit.
subprocess.run(
    [sys.executable, str(_HERE.parent / "fit_gif_size.py"), str(_OPT_GIF)],
    check=True,
)
