from .provider import YahooFinanceProvider


class FinanceRepository:

    def __init__(self):
        self.provider = YahooFinanceProvider()

    def get_stock(self, symbol):
        return self.provider.get_stock(symbol)
