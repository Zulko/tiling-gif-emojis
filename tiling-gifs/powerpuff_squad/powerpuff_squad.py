"""Tiled Powerpuff Girls animation using Gizeh and MoviePy.

This script creates an animated tiling effect featuring Powerpuff Girl characters
moving diagonally across a dynamically striped background. The characters are
extracted from a source GIF, masked, and composited over a procedurally-generated
background with animated diagonal stripes.

Overview:
- Source character is cropped, rotated 45°, and masked from the original GIF.
- Multiple instances of the character are positioned in a 7x7 grid pattern.
- Each character moves diagonally with slight sinusoidal wobble.
- Background consists of animated diagonal stripes that translate over time.
- The final composition is rendered as a GIF and optimized with gifsicle.
"""

import os
import subprocess
import sys
from pathlib import Path

import gizeh as gz
import numpy as np
from moviepy import CompositeVideoClip, VideoClip, VideoFileClip
from moviepy.video.fx import Loop

_HERE = Path(__file__).resolve().parent
_FULL_GIF = _HERE / ".temp.gif"
_OPT_GIF = _HERE / "powerpuff_squad.gif"

# Animation parameters
SIZE = 128
CANVAS_SIZE = (128, 128)
BG_COLOR = (220, 230, 255)

# Crop, rotate, and extract the character from source GIF
original = (
    VideoFileClip(_HERE / "powerpuffs.gif")
    .cropped(x1=510, x2=1165, y1=151, y2=500)
    .with_mask()
    .rotated(45, expand=True)
    .with_background_color(color=[255, 255, 255])
)

# Create mask from brightness threshold (non-white areas become visible)
original.image_transform(
    lambda im: np.dstack(3 * [255 * (im.mean(axis=2) < 253)])
).resized(width=160).write_videofile(_HERE / ".temp.puff_mask.avi", codec="png")

# Save the character clip
original.resized(width=160).write_videofile(_HERE / ".temp.puff.avi", codec="png")

# Load the character clip with mask and loop it
puff_clip = VideoFileClip(str(_HERE / ".temp.puff.avi"))
puff_mask = VideoFileClip(str(_HERE / ".temp.puff_mask.avi")).to_mask()
puff = puff_clip.with_mask(puff_mask).with_effects([Loop(n=30)])

duration = puff.duration
T = duration


# Create the animated striped background
def make_frame(t):
    """Generate a frame with animated diagonal stripes."""
    w, h = CANVAS_SIZE
    surface = gz.Surface(w, h)
    W = 128 * np.sqrt(2)
    H = 128 * np.sqrt(2)

    # Time-dependent translation with subtle wobble
    progress = t / T
    translation_x = -W / 2 * (progress - 0.01 * np.cos(2 * np.pi * progress))
    translation_y = -W * 0.01 * np.sin(2 * np.pi * progress)

    # Create alternating vertical stripes
    group = (
        gz.Group(
            [
                gz.rectangle(
                    W / 4,
                    8 * H,
                    fill=(1, 1, 1) if (i % 2) else (0.9, 0.95, 1),
                    stroke_width=1,
                ).translate((W / 8 + W * i / 4, 0))
                for i in range(-9, 9)
            ]
        )
        .translate((translation_x, translation_y))
        .rotate(-np.pi / 4)
    )
    group.draw(surface)
    return surface.get_npimage()


bg = VideoClip(make_frame, duration=duration).with_duration(duration).with_fps(25)

# Create tiled character animations in a 7x7 grid
puffs = [
    puff.with_position(
        lambda t, shift=shift: (
            shift[0] + SIZE * (t / T) + 0.05 * SIZE * np.cos(2 * np.pi * t / T),
            shift[1] - SIZE * (t / T) + 0.05 * SIZE * np.sin(2 * np.pi * t / T),
        )
    ).rotated(lambda t: 3 * np.cos(2 * np.pi * t / T))
    for shift in [(i * SIZE, j * SIZE) for i in range(-3, 4) for j in range(-3, 4)]
]

# Composite all layers together
final_clip = CompositeVideoClip(
    [bg] + puffs, size=CANVAS_SIZE, bg_color=BG_COLOR, use_bgclip=True
)

# Export at reduced size
final_clip.resized(width=64).write_gif(str(_FULL_GIF), fps=25)

# Optimize with gifsicle
os.system(f'gifsicle -i "{_FULL_GIF}" -O -o "{_OPT_GIF}" --colors 32')
# Drop frames evenly until the GIF is under Slack's 128KB emoji limit.
subprocess.run(
    [sys.executable, str(_HERE.parent / "fit_gif_size.py"), str(_OPT_GIF)],
    check=True,
)
