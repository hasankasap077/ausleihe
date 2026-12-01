from abc import abstractmethod
from typing import Protocol


class LendingAPI(Protocol):

    @abstractmethod
    def add_item(self, item_name: str) -> None:
        raise NotImplementedError()

    @abstractmethod
    def list_items(self) -> list[str]:
        raise NotImplementedError()
                