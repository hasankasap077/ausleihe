from datetime import datetime
from dataclasses import dataclass

@dataclass
class Item:
    id: int
    name: str
    

@dataclass
class Loan:
    id: str
    item_id: int
    borrower: str
    borrowed_at: datetime
    returned_at: datetime | None = None