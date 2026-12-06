"""Equivalence tests: the refactored GildedRose must behave exactly like the
saved legacy implementation in tests/legacy_gilded_rose.py.

These tests must always pass. They are the safety net for every refactoring step.
"""
import itertools

import pytest

import gilded_rose as new
from tests import legacy_gilded_rose as legacy

ITEM_NAMES = [
    "+5 Dexterity Vest",
    "Elixir of the Mongoose",
    "Conjured Mana Cake",
    "Aged Brie",
    "Sulfuras, Hand of Ragnaros",
    "Backstage passes to a TAFKAL80ETC concert",
]
SELL_INS = range(-3, 16)
QUALITIES = [0, 1, 2, 5, 10, 47, 48, 49, 50, 51, 80]
DAYS = 6


def _snapshot(items):
    return [(i.name, i.sell_in, i.quality) for i in items]


def _run(module, specs, days):
    items = [module.Item(name, sell_in, quality) for name, sell_in, quality in specs]
    gr = module.GildedRose(items)
    history = [_snapshot(items)]
    for _ in range(days):
        gr.update_quality()
        history.append(_snapshot(items))
    return history


@pytest.mark.parametrize(
    "name, sell_in, quality",
    list(itertools.product(ITEM_NAMES, SELL_INS, QUALITIES)),
)
def test_single_item_matches_legacy(name, sell_in, quality):
    specs = [(name, sell_in, quality)]
    assert _run(new, specs, DAYS) == _run(legacy, specs, DAYS)


def test_mixed_inventory_matches_legacy():
    specs = [
        (name, sell_in, quality)
        for name, sell_in, quality in zip(
            ITEM_NAMES * 2,
            [10, 2, 5, 0, -1, 15, 10, 5, 3, -2, 11, 6],
            [20, 0, 7, 80, 80, 20, 49, 49, 6, 30, 50, 1],
        )
    ]
    assert _run(new, specs, 30) == _run(legacy, specs, 30)


def test_empty_inventory_matches_legacy():
    assert _run(new, [], 3) == _run(legacy, [], 3)
