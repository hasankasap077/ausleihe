from abc import abstractmethod
from typing import Protocol

class ItemRepository(Protocol):

    @abstractmethod
    def add_item(self, item_name: str) -> None:
        raise NotImplementedError()

    @abstractmethod
    def get_items(self) -> list[str]:
        raise NotImplementedError()