from plugins.finance.analysis import AnalysisService


def separator(title: str):
    print("=" * 60)
    print(title)
    print("=" * 60)


def main():

    service = AnalysisService()

    result = service.analyze("BBCA")

    separator("ANALYSIS")

    print(f"Company            : {result.company}")
    print(f"Symbol             : {result.symbol}")
    print(f"Price              : {result.price:,.0f}")

    print()

    print(f"Trend              : {result.trend}")
    print(f"Momentum           : {result.momentum}")
    print(f"Valuation          : {result.valuation}")
    print(f"Financial Health   : {result.financial_health}")
    print(f"Risk               : {result.risk}")

    print()

    print(f"Score              : {result.score}/100")
    print(f"Recommendation     : {result.recommendation}")
    print(f"Confidence         : {result.confidence}%")

    print()

    print("Reasons")
    print("-" * 60)

    for reason in result.reasons:
        print(f"✓ {reason}")

    print()

    print("Summary")
    print("-" * 60)
    print(result.summary)


if __name__ == "__main__":
    main()