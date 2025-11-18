# Tiling GIF emojis

This repository contains the code for animated square GIFs that loop perfectly in time, and tile perfectly in a grid.

All GIFs are optimized to be under 128k in 64x64 resolution, so they can be uploa to Slack where they can be tiled:

<div align="center">
 <img src="docs/slack-screenshot.jpeg" alt="Slack tiling" width="250" />
</div>

## Setup

Install uv:

```bash
brew install uv  # or: curl -LsSf https://astral.sh/uv/install.sh | sh
uv sync          # add --extra dev for dev deps
```

You may need the following system dependencies depending on the gifs you want to generate:

```bash
brew install cairo ffmpeg gifsicle
```

## Previews


### Wavy steps pattern

```bash
uv run tiling-gifs/qbert_pattern/qbert_pattern.py
```

The [script](tiling-gifs/qbert_pattern/qbert_pattern.py) generates the following GIF:
<div align="center">
  <img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="64" height="64">
</div>

Which once tiled on a 4x4 grid looks like this:

<div align="center">
  <div>
    <img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top"><img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top"><img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top"><img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top"><img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top"><img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top"><img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top"><img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top"><img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top"><img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top"><img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top"><img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top"><img src="tiling-gifs/qbert_pattern/qbert_pattern.gif" alt="Wavy Q-bert pattern" width="32" height="32" align="top">
  </div>
</div>

### Rotating squares

```bash
uv run tiling-gifs/rotating_squares/rotating_squares.py
```

The [script](tiling-gifs/rotating_squares/rotating_squares.py) generates the following GIF:
<div align="center">
  <img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="64" height="64">
</div>

Which once tiled on a 4x4 grid looks like this:

<div align="center">
  <div>
    <img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top"><img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top"><img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top"><img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top"><img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top"><img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top"><img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top"><img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top"><img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top"><img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top"><img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top"><img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top"><img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="32" height="32" align="top">
  </div>
</div>

### Powerpuff squad

```bash
uv run tiling-gifs/powerpuff_squad/powerpuff_squad.py
```

The [script](tiling-gifs/powerpuff_squad/powerpuff_squad.py) generates the following GIF:
<div align="center">
  <img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="64" height="64">
</div>

Which once tiled on a 4x4 grid looks like this:

<div align="center">
  <div>
    <img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top"><img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top"><img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top"><img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top"><img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top"><img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top"><img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top"><img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top"><img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top"><img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top"><img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top"><img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top"><img src="tiling-gifs/powerpuff_squad/powerpuff_squad.gif" alt="Powerpuff squad" width="32" height="32" align="top">
  </div>
</div>

### Three squares

```bash
uv run tiling-gifs/three_squares/three_squares.py
```

The [script](tiling-gifs/three_squares/three_squares.py) generates the following GIF:
<div align="center">
  <img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="64" height="64">
</div>

Which once tiled on a 4x4 grid looks like this:

<div align="center">
  <div>
    <img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top"><img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top"><img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top"><img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top"><img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top"><img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top"><img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top"><img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top"><img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top"><img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top"><img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top"><img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top"><img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="32" height="32" align="top">
  </div>
</div>


### Recombinating Slack logos

```bash
uv run tiling-gifs/slacks/slacks.py
```

The [script](tiling-gifs/slacks/slacks.py) generates the following GIF:
<div align="center">
  <img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="64" height="64">
</div>

Which once tiled on a 4x4 grid looks like this:


<div align="center">
  <div>
    <img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top"><img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top"><img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top"><img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top"><img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top"><img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top"><img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top"><img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top"><img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top"><img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top"><img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top"><img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top"><img src="tiling-gifs/slacks/slacks.gif" alt="Slack logos" width="32" height="32" align="top">
  </div>
</div>


### Pushing big rocks

```bash
uv run tiling-gifs/pushing_big_rocks/pushing_big_rocks.py
```

In [this GIF](tiling-gifs/pushing_big_rocks/pushing_big_rocks.py), a little zelda is pushing a big rock around a forest clearing.

<div align="center">
  <img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="64" height="64">
</div>

When the GIF is tiled, it reveals many little zeldas advancing through a forest, pushing big rocks on their way. From each little zelda's perspective, they are achieving a lot, but their collective work cancels out and the rocks are going nowhere. It's an allegory.

<div align="center">
  <div>
    <img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top"><img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top"><img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top"><img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top"><img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top"><img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top"><img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top"><img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top"><img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top"><img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top">
  </div>
  <div>
    <img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top"><img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top"><img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top"><img src="tiling-gifs/pushing_big_rocks/pushing_big_rocks.gif" alt="Pushing big rocks" width="32" height="32" align="top">
  </div>
</div>
