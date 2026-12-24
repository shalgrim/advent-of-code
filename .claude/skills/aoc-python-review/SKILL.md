---
name: aoc-python-review
description: Give Python code-quality feedback on this repo's Advent of Code solutions (pythonic idioms, pytest, pathlib, standardization). Use when Scott asks for feedback, review, or "what could I have done differently" on a day's solution or its tests.
---

# AoC Python review

Feedback on Scott's Advent of Code solutions in `python/`. Scott uses it to learn, and he decides item by item whether it's useful.

## How to deliver feedback

- **One piece at a time.** Send one item, then stop and wait. Don't stack items.
- **One change, one reason per piece.** If an idea has several parts, split it into separate pieces. A piece that bundles a rename, a `splitlines()` change, and a helper was called "confusing."
- **Re-read the file right before suggesting anything.** Scott edits and commits between turns. Suggesting something that already exists (e.g. a test that's already in the file) wastes his time and reads as careless. Check `git log` and the current file, not an earlier read.
- **Give a snippet, don't edit the file.** Scott makes his own changes so he learns from them. Show the change and why it helps. Only edit files if he explicitly asks.
- **End each piece with "Do you like this one?"** and stop.
- **Keep the Insight block short:** one or two bullets, specific to this code.
- **When Scott asks a question about a piece,** answer it directly before moving on. If the question shows the piece was unclear, rewrite it more simply.
- **When he rejects a piece,** acknowledge it in one line and drop that kind of suggestion. Don't defend it.

## TO LEARN markers

Scott leaves `# TO LEARN: <question>` comments in solutions and tests where he wants to learn something. Address these before other pieces:

- **Nudge, don't solve.** Point to the module, function, or idea to look up, and ask what he'd try.
- **No snippet** unless he asks for one or has already tried it.
- Leave the marker in place. He removes it when he's done.

## What Scott has said he wants

- Idiomatic Python that names what it means: unpack tuples (`num, _` instead of `t[0]`) and drop needless `[]` around generators passed to `prod`, `sum`, `Counter`, and similar.
- `pathlib` for file paths and reads (`Path.read_text().splitlines()`). Scott is less familiar with it, so when you suggest a newer stdlib API, map it to the older idiom (e.g. `os.path.join` → `Path / str`, `open().read()` → `read_text()`).
- Test data paths anchored to `__file__`, not the working directory. A named constant with a comment explaining the parent level is clearer than a bare `parents[3]`.
- Fixture names that don't look like tests (don't start them with `test_`).
- Pytest style, per `CLAUDE.md`.

## What Scott has said he doesn't want

- **Helpers or abstractions for small duplication.** Two near-identical fixtures are fine as they are. "It's two lines, a helper seems silly."
- **Inlining a single-use variable** into the next line. "Not that worthwhile."
- **Edge cases Scott already understands, or that the puzzle doesn't need.** Tie-breaking in `most_common()` slices (2026 day 1 part 2) was rejected: he already knew the behavior and it didn't matter for the puzzle. Before raising an edge case, check that it changes the answer. If it doesn't, leave it out.
- **Splitting a test into one test per input.** "If the function under test breaks it breaks."
- **Anything ruff already enforces.** The user-level config at `~/.config/ruff/ruff.toml` selects `E`, `F`, and `I`, so import ordering and pyflakes-style issues are covered. Run `ruff check` if you need to confirm.

## Repo conventions

- Solutions are `dayXX_1.py` / `dayXX_2.py` with a `main(lines)` function. Tests are `tests/test_dayXX.py`.
- Run tests from `python/` with `uv run pytest y2026/tests/`.
- Input data lives in `data/YYYY/inputXX.txt` and `testXX.txt` at the repo root.
- Don't suggest things that depend on the puzzle text unless you've read it. Verify behavior by running the code rather than guessing.

## Good first pieces to look for

Pick one at a time, lead with the one most likely to change how Scott writes code, and skip anything ruff covers.
