from datetime import datetime, timezone

from core.domain import Loan
from persistence.ramLoanRepository import RamLoanRepository


def test_loan_repository() -> None:
    repo = RamLoanRepository()

    # Ein Werkzeug ohne Ausleihen.
    assert repo.get_active_for(1) is None
    assert repo.list_for_item(1) == []

    # Mia leiht Werkzeug 1 aus.
    loan = Loan(
        id="L1",
        item_id=1,
        borrower="Mia",
        borrowed_at=datetime.now(timezone.utc),
    )
    repo.save(loan)

    assert repo.get_active_for(1) == loan
    assert repo.list_for_item(1) == [loan]

    # Werkzeug 2 ist davon unabhängig.
    assert repo.get_active_for(2) is None
    assert repo.list_for_item(2) == []

    # Rückgabe unter derselben Ausleih-ID speichern.
    returned_loan = Loan(
        id=loan.id,
        item_id=loan.item_id,
        borrower=loan.borrower,
        borrowed_at=loan.borrowed_at,
        returned_at=datetime.now(timezone.utc),
    )
    repo.save(returned_loan)

    assert repo.get_active_for(1) is None
    assert repo.list_for_item(1) == [returned_loan]

    print("Alle Prüfungen erfolgreich.")


if __name__ == "__main__":
    test_loan_repository()