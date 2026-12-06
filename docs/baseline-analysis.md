# Baseline Analysis: Gilded Rose

Written for: the group members doing the refactoring, and the reviewer of the report.

This document lists the code smells in the original `gilded_rose.py` (kept verbatim as
`tests/legacy_gilded_rose.py`), the refactoring technique planned for each one, and the
behaviour that must not change. The behaviour is protected by `tests/test_equivalence.py`,
which compares the new `GildedRose` with the legacy class over every combination of item
name, sell-in, quality, and up to 6 days, plus mixed inventories of 30 days. The golden
test (`golden.txt`) also checks 31 days of output.

Line numbers refer to `tests/legacy_gilded_rose.py`.

## Smells and planned techniques

| # | Smell | Where (legacy lines) | Planned technique | Planned branch |
|---|-------|----------------------|-------------------|----------------|
| 1 | Magic numbers and strings | `50` (quality cap, lines 13, 17, 20, 33), `11` and `6` (backstage thresholds, lines 16, 19), `1` and `0`. Item names as string literals on lines 8, 15, 22, 25, 26, 28. | Replace Magic Number with Constant (`MAX_QUALITY`, `MIN_QUALITY`, `BACKSTAGE_DOUBLE_BELOW`, `BACKSTAGE_TRIPLE_BELOW`, item-name constants) | `refactor/constants` |
| 2 | Long Method | `update_quality()` is about 30 lines and handles all item types, the sell-in update, and the expiry rules in one body. | Extract Method (`update_sell_in()`, then one method per concern) | `refactor/extract-sell-in` |
| 3 | Nested conditionals | Lines 24 to 31: four levels of `if`, one of them with an `else` nested inside an `else`. Lines 15 to 21: backstage increments nested in the quality check. | Decompose Conditional (guard clauses and named predicates such as `is_expired()`) | `refactor/guard-clauses` |
| 4 | Switch on item name | Item name is compared 9 times (`!=` or `==` checks on lines 8, 10, 15, 22, 25, 26, 28). Behaviour depends on the name, not on a type. | Replace Conditional with Polymorphism (`ItemUpdater` subclasses plus `ItemUpdaterFactory`) | `refactor/polymorphism` |
| 5 | Duplicated logic | The "decrease quality by 1, never below 0, never for Sulfuras" block appears twice (lines 9 to 11 and 27 to 29). The "increase quality by 1, capped at 50" block appears four times (lines 13, 17, 20, 33). | Extract Method (`decrease_quality()`, `increase_quality()`) | `refactor/extract-quality` |

Extra smell, found while reading: the line `item.quality = item.quality - item.quality`
(line 31) is a roundabout way to write `item.quality = 0`. It is covered by the equivalence
tests, so it is safe to rewrite as an explicit `0`.

## Behaviour that must be preserved

These rules are easy to break while refactoring. Each is covered by the equivalence tests.

- **Aged Brie** increases in quality by 1 each day (by 2 once expired), up to 50.
- **Backstage passes** increase by 1, by 2 when 10 days or fewer remain, and by 3 when 5 days
  or fewer remain. They drop to 0 after the concert.
- **Sulfuras** never changes its quality or its sell-in value.
- **Other items** lose 1 quality per day, or 2 once expired, and never go below 0.
- Quality is capped at 50 when it increases. Sulfuras is the exception, with quality 80.
- Quality above 50 is not clamped on other items. The equivalence tests check this.

## Target design

The final design is drawn in [design-model.png](design-model.png). It consists of an
`ItemUpdater` interface, one subclass per item kind (`DefaultUpdater`, `AgedBrieUpdater`,
`BackstagePassUpdater`, `SulfurasUpdater`), an `ItemUpdaterFactory` that picks the updater
for each item, and a `Constants` module that holds the named values.

## Refactoring order

The order below keeps each step small. The equivalence tests must pass before every commit.

1. `refactor/constants`: smell 1 (named constants only, no logic change).
2. `refactor/extract-quality`: smell 5 (extract `increase_quality()` and `decrease_quality()`).
3. `refactor/extract-sell-in`: smell 2 (extract `update_sell_in()`).
4. `refactor/guard-clauses`: smell 3 (flatten the nested conditionals).
5. `refactor/polymorphism`: smell 4 (replace the name checks with updater classes).
