"""Q*bert-inspired isometric staircase pattern using Gizeh and MoviePy.

This module creates a tiled animation of an isometric staircase pattern
reminiscent of the classic Q*bert video game. Each stair step is composed
of three parts (two side rectangles and a top diamond) that bob up and down
with phase-shifted sine waves to create a wave-like effect across the pattern.

Overview:
- Creates isometric 3D-looking stair steps using basic shapes
- Applies time-varying vertical oscillations with different phases
- Tiles the pattern across a grid to create seamless looping
- Renders as an optimized GIF using MoviePy 2.0 API

Constants:
- CANVAS_SIZE (W, H): size of one tile in pixels (128x128)
- D: clip duration in seconds for the base animation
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
_OPT_GIF = _HERE / "qbert_pattern.gif"

CANVAS_SIZE = W, H = 128, 128
D = 1


def stair_step(xc, yc, t):
    """Create a single isometric stair step at the given grid position.

    Each stair consists of three parts positioned to create an isometric
    perspective: two vertical rectangular sides (left and right) and a
    diamond-shaped top face. The entire group oscillates vertically based
    on a sine wave parametrized by time ``t``.

    Args:
        xc: Horizontal grid coordinate (integer or float) for isometric placement.
        yc: Vertical grid coordinate (integer or float) for isometric placement.
        t: Time in seconds, used to compute vertical oscillation phase.

    Returns:
        gz.Group: A Gizeh Group containing the three shapes that form the
            stair step, translated to the appropriate position in isometric
            space with vertical offset.
    """
    # Vertical oscillation: -H/10 * sin(2πt) creates smooth up-down motion
    y_shift = -H / 10 * np.sin(2 * np.pi * t)

    # Common stroke styling for all three components
    stroke = dict(stroke=(0, 0, 0), stroke_width=3)

    # Three parts of the stair: right side, left side, and top diamond
    return gz.Group(
        [
            # Right side rectangle (lighter pink)
            gz.rectangle(lx=W / 4, ly=2 * H, fill=(1, 0.25, 1), **stroke).translate(
                (W / 2 + W / 8, H + H / 2)
            ),
            # Left side rectangle (medium pink)
            gz.rectangle(lx=W / 4, ly=2 * H, fill=(1, 0.5, 1), **stroke).translate(
                (W / 2 - W / 8, H + H / 2)
            ),
            # Top diamond (light pink) - created by rotating and scaling a square
            gz.square(l=W / (2 * np.sqrt(2)), fill=(1, 0.75, 1), **stroke)
            .rotate(np.pi / 4)
            .scale(1, 1 / np.sqrt(2))
            .translate((W / 2, H / 2)),
        ]
    ).translate((xc * W / 2 - yc * W / 4, yc * H / 2 + y_shift))


def make_frame(t):
    """Generate a single frame of the Q*bert pattern animation at time t.

    Creates a white surface and draws multiple stair steps at various grid
    positions. Each step oscillates with a phase offset relative to ``t`` to
    create a cascading wave effect across the isometric grid.

    Args:
        t: Time in seconds (0 <= t <= D).

    Returns:
        numpy.ndarray: RGB image array of shape (H, W, 3) representing the frame.
    """
    surface = gz.Surface(W, H, bg_color=(1, 1, 1))

    # Draw stairs at specific grid positions with varying time offsets
    # Static stairs (t=0) form the background layer
    # Animated stairs have phase offsets (t - 1/4, t - 1/2, t - 3/4, etc.)
    for element in [
        stair_step(-1, -2, 0),
        stair_step(-2, -2, 0),
        stair_step(0, -2, 0),
        stair_step(-1, -1, t - 1 / 4),
        stair_step(0, -1, t - 3 / 4),
        stair_step(-1, 0, t),
        stair_step(0, 0, t - 1 / 2),
        stair_step(1, 0, t),
        stair_step(0, 1, t - 1 / 4),
        stair_step(1, 1, t - 3 / 4),
    ]:
        element.draw(surface)
    return surface.get_npimage()


# Create the base animation clip with duration D at 25 fps
scene = VideoClip(make_frame, duration=D).with_duration(D).with_fps(25)

# Apply speed adjustment and resize, then render to GIF
resized_scene = scene.resized(width=64).with_effects([MultiplySpeed(105 / 240)])
resized_scene.with_fps(24).write_gif(str(_FULL_GIF))

# Optimize the GIF using gifsicle (reduces file size and color palette)
os.system(f'gifsicle -i "{_FULL_GIF}" -O2 -o "{_OPT_GIF}" --colors 8')
# Drop frames evenly until the GIF is under Slack's 128KB emoji limit.
subprocess.run(
    [sys.executable, str(_HERE.parent / "fit_gif_size.py"), str(_OPT_GIF)],
    check=True,
)
