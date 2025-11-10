# Tiling GIF emojis

This repository contains the code for animated square GIFs that loop perfectly, tile perfectly in a grid.

All GIFs are optimized to be under 128k in 64x64 resolution, which enables to upload them to Slack where they can be tiled:

<p align="center">
  <img src="docs/slack-screenshot.jpeg" alt="Slack tiling" width="250" />
</p>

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

### Rotating squares

```bash
uv run tiling-gifs/rotating_squares/rotating_squares.py
```

The [script](tiling-gifs/rotating_squares/rotating_squares.py) generates the following GIF:
<p align="center">
  <img src="tiling-gifs/rotating_squares/rotating_squares.gif" alt="Rotating squares" width="64" height="64">
</p>

Which once tiled on a 4x4 grid looks like this:

<p align="center">
  <svg width="128" height="128" viewBox="0 0 128 128" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rotating squares tiled 4 by 4">
    <title>Rotating squares tiled 4×4</title>
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="0" y="0" width="32" height="32" />
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="32" y="0" width="32" height="32" />
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="64" y="0" width="32" height="32" />
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="96" y="0" width="32" height="32" />
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="0" y="32" width="32" height="32" />
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="32" y="32" width="32" height="32" />
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="64" y="32" width="32" height="32" />
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="96" y="32" width="32" height="32" />
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="0" y="64" width="32" height="32" />
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="32" y="64" width="32" height="32" />
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="64" y="64" width="32" height="32" />
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="96" y="64" width="32" height="32" />
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="0" y="96" width="32" height="32" />
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="32" y="96" width="32" height="32" />
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="64" y="96" width="32" height="32" />
    <image href="tiling-gifs/rotating_squares/rotating_squares.gif" x="96" y="96" width="32" height="32" />
  </svg>
</p>

### Example 2: three squares

```bash
uv run tiling-gifs/three_squares/three_squares.py
```

The [script](tiling-gifs/three_squares/three_squares.py) generates the following GIF:
<p align="center">
  <img src="tiling-gifs/three_squares/three_squares.gif" alt="Three squares" width="64" height="64">
</p>

Which once tiled on a 4x4 grid looks like this:

<p align="center">
  <svg width="128" height="128" viewBox="0 0 128 128" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Three squares tiled 4 by 4">
    <title>Three squares tiled 4×4</title>
    <image href="tiling-gifs/three_squares/three_squares.gif" x="0" y="0" width="32" height="32" />
    <image href="tiling-gifs/three_squares/three_squares.gif" x="32" y="0" width="32" height="32" />
    <image href="tiling-gifs/three_squares/three_squares.gif" x="64" y="0" width="32" height="32" />
    <image href="tiling-gifs/three_squares/three_squares.gif" x="96" y="0" width="32" height="32" />
    <image href="tiling-gifs/three_squares/three_squares.gif" x="0" y="32" width="32" height="32" />
    <image href="tiling-gifs/three_squares/three_squares.gif" x="32" y="32" width="32" height="32" />
    <image href="tiling-gifs/three_squares/three_squares.gif" x="64" y="32" width="32" height="32" />
    <image href="tiling-gifs/three_squares/three_squares.gif" x="96" y="32" width="32" height="32" />
    <image href="tiling-gifs/three_squares/three_squares.gif" x="0" y="64" width="32" height="32" />
    <image href="tiling-gifs/three_squares/three_squares.gif" x="32" y="64" width="32" height="32" />
    <image href="tiling-gifs/three_squares/three_squares.gif" x="64" y="64" width="32" height="32" />
    <image href="tiling-gifs/three_squares/three_squares.gif" x="96" y="64" width="32" height="32" />
    <image href="tiling-gifs/three_squares/three_squares.gif" x="0" y="96" width="32" height="32" />
    <image href="tiling-gifs/three_squares/three_squares.gif" x="32" y="96" width="32" height="32" />
    <image href="tiling-gifs/three_squares/three_squares.gif" x="64" y="96" width="32" height="32" />
    <image href="tiling-gifs/three_squares/three_squares.gif" x="96" y="96" width="32" height="32" />
  </svg>
</p>

###
