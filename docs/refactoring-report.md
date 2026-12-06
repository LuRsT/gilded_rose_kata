# Gilded Rose Refactoring: Report

Written for: the course instructor and group members.

## 1. Repository and team

- Repository: https://github.com/hamza31-source/SCD-Group-1-Refactoring
- Release: `v1.0.0` (see the Changelog in README.md)

| Member            | Roll number    | Contribution |
|-------------------|----------------|--------------|
| Muhammad Hamza    | SWEN241101007  | TBD          |
| Muhammad Saqib    | SWEN241101022  | TBD          |
| Jawad Khan        | SWEN241101017  | TBD          |
| Taha Irfan        | SWEN241101001  | TBD          |
| Zohaib Safiq      | SWEN241101041  | TBD          |

All commits in this repository were made from one local git identity (`hamza31-source`). The
contribution column must be filled in by the group, based on who did each piece of work.

## 2. Smells, techniques and commits

Full analysis: [baseline-analysis.md](baseline-analysis.md). Before and after design: [design-model.png](design-model.png).

| Smell                      | Technique                                 | Branch                      | PR link | Commit(s)                                      |
|----------------------------|-------------------------------------------|-----------------------------|---------|------------------------------------------------|
| Magic strings              | Replace Magic Number with Constant        | `refactor/constants`        | TBD     | `60bc0d0`                                      |
| Magic numbers              | Replace Magic Number with Constant        | `refactor/constants`        | TBD     | `d18f07e`                                      |
| Duplicated quality logic   | Extract Method                            | `refactor/extract-quality`  | TBD     | `8679ff5`, `8d40b66`                           |
| Long Method (sell-in)      | Extract Method                            | `refactor/extract-sell-in`  | TBD     | `fc85653`, `0bfe0fe`                           |
| Nested conditionals        | Decompose Conditional (guard clauses)     | `refactor/guard-clauses`    | TBD     | `da85fcd`, `cc7eb26`, `8e136a6`                |
| Switch on item name        | Replace Conditional with Polymorphism     | `refactor/polymorphism`     | TBD     | `cbce8f9`, `15cf548`                           |
| Factory if-chain           | Replace Conditional with Lookup Table     | `refactor/polymorphism`     | TBD     | `39500fc`                                          |

Total: 12 refactoring commits across 5 branches (the group requirement is at least 12). The documentation commits are on `docs/changelog-and-report`.

## 3. Test evidence

- `tests/test_equivalence.py` compares the new `GildedRose` with `tests/legacy_gilded_rose.py`.
  It covers 6 item kinds, sell-in from -3 to 15, 11 quality values, up to 6 days for each item,
  plus a 30-day mixed inventory and an empty inventory. It passed before each commit.
- `golden.txt` (31 days of output) matches `produce_golden.py`.
- `test_foo` in `test_gilded_rose.py` is the kata's placeholder and still fails. It was not changed,
  because it belongs to the original kata, not to this refactoring.

## 4. Before and after

- Before: [design-model-before.png](design-model-before.png) (legacy design).
- After: [design-model.png](design-model.png) (target design, as implemented).

- Before: the rules for each item kind are mixed in one 30-line method, with name checks in 9 places.
- After: each item kind has its own `ItemUpdater` subclass, and the factory selects it. The
  constants are named.

## 5. Screenshots

TBD: screenshots of the merged PRs, and of the GitHub Release page for `v1.0.0`. These must be
taken on GitHub by a group member.

## 6. Reflection

DRAFT for the group to edit: we started by writing tests that capture the current behaviour, so every later step could be checked against the same results. Small commits, each with a single smell and a single technique, made it easy to review and to undo. The Git workflow (one branch per smell, a PR into develop with the test result) kept the history readable. The hardest part was the expired-item rules, because they combine several name checks. Writing the lookup and polymorphism steps as separate commits helped us see which behaviour each step changed, and which it did not. Suggested points: the value of the characterization tests
written before any change, why small commits made each step easy to undo, and what would be
harder in a larger codebase.
