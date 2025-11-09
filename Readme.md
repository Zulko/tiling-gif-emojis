# Tiling animated emojis

This project contains the code for several animated 16x16 emojis that loop perfectly and tile perfectly in a grid, and can be uploaded to Slack.

### Install (uv)

```bash
brew install uv  # or: curl -LsSf https://astral.sh/uv/install.sh | sh
uv sync          # add --extra dev for dev deps
```

System deps (required by gizeh/moviepy):

```bash
brew install cairo pkg-config ffmpeg
```

Then run the scripts in the `tiling-gifs` directory to generate the GIFs

### Pre-commit

```bash
uvx pre-commit install
uvx pre-commit run --all-files
```

CI runs pre-commit on push/PR via `.github/workflows/pre-commit.yml`.
