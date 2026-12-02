from core.domain import Item
from persistence.itemRepository import ItemRepository

class RamItemRepository(ItemRepository):

    items: list[Item] = []

    def add_item(self, item: Item):
        self.items.append(item)

    def get_items(self) -> list[Item]:
        return self.items