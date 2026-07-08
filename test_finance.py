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

print()

print("=" * 60)
print("FUNDAMENTAL")
print("=" * 60)

fundamental = service.get_fundamental("BBCA")

for key, value in fundamental.items():
    print(f"{key:25}: {value}")
    

print()

print("=" * 80)
print("TECHNICAL INDICATORS")
print("=" * 80)

indicator = service.get_indicator("BBCA")

print(
    indicator[
        [
            "Date",
            "Close",
            "SMA20",
            "SMA50",
            "EMA20",
            "RSI",
            "MACD",
            "MACD_SIGNAL",
            "BB_HIGH",
            "BB_LOW",
        ]
    ].tail()
)


from plugins.finance.analysis import AnalysisService

analysis = AnalysisService()

result = analysis.analyze("BBCA")

print(result)