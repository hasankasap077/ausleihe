
from core.lendingAPI import LendingAPI


class CLI:

    service: LendingAPI

    def __init__(self, service: LendingAPI):
        self.service = service

    def run(self):
        input_command = input("Was willst du machen? (add, list): ")
        while input_command:
            if input_command == "add":
                item_name = input("Name des Gegenstands: ")
                try:
                    self.service.add_item(item_name)
                except ValueError as Fehler:
                    print(Fehler) 
            elif input_command == "list":
                items = self.service.list_items()
                for item in items:
                    print(item)
            else:
                print("Fehler")
            input_command = input("Was willst du machen? (add, list): ")
                
        