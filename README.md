# Advent Of Code

My work on Advent of Code

## Setup

Requires [uv](https://docs.astral.sh/uv/) and Python 3.15 (`requires-python` in `python/pyproject.toml`).

`coding-puzzle-tools` is installed from a local path, so clone it as a sibling of this repo, in the same parent directory. Then, from `python/`:

```bash
cd python
uv sync   # creates python/.venv and installs from uv.lock, including the dev group
```

Run tests with `uv run pytest y2024/tests/` and solutions with `uv run python -m y2024.day01_1`.
