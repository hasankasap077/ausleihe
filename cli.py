
from core.lendingAPI import LendingAPI


class CLI:

    service: LendingAPI

    def __init__(self, service: LendingAPI):
        self.service = service

    def run(self):
        input_command = input("Was willst du machen? (add, list, find): ")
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

            elif input_command == "find":
                try:
                    item_id = int(input("Werkzeug-ID: "))
                except ValueError:
                    print("Bitte gib eine ganze Zahl ein.")
                else:
                    item = self.service.find_item(item_id)
                    if item is None:
                        print("Werkzeug nicht gefunden.")
                    else:
                        print(f"{item.id}: {item.name}")

            else:
                print("Fehler")
            input_command = input("Was willst du machen? (add, list, find): ")
                
        