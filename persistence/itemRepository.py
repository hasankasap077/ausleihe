from core.domain import Item
from abc import abstractmethod
from typing import Protocol

class ItemRepository(Protocol):

    @abstractmethod
    def add_item(self, item: Item) -> None:
        raise NotImplementedError()

    @abstractmethod
    def get_items(self) -> list[Item]:
        raise NotImplementedError()

    @abstractmethod
    def get(self, item_id: int) -> Item | None:
        raise NotImplementedError()
    