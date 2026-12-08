from typing import Protocol
from core.domain import Loan


class LoanRepository(Protocol):

    def save(self, loan: Loan) -> None:
        ...

    def get_active_for(self, item_id: int) -> Loan | None:
        ...

    def list_for_item(self, item_id: int) -> list[Loan]:
        ...