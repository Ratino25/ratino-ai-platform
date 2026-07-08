from plugins.finance.service import FinanceService

service = FinanceService()

print("=" * 60)
print("PRICE")
print("=" * 60)
print(service.get_price("BBCA").model_dump())

print("\n")

print("=" * 60)
print("PROFILE")
print("=" * 60)
print(service.get_profile("BBCA").model_dump())

print("\n")

print("=" * 60)
print("HISTORY")
print("=" * 60)
print(service.get_history("BBCA", period="5d").tail())

print("\n")

print("=" * 60)
print("INCOME STATEMENT")
print("=" * 60)
print(service.get_income_statement("BBCA").head())

print("\n")

print("=" * 60)
print("BALANCE SHEET")
print("=" * 60)
print(service.get_balance_sheet("BBCA").head())

print("\n")

print("=" * 60)
print("CASHFLOW")
print("=" * 60)
print(service.get_cashflow("BBCA").head())