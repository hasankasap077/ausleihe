from core.domain import Loan
from persistence.loanRepository import LoanRepository


class RamLoanRepository(LoanRepository):

    def __init__(self) -> None:
        self.loans: dict[str, Loan] = {}

    def save(self, loan: Loan) -> None:
        self.loans[loan.id] = loan

    def get_active_for(self, item_id: int) -> Loan | None:
        for loan in self.loans.values():
            if loan.item_id == item_id and loan.returned_at is None:
                return loan

        return None

    def list_for_item(self, item_id: int) -> list[Loan]:
        result: list[Loan] = []

        for loan in self.loans.values():
            if loan.item_id == item_id:
                result.append(loan)

        return result