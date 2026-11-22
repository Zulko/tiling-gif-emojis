"""Tiled Zelda-style character animation using MoviePy.

This module creates a looping animation of a Zelda-style character walking and
pushing rocks across an isometric tile pattern. The character and rock are tiled
across neighboring tiles to create seamless wrapping.

Overview:
- Character sprites (walk/push in 4 directions) are loaded from PNG files.
- A trajectory defines the character's path with walk and push actions.
- The rock moves when pushed, stays stationary otherwise.
- All elements are tiled across a 3x3 grid to ensure seamless looping.
- The result is rendered as a GIF and optimized with gifsicle.
"""

import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from moviepy import CompositeVideoClip, ImageClip, ImageSequenceClip
from moviepy.video.fx import Loop

_HERE = Path(__file__).resolve().parent
_FULL_GIF = _HERE / ".temp.gif"
_OPT_GIF = _HERE / "pushing_big_rocks.gif"

W = 64  # Tile width in pixels


def line_move_position(start, end, duration, tile):
    """Calculate position function for linear movement across a tile.

    Creates a lambda function that interpolates position linearly from start
    to end over the given duration, with an offset for the tile position.

    Args:
        start: Starting position as numpy array [x, y] in tile coordinates.
        end: Ending position as numpy array [x, y] in tile coordinates.
        duration: Time in seconds for the movement.
        tile: Tuple (tx, ty) specifying which tile offset to apply.

    Returns:
        Callable[[float], numpy.ndarray]: Function mapping time to pixel position.
    """
    tx, ty = tile
    tile_shift = np.array([W * tx, W * ty])
    return (
        lambda t: (t / duration) * end * W / 4
        + (1 - t / duration) * start * W / 4
        + tile_shift
    )


# Load character sprites for all movement types and directions
zelda_sprites = {
    mv: {
        direction: ImageSequenceClip(
            [str(_HERE / f"tiles/{mv}_{direction}_{i}.png") for i in [1, 2]],
            load_images=True,
            with_mask=True,
            fps=10,
        ).with_effects([Loop(n=1000)])
        for direction in ["up", "down", "left", "right"]
    }
    for mv in ["walk", "push"]
}

# Load static elements
bg = ImageClip(str(_HERE / "color_bg.png"), transparent=False).resized((64, 64))
rock = ImageClip(str(_HERE / "tiles/rock.png"))

# Define the character's trajectory as (action, position) pairs
trajectory = [
    (action, np.array(pos))
    for (action, pos) in [
        ("walk", (0, 2)),
        ("push", (1, 2)),
        ("walk", (1, 1)),
        ("walk", (2, 1)),
        ("walk", (2, -1)),
        ("push", (2, -2)),
        ("walk", (6, -2)),
        ("walk", (6, 0)),
        ("push", (6, 1)),
        ("walk", (5, 1)),
        ("walk", (5, 2)),
        ("walk", (3, 2)),
        ("push", (2, 2)),
        ("walk", (2, 6)),
    ]
]

# Initialize animation state
time = 0
rock_position = np.array([1, 2])
position = np.array([-2, 2])
all_clips = []

# Build clips for each movement in the trajectory
for action, target in trajectory:
    arrow = target - position
    normalized_arrow = tuple(arrow / sum(abs(arrow)))
    direction = {(-1, 0): "left", (1, 0): "right", (0, -1): "up", (0, 1): "down"}[
        tuple(normalized_arrow)
    ]
    distance = sum(abs(arrow))
    duration = 0.5 * distance
    if action == "push":
        duration *= 2

    # Add character clips tiled across a 3x3 grid
    all_clips += [
        zelda_sprites[action][direction]
        .with_start(time)
        .with_duration(duration)
        .with_position(line_move_position(position, target, duration, tile))
        for tile in [(i, j) for i in [-1, 0, 1] for j in [-1, 0, 1]]
    ]

    # Handle rock movement for push actions
    if action == "push":
        rock_target = rock_position + normalized_arrow
        all_clips += [
            rock.with_position(
                line_move_position(rock_position, rock_target, duration, (0, 0))
            )
            .with_start(time)
            .with_duration(duration)
        ]
        rock_position = rock_target
    else:
        # Rock stays stationary during walk actions
        all_clips += [
            rock.with_position(W / 4 * rock_position)
            .with_start(time)
            .with_duration(duration)
        ]

    position = target
    time = time + duration

# Compose the final scene
scene = CompositeVideoClip([bg, *all_clips], use_bgclip=True).with_duration(time)
# Render and optimize the GIF
scene.resized(width=64).with_fps(25).write_gif(str(_FULL_GIF))
os.system(f'gifsicle -i "{_FULL_GIF}" -O2 -o "{_OPT_GIF}" --colors 64')
# Drop frames evenly until the GIF is under Slack's 128KB emoji limit.
subprocess.run(
    [sys.executable, str(_HERE.parent / "fit_gif_size.py"), str(_OPT_GIF)],
    check=True,
)
