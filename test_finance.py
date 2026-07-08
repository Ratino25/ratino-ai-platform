from plugins.finance.service import FinanceService

service = FinanceService()

stock = service.get_price("BBCA")

print(stock.model_dump_json(indent=4))
