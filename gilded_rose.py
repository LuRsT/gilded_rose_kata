AGED_BRIE = "Aged Brie"
BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS = "Sulfuras, Hand of Ragnaros"
MAX_QUALITY = 50
MIN_QUALITY = 0
BACKSTAGE_DOUBLE_BELOW = 11
BACKSTAGE_TRIPLE_BELOW = 6


class GildedRose:

    def __init__(self, items):
        self.items = items

    def _increase_quality(self, item):
        if item.quality < MAX_QUALITY:
            item.quality = item.quality + 1

    def _decrease_quality(self, item):
        if item.quality > MIN_QUALITY:
            item.quality = item.quality - 1

    def _update_sell_in(self, item):
        if item.name != SULFURAS:
            item.sell_in = item.sell_in - 1

    def _is_expired(self, item):
        return item.sell_in < 0

    def _update_item_quality(self, item):
        if item.name == SULFURAS:
            return
        if item.name == AGED_BRIE:
            self._increase_quality(item)
            return
        if item.name == BACKSTAGE_PASSES:
            self._increase_quality(item)
            if item.sell_in < BACKSTAGE_DOUBLE_BELOW:
                self._increase_quality(item)
            if item.sell_in < BACKSTAGE_TRIPLE_BELOW:
                self._increase_quality(item)
            return
        self._decrease_quality(item)

    def _update_expired_quality(self, item):
        if not self._is_expired(item):
            return
        if item.name == AGED_BRIE:
            self._increase_quality(item)
            return
        if item.name == BACKSTAGE_PASSES:
            item.quality = item.quality - item.quality
            return
        if item.name == SULFURAS:
            return
        self._decrease_quality(item)

    def _update_item(self, item):
        self._update_item_quality(item)
        self._update_sell_in(item)
        self._update_expired_quality(item)

    def update_quality(self):
        for item in self.items:
            self._update_item(item)


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
