"""Utilities for positioning and tiling animated bat clips.

This module defines small data structures to describe positions inside a
conceptual grid of tiles, a `Bat` that knows how to move between positions,
and a helper to replicate a set of center bats across neighboring tiles to
form a seamless tiling animation.

Notes
-----
- A tile is addressed by integer coordinates `(xtile, ytile)`.
- Within a tile, a `Slot` expresses a local position in normalized coordinates
  in the range [0, 1] for both x and y.
- `Bat.base_clip` must be set by the caller to a `moviepy` clip before calling
  `to_videoclip` or `tile_bats_in_clip`.
"""

import moviepy.editor as mpe
from typing import Tuple
from dataclasses import dataclass
import numpy as np


@dataclass
class Slot:
    """A normalized position within a single tile.

    Attributes
    ----------
    x : float
        Horizontal position in the tile, normalized to [0, 1].
    y : float
        Vertical position in the tile, normalized to [0, 1].
    """

    x: float
    y: float


@dataclass
class Position:
    """An absolute position given by a tile index and an in-tile slot.

    Attributes
    ----------
    tile : Tuple[int, int]
        Integer tile indices `(xtile, ytile)`.
    slot : Slot
        Normalized position inside the tile.
    """

    tile: Tuple[int, int]
    slot: Slot

    def to_xy(self):
        """Convert to continuous coordinates in tile-space.

        Returns
        -------
        Tuple[float, float]
            Continuous `(x, y)` where the integer part indicates the tile and
            the fractional part indicates the in-tile slot.
        """
        xt, yt = self.tile
        xs, ys = self.slot.x, self.slot.y
        return xt + xs, yt + ys


@dataclass
class Bat:
    """A moving bat defined by start/end positions and an optional time shift.

    The bat interpolates linearly from `start` to `end` over the clip duration
    and can apply a small circular "swirl" offset for a more organic motion.

    Attributes
    ----------
    start : Position
        Start position in tile-space.
    end : Position
        End position in tile-space.
    time_shift : float
        Optional time offset (in seconds) applied to the source `base_clip`.

    Notes
    -----
    The attribute `base_clip` is expected to be present and set externally to
    a `moviepy` clip (e.g., a masked GIF). This is intentionally not part of
    the dataclass fields to avoid serialization of heavy objects.
    """

    start: Position
    end: Position
    time_shift: float = 0

    def get_position(self, t, clip_duration):
        """Compute the interpolated position at time `t`.

        Parameters
        ----------
        t : float
            Current time in seconds.
        clip_duration : float
            Total duration of the composed clip in seconds.

        Returns
        -------
        Tuple[float, float]
            Continuous `(x, y)` in tile-space before applying the swirl.
        """
        t = t / clip_duration
        xs, ys = self.start.to_xy()
        xe, ye = self.end.to_xy()
        return (t * xe + (1 - t) * xs, t * ye + (1 - t) * ys)

    def get_swirl(self, t, clip_duration):
        """Compute a small periodic offset to make the motion livelier.

        Parameters
        ----------
        t : float
            Current time in seconds.
        clip_duration : float
            Total duration of the composed clip in seconds.

        Returns
        -------
        Tuple[float, float]
            `(dx, dy)` offsets to be added to the base position.
        """
        t = t / clip_duration
        x, y = self.get_position(t, clip_duration)
        xs = 0.2 * np.cos(2 * np.pi * t + np.pi / 2)
        ys = 0.2 * np.sin(2 * np.pi * t)
        return xs, ys

    def to_videoclip(self, tile_width, tile_height, clip_duration):
        """Render this bat as a positioned `moviepy` clip.

        Parameters
        ----------
        tile_width : int
            Width of a single tile in pixels.
        tile_height : int
            Height of a single tile in pixels.
        clip_duration : float
            Target duration of the output clip in seconds.

        Returns
        -------
        moviepy.editor.VideoClip
            A clip whose position is animated according to this bat.

        Notes
        -----
        Requires `self.base_clip` to be set to the source clip.
        """
        if self.time_shift:
            clip = self.base_clip.fl_time(
                lambda t: (t + self.time_shift) % self.base_clip.duration,
                apply_to="mask",
            )
            clip.duration = self.base_clip.duration
        else:
            clip = self.base_clip

        def position(t):
            x, y = self.get_position(t, clip_duration)
            xs, ys = self.get_swirl(t, clip_duration)
            return (
                (x + xs) * tile_width - clip.w / 2,
                (y + ys) * tile_height - clip.h / 2,
            )

        return clip.speedx(self.base_clip.duration / clip_duration).set_position(
            position
        )

    def tile_shifted(self, x_shift, y_shift):
        """Return a copy of this bat shifted by whole tiles.

        Parameters
        ----------
        x_shift : int
            Horizontal tile shift.
        y_shift : int
            Vertical tile shift.

        Returns
        -------
        Bat
            A new bat with its start and end tiles shifted accordingly.
        """
        xts, yts = self.start.tile
        xte, yte = self.end.tile
        return Bat(
            start=Position((xts + x_shift, yts + y_shift), self.start.slot),
            end=Position((xte + x_shift, yte + y_shift), self.end.slot),
            time_shift=self.time_shift,
        )


def tile_bats_in_clip(center_bats, radius=1, clip_duration=1):
    """Replicate given bats over a square neighborhood of tiles.

    Parameters
    ----------
    center_bats : list[Bat]
        Bats defined relative to the central tile (0, 0).
    radius : int, optional
        Replication radius in tiles; 1 replicates to a 3x3 grid, by default 1.
    clip_duration : float, optional
        Target duration for the output composite, by default 1.

    Returns
    -------
    moviepy.editor.CompositeVideoClip
        A composite clip containing all replicated bats sized to one tile.
    """
    tiled_bats = [
        bat.tile_shifted(x_shift, y_shift)
        for bat in center_bats
        for x_shift in range(-radius, radius + 1)
        for y_shift in range(-radius, radius + 1)
    ]

    tile_width = tile_height = 100
    return mpe.CompositeVideoClip(
        [
            bat.to_videoclip(
                tile_width=tile_width,
                tile_height=tile_height,
                clip_duration=clip_duration,
            )
            for bat in tiled_bats
        ],
        size=(tile_width, tile_height),
        bg_color=(255, 255, 255),
    )
