from pandas import DataFrame

from .provider import YahooFinanceProvider
from functools import lru_cache
from loguru import logger


class FinanceRepository:

    def __init__(self):
        self.provider = YahooFinanceProvider()

    def _stock(self, symbol):
        return self.provider.get_stock(symbol)

    def get_info(self, symbol: str):
        logger.info(f"Loading info for {symbol}")
        return self._stock(symbol).info

    def get_history(
        self,
        symbol,
        period="1y",
        interval="1d",
    ) -> DataFrame:
        return self._stock(symbol).history(
            period=period,
            interval=interval,
        )

    def get_financials(self, symbol):
        return self._stock(symbol).financials

    def get_balance_sheet(self, symbol):
        return self._stock(symbol).balance_sheet

    def get_cashflow(self, symbol):
        return self._stock(symbol).cashflow

    def get_dividends(self, symbol):
        return self._stock(symbol).dividends

    def get_splits(self, symbol):
        return self._stock(symbol).splits
    
    @lru_cache(maxsize=128)
    def _stock(self, symbol: str):
        return self.provider.get_stock(symbol)