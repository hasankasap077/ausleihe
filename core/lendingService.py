from core.domain import Item
from core.lendingAPI import LendingAPI
from persistence.itemRepository import ItemRepository

class LendingService(LendingAPI):

    item_repository: ItemRepository

    def __init__(self, item_repo: ItemRepository):
        self.item_repository = item_repo

    def add_item(self, item_name:str) -> None:
        if item_name.strip() == "":
            raise ValueError("Werkzeugname darf nicht leer sein")
        new_id = len(self.item_repository.get_items()) + 1
        self.item_repository.add_item(Item(new_id, item_name))

    def list_items(self) -> list[Item]:
        return self.item_repository.get_items()

    def find_item(self, item_id: int) -> Item | None:
        return self.item_repository.get(item_id)