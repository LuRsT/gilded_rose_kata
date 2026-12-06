# Gilded Rose Refactoring (SCD Group 1)

This project is a refactoring exercise based on the **Gilded Rose kata** (Python 3 version).
The `GildedRose.update_quality()` method in `gilded_rose.py` contains tangled, hard-to-extend
logic for updating the quality and sell-in values of inventory items. The goal is to refactor it
into cleaner code **without changing its observable behaviour**.

Safety net for the refactoring:

- `test_gilded_rose.py` - pytest unit tests.
- `golden.txt` / `produce_golden.py` - a characterization ("golden master") test that compares
  the current output against a recorded baseline.

Original kata: https://github.com/emilybache/GildedRose-Refactoring-Kata (Python version based on
https://github.com/lurst/gilded_rose_python). Requirements are in `GildedRoseRequirements.txt`.

## Members

| Name              | Roll number    |
|-------------------|----------------|
| Muhammad Hamza    | SWEN241101007  |
| Muhammad Saqib    | SWEN241101022  |
| Jawad Khan        | SWEN241101017  |
| Taha Irfan        | SWEN241101001  |
| Zohaib Safiq      | SWEN241101041  |

## Pre-requisites

- Python 3.13 or newer.
- `pytest` (`pip install pytest`), or [`uv`](https://docs.astral.sh/uv/) if you want the
  project tooling from `pyproject.toml` / `uv.lock`.

## How to run

**Option A - with pip and pytest (any OS):**

```bash
pip install pytest
pytest
```

**Option B - with uv (and `make` where available):**

```bash
uv run pytest      # or: make   (make runs the same command)
make gold          # golden test: runs test_golden.sh (needs bash, uv, and diff)
```

Without `make`, run the commands from the `Makefile` directly. Note that `test_golden.sh` is a
bash script, so on Windows run it from Git Bash, or run the comparison by hand:
`uv run python produce_golden.py` and compare its output with `golden.txt`.

**Note:** `test_foo` in `test_gilded_rose.py` is the kata's placeholder test. It asserts that the
item's name becomes `'fixme'`, so it fails on purpose until the test is replaced with real
requirements-based tests. Every other test should pass.

## Changelog

