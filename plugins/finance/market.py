from .provider import YahooFinanceProvider


class MarketData:

    def __init__(self):
        self.provider = YahooFinanceProvider()

    def history(self, symbol):

        stock = self.provider.get_stock(symbol)

        return stock.history(period="1y")
