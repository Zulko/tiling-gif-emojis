# Tiling GIF emojis

This repository contains the code for animated square GIFs that loop perfectly, tile perfectly in a grid.

All GIFs are optimized to be under 128k in 64x64 resolution, which enables to upload them to Slack where they can be tiled:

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

# Recombinating Slack logos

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

###
