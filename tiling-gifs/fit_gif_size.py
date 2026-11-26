"""Shrink a GIF under Slack's emoji size limit by lowering its frame rate.

We target 124,000 bytes to leave room below Slack's 128KB limit. The GIFs are already
64x64. When one is still too big, this script keeps fewer frames, spaced
evenly across the loop, and shows each kept frame for a little longer.
The loop takes the same amount of time; the motion is just sampled less
often. Frames are removed one at a time until the file fits, so we never
drop more than we have to.

Run it on a finished GIF:

    python tiling-gifs/fit_gif_size.py tiling-gifs/slacks/slacks.gif
"""

import re
import subprocess
import sys
import tempfile
from pathlib import Path

# Use decimal kilobytes for a conservative target below Slack's limit.
SLACK_EMOJI_MAX_BYTES = 124_000


def even_frame_indexes(frame_count, keep_count):
    """Pick ``keep_count`` frame indexes spread evenly across the animation.

    The first and last frames are always kept, and the gaps between chosen
    frames differ by at most one frame. That way the slowdown is smooth,
    instead of a clump of frames disappearing in one spot.

    Args:
        frame_count: How many frames the GIF has now.
        keep_count: How many of those frames to keep. Must be at least 1
            and at most ``frame_count``.

    Returns:
        list[int]: Indexes into the original GIF, in order, with no repeats.
    """
    if keep_count < 1 or keep_count > frame_count:
        raise ValueError(
            f"keep_count must be between 1 and {frame_count}, got {keep_count}"
        )
    if keep_count == frame_count:
        return list(range(frame_count))
    if keep_count == 1:
        return [0]

    # Round each evenly spaced position to the nearest frame. The step
    # between positions is greater than one frame, so rounding cannot
    # land on the same frame twice.
    denom = keep_count - 1
    return [(i * (frame_count - 1) + denom // 2) // denom for i in range(keep_count)]


def delays_for_kept_frames(delays_cs, indexes):
    """Give each kept frame the time of the frames it replaces.

    GIF delays are stored in centiseconds (1/100 of a second). A kept
    frame is shown from its original time until the next kept frame, so
    the delays still add up to the original loop length.

    Args:
        delays_cs: Delay of every original frame, in centiseconds.
        indexes: Frames we are keeping, in increasing order.

    Returns:
        list[int]: One delay per kept frame, in centiseconds.
    """
    boundaries = list(indexes) + [len(delays_cs)]
    return [sum(delays_cs[start:end]) for start, end in zip(boundaries, boundaries[1:])]


def _read_gif_timing(gif_path):
    """Read each frame's delay and the size of the global color table.

    Args:
        gif_path: GIF to inspect with ``gifsicle -I``.

    Returns:
        tuple: ``(delays_cs, color_count)``. ``color_count`` is ``None``
        when the file has no global color table.
    """
    info = subprocess.check_output(["gifsicle", "-I", str(gif_path)], text=True)
    # gifsicle prints delays like "delay 0.04s". Read the first two
    # decimal digits as centiseconds so 0.04 does not become 3.999999.
    delays_cs = []
    for match in re.findall(r"delay ([0-9.]+)s", info):
        whole, dot, frac = match.partition(".")
        frac = (frac + "00")[:2]
        delays_cs.append(int(whole or "0") * 100 + int(frac or "0"))
    if not delays_cs:
        raise RuntimeError(f"Could not read any frames from {gif_path}")

    color_match = re.search(r"global color table \[(\d+)\]", info)
    colors = int(color_match.group(1)) if color_match else None
    return delays_cs, colors


def _write_thinned_gif(unoptimized_gif, indexes, delays_cs, colors, dest):
    """Write a new GIF containing only the chosen frames.

    The source must be unoptimized, meaning every frame is a full picture.
    The published GIFs store only the pixels that changed, so deleting a
    frame from those files would leave holes. ``gifsicle -O2`` then packs
    the smaller animation the same way the generators do.

    Args:
        unoptimized_gif: Full-frame copy of the original GIF.
        indexes: Frames to keep.
        delays_cs: How long each kept frame stays on screen.
        colors: Palette size to keep. ``None`` leaves the palette alone.
        dest: Where to write the new GIF.
    """
    # `-d` sets the delay of the next frame selection, in centiseconds.
    command = ["gifsicle", str(unoptimized_gif)]
    for index, delay in zip(indexes, delays_cs):
        command += ["-d", str(delay), f"#{index}"]
    command.append("-O2")
    if colors is not None:
        command += ["--colors", str(colors)]
    command += ["-o", str(dest)]

    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        message = result.stderr.strip() or "gifsicle failed while thinning the GIF"
        raise RuntimeError(message)


def fit_gif_under_limit(gif_path, max_bytes=SLACK_EMOJI_MAX_BYTES):
    """Lower this GIF's frame rate until the file is at or under ``max_bytes``.

    Already-small files are left untouched. Otherwise we try keeping every
    frame but one, then every frame but two, and so on, and stop at the
    first version that fits. That is the smallest change that gets under
    the limit.

    Args:
        gif_path: GIF to rewrite in place.
        max_bytes: Largest allowed file size. Defaults to 124,000 bytes.

    Returns:
        tuple: ``(frame_count, size_in_bytes)`` of the GIF after the fit.

    Raises:
        RuntimeError: If a single frame is still bigger than ``max_bytes``.
    """
    gif_path = Path(gif_path)
    original_size = gif_path.stat().st_size
    delays_cs, colors = _read_gif_timing(gif_path)
    frame_count = len(delays_cs)
    if original_size <= max_bytes:
        return frame_count, original_size

    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_dir = Path(tmp_dir)
        # Expand delta-encoded frames into full pictures before choosing
        # which ones to keep.
        unoptimized = tmp_dir / "unoptimized.gif"
        subprocess.run(
            ["gifsicle", "-U", str(gif_path), "-o", str(unoptimized)],
            check=True,
            capture_output=True,
            text=True,
        )
        candidate = tmp_dir / "candidate.gif"
        chosen_size = None
        chosen_frames = None
        for keep_count in range(frame_count - 1, 0, -1):
            indexes = even_frame_indexes(frame_count, keep_count)
            kept_delays = delays_for_kept_frames(delays_cs, indexes)
            _write_thinned_gif(unoptimized, indexes, kept_delays, colors, candidate)
            size = candidate.stat().st_size
            if size <= max_bytes:
                gif_path.write_bytes(candidate.read_bytes())
                chosen_size = size
                chosen_frames = keep_count
                break

    if chosen_size is None:
        raise RuntimeError(
            f"{gif_path.name} is still over {max_bytes} bytes with only one frame"
        )
    return chosen_frames, chosen_size


def main(argv):
    """Fit each GIF path given on the command line and print the result.

    Args:
        argv: ``sys.argv`` style list. ``argv[1:]`` are GIF paths.

    Returns:
        int: Process exit code. ``0`` when every GIF fits, ``2`` when the
        command was used wrong.
    """
    if len(argv) < 2:
        print(f"Usage: {argv[0]} GIF [GIF ...]", file=sys.stderr)
        return 2

    for raw_path in argv[1:]:
        gif_path = Path(raw_path)
        before_size = gif_path.stat().st_size
        before_frames = len(_read_gif_timing(gif_path)[0])
        frames, size = fit_gif_under_limit(gif_path)
        if size == before_size and frames == before_frames:
            print(
                f"{gif_path}: {frames} frames, {size} bytes "
                f"(under {SLACK_EMOJI_MAX_BYTES}, unchanged)"
            )
        else:
            print(
                f"{gif_path}: {before_frames} frames, {before_size} bytes "
                f"-> {frames} frames, {size} bytes"
            )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
