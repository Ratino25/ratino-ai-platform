from .provider import YahooFinanceProvider


class FinancialStatement:

    def __init__(self):
        self.provider = YahooFinanceProvider()

    def income_statement(self, symbol):

        stock = self.provider.get_stock(symbol)

        return stock.financials

    def balance_sheet(self, symbol):

        stock = self.provider.get_stock(symbol)

        return stock.balance_sheet

    def cashflow(self, symbol):

        stock = self.provider.get_stock(symbol)

        return stock.cashflow
