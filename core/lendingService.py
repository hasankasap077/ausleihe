from core.lendingAPI import LendingAPI
from persistence.itemRepository import ItemRepository

class LendingService(LendingAPI):

    item_repository: ItemRepository

    def __init__(self, item_repo: ItemRepository):
        self.item_repository = item_repo

    def add_item(self, item_name):
        item_not_exists = True
        for item in self.item_repository.get_items():
            if item == item_name:
                item_not_exists = False

        if item_not_exists:
            self.item_repository.add_item(item_name)

    def list_items(self):
        return self.item_repository.get_items()