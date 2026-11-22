"""Tiled Slack-style logo animation using Gizeh and MoviePy.

This module creates an animation inspired by the Slack logo's rotating
four-color L-shaped elements. Each L-shape rotates and translates in a
coordinated pattern, with colors cycling through four distinct scenes.

Overview:
- Four L-shaped elements (blue, green, yellow, red) are arranged at 90° intervals.
- Each scene shows the L-shapes rotating and translating smoothly.
- The elements are tiled to neighboring tiles to ensure seamless looping.
- The result is rendered as a GIF and optimized with gifsicle.

Constants:
- CANVAS_SIZE (W, H): size of one tile in pixels (128x128).
- CENTER: geometric center used for rotations.
- D: clip duration in seconds for one scene.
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
_OPT_GIF = _HERE / "slacks.gif"

CANVAS_SIZE = W, H = 128, 128
CENTER = (W / 2, H / 2)
D = 1

# Initial position for the top-left L-shape before transformations
initial_position = [0.8 * W / 4 - W / 128, 0.8 * H / 4]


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


def L_shape(color):
    """Create an L-shaped element resembling one quarter of the Slack logo.

    The L-shape is composed of circles and rectangles arranged in a specific
    pattern. Each shape is filled with one of four signature Slack colors.

    Args:
        color: String color name, one of "blue", "red", "green", "yellow".

    Returns:
        gz.Group: A Gizeh Group drawable representing the L-shape.
    """
    r = W * 0.25 * 0.75 * 0.5 * 0.8
    color_rgb = {
        "blue": np.array([54, 197, 240]) / 255,
        "red": np.array([224, 30, 90]) / 255,
        "green": np.array([46, 182, 125]) / 255,
        "yellow": np.array([236, 178, 46]) / 255,
    }[color]
    params = {"fill": color_rgb}

    # Create the L-shape from two parts: a short arm and a long arm
    return gz.Group(
        [
            # Short arm (top-right): circle + square
            gz.Group(
                [
                    gz.circle(r, **params),
                    gz.square(r, **params).translate((r / 2, r / 2)),
                ]
            ).translate((3 * r, r / 4)),
            # Long arm (bottom): three circles connected by a rectangle
            gz.Group(
                [
                    gz.circle(r, **params).translate((r / 2, 0)),
                    gz.rectangle(3 * r, 2 * r, **params).translate(
                        (1.5 * r + r / 2, 0)
                    ),
                    gz.circle(r, **params).translate((3 * r, 0)),
                ]
            ).translate((-0.1 * r, 2.6 * r)),
        ]
    ).translate(initial_position)


def cycle(some_list, i):
    """Cycle a list by rotating elements to the right by i positions.

    Args:
        l: Input list to cycle.
        i: Number of positions to rotate (positive = rotate right).

    Returns:
        list: Cycled list with last i elements moved to the front.
    """
    return some_list[-i:] + some_list[:-i]


def top_left_L(t, color):
    """Animate the top-left L-shape with rotation and translation.

    The L-shape rotates 90° around its initial position and translates
    horizontally while bobbing up and down in a sinusoidal pattern.

    Args:
        t: Time in seconds (0 <= t <= D), will be scaled to [0, 1].
        color: String color name for the L-shape.

    Returns:
        gz.Group: The animated L-shape drawable at time t.
    """
    t = min(2 * t, 1)  # Scale time to [0, 1]
    return (
        L_shape(color)
        .rotate(np.pi / 2 * t, initial_position)
        .translate([-2 * initial_position[0] * t, -12 * np.sin(t * np.pi)])
    )


def exchange_scene(L_colors):
    """Create a scene with four L-shapes arranged at 90° intervals.

    Each L-shape is positioned at one of four rotational positions
    (0°, 90°, 180°, 270°) around the center, creating a pinwheel pattern.

    Args:
        L_colors: List of four color names defining the L-shape colors
            in counter-clockwise order starting from top-left.

    Returns:
        moviepy.VideoClip: A clip showing the animated pinwheel pattern.
    """

    def scene_function(t):
        return tiled(
            [
                top_left_L(t, color).rotate(np.pi / 2 * color_number, CENTER)
                for color_number, color in enumerate(L_colors)
            ]
        )

    return clip_from_elements(scene_function)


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
        for element in elements_generator(t):
            element.draw(surface)
        return surface.get_npimage()

    return VideoClip(make_frame, duration=D).with_duration(D).with_fps(25)


# Generate four scenes with cycled color arrangements
initial_colors = ["blue", "green", "yellow", "red"]
all_scenes = concatenate_videoclips(
    [
        exchange_scene(L_colors)
        for L_colors in [cycle(initial_colors, i) for i in range(4)]
    ]
)

# Apply speed adjustment, resize to 64px width, and export as GIF
resized_scene = all_scenes.resized(width=64).with_effects([MultiplySpeed(105 / 240)])
resized_scene.with_fps(25).write_gif(str(_FULL_GIF))
os.system(f'gifsicle -i "{_FULL_GIF}" -O2 -o "{_OPT_GIF}" --colors 128')
# Drop frames evenly until the GIF is under Slack's 128KB emoji limit.
subprocess.run(
    [sys.executable, str(_HERE.parent / "fit_gif_size.py"), str(_OPT_GIF)],
    check=True,
)
