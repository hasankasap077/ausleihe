from core.domain import Item
from persistence.itemRepository import ItemRepository

class RamItemRepository(ItemRepository):

    items: list[Item] = []

    def add_item(self, item_name):
        self.items.append(item_name)

    def get_items(self):
        return self.items