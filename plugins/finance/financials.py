from pandas import DataFrame

from .repository import FinanceRepository


class FinancialService:

    def __init__(self):
        self.repository = FinanceRepository()

    def income_statement(self, symbol: str) -> DataFrame:
        return self.repository.get_financials(symbol)

    def balance_sheet(self, symbol: str) -> DataFrame:
        return self.repository.get_balance_sheet(symbol)

    def cashflow(self, symbol: str) -> DataFrame:
        return self.repository.get_cashflow(symbol)