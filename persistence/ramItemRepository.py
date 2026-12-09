from core.domain import Item
from persistence.itemRepository import ItemRepository

class RamItemRepository(ItemRepository):
    _instance: "RamItemRepository | None" = None
    @classmethod
    def instance(cls) -> "RamItemRepository":
        lager = cls._instance
        if lager is None:
            lager = cls()
            cls._instance = lager
        return lager 

    def __init__(self) -> None:
        self.items: list[Item] = [] 

    def add_item(self, item: Item):
        self.items.append(item)

    def get_items(self) -> list[Item]:
        return self.items

    def get(self, item_id: int) -> Item | None:
        for item in self.items:
            if item.id == item_id:
                return item

        return None