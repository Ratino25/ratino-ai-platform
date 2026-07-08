import pandas as pd

from .provider import YahooFinanceProvider


class HistoryService:

    def __init__(self):
        self.provider = YahooFinanceProvider()

    def get(
        self,
        symbol: str,
        period: str = "1y",
        interval: str = "1d",
    ) -> pd.DataFrame:

        stock = self.provider.get_stock(symbol)

        history = stock.history(
            period=period,
            interval=interval,
        )

        history.reset_index(inplace=True)

        return history