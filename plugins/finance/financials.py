from pandas import DataFrame

from .provider import YahooFinanceProvider


class FinancialService:

    def __init__(self):
        self.provider = YahooFinanceProvider()

    def income_statement(self, symbol: str) -> DataFrame:

        stock = self.provider.get_stock(symbol)

        return stock.financials

    def balance_sheet(self, symbol: str) -> DataFrame:

        stock = self.provider.get_stock(symbol)

        return stock.balance_sheet

    def cashflow(self, symbol: str) -> DataFrame:

        stock = self.provider.get_stock(symbol)

        return stock.cashflow
    