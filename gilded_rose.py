"""Gilded Rose inventory: each item kind has an ItemUpdater strategy.

See docs/design-model.png for the class diagram.
"""
AGED_BRIE = "Aged Brie"
BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS = "Sulfuras, Hand of Ragnaros"
MAX_QUALITY = 50
MIN_QUALITY = 0
BACKSTAGE_DOUBLE_BELOW = 11
BACKSTAGE_TRIPLE_BELOW = 6


def increase_quality(item):
    if item.quality < MAX_QUALITY:
        item.quality = item.quality + 1


def decrease_quality(item):
    if item.quality > MIN_QUALITY:
        item.quality = item.quality - 1


class ItemUpdater:
    def update(self, item):
        self.update_quality(item)
        self.update_sell_in(item)
        if item.sell_in < 0:
            self.update_expired_quality(item)

    def update_quality(self, item):
        decrease_quality(item)

    def update_sell_in(self, item):
        item.sell_in = item.sell_in - 1

    def update_expired_quality(self, item):
        decrease_quality(item)


class AgedBrieUpdater(ItemUpdater):
    def update_quality(self, item):
        increase_quality(item)

    def update_expired_quality(self, item):
        increase_quality(item)


class BackstagePassUpdater(ItemUpdater):
    def update_quality(self, item):
        increase_quality(item)
        if item.sell_in < BACKSTAGE_DOUBLE_BELOW:
            increase_quality(item)
        if item.sell_in < BACKSTAGE_TRIPLE_BELOW:
            increase_quality(item)

    def update_expired_quality(self, item):
        item.quality = 0


class SulfurasUpdater(ItemUpdater):
    def update_quality(self, item):
        pass

    def update_sell_in(self, item):
        pass

    def update_expired_quality(self, item):
        pass


class ItemUpdaterFactory:
    @staticmethod
    def for_item(item):
        if item.name == AGED_BRIE:
            return AgedBrieUpdater()
        if item.name == BACKSTAGE_PASSES:
            return BackstagePassUpdater()
        if item.name == SULFURAS:
            return SulfurasUpdater()
        return ItemUpdater()


class GildedRose:

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            ItemUpdaterFactory.for_item(item).update(item)


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
