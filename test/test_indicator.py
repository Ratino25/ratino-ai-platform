from plugins.finance.service import FinanceService


def main():

    service = FinanceService()

    df = service.get_indicator("BBCA")

    print(
        df[
            [
                "Date",
                "Close",
                "SMA20",
                "SMA50",
                "EMA20",
                "RSI",
                "MACD",
            ]
        ].tail()
    )


if __name__ == "__main__":
    main()