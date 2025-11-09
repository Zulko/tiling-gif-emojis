"""
Tiling animated bat clips.

This script tiles a set of animated bat clips to create a seamless looping
animation.
"""

import os

import moviepy.editor as mpe
from bats_positioning import Bat, Position, Slot, tile_bats_in_clip

# BAT POSITIONS

top_left = Slot(0, 0)
top_right = Slot(1, 0)
bottom_left = Slot(0, 1)
bottom_right = Slot(1, 1)
center = Slot(0.5, 0.5)

bat_clip = (
    mpe.VideoFileClip("flying_bat.gif")
    .fx(mpe.vfx.mask_color, color=(255, 255, 255))
    .resize(width=90)
)

# THE ANIMATION IS THE CONCATENATION OF THREE CLIPS


composite_clip_1 = tile_bats_in_clip(
    [
        Bat(Position((0, 0), top_left), Position((0, 0), bottom_left)),
        Bat(Position((0, 0), bottom_left), Position((0, 1), bottom_left)),
        Bat(Position((0, 0), top_right), Position((0, 0), bottom_right)),
        Bat(Position((0, 0), bottom_right), Position((0, 1), bottom_right)),
        Bat(
            Position((0, 0), center),
            Position((0, 0), center),
            time_shift=bat_clip.duration / 2,
        ),
    ],
    radius=1,
    clip_duration=2,
)

composite_clip_2 = tile_bats_in_clip(
    [
        Bat(Position((0, 0), top_left), Position((1, 1), top_left)),
        Bat(Position((0, 0), bottom_left), Position((1, 1), bottom_left)),
        Bat(Position((0, 0), top_right), Position((1, 1), top_right)),
        Bat(Position((0, 0), bottom_right), Position((1, 1), bottom_right)),
        Bat(
            Position((0, 0), center),
            Position((0, 0), center),
            time_shift=bat_clip.duration / 2,
        ),
    ],
    radius=1,
    clip_duration=2,
)

composite_clip_3 = tile_bats_in_clip(
    [
        Bat(*(2 * [Position((0, 0), pos)]))
        for pos in [top_left, top_right, bottom_left, bottom_right]
    ]
    + [
        Bat(
            Position((0, 0), center),
            Position((2, 0), center),
            time_shift=bat_clip.duration / 2,
        ),
    ],
    radius=2,
    clip_duration=2,
)

# WRITE THE GIF
final_clip = mpe.concatenate([composite_clip_1, composite_clip_2, composite_clip_3])
final_clip.write_gif("bats.gif")
os.system("gifsicle -i bats.gif -O2 -o bats.gif")
