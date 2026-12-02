
import cli
from core.lendingService import LendingService
from persistence.ramItemRepository import RamItemRepository

item_repo = RamItemRepository()
my_service = LendingService(item_repo)
cli = cli.CLI(my_service)
cli.run()

# Wird dass hier gespeichert
# ja das wird gespeichert
# Funktioniert es noch oder nicht