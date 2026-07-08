from plugins.finance.service import FinanceService

service = FinanceService()

print("=" * 60)
print("PRICE")
print("=" * 60)
print(service.get_price("BBCA").model_dump())

print()

print("=" * 60)
print("PROFILE")
print("=" * 60)
print(service.get_profile("BBCA").model_dump())