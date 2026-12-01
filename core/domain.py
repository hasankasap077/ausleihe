
from dataclasses import dataclass

@dataclass
class Item:
    id: int
    name: str
    age: int

@dataclass
class Loan:
    id: str
    item_id: int
    borrower: str