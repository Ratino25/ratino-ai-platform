import yfinance as yf


class YahooFinanceProvider:

    def get_stock(self, symbol: str):

        if not symbol.endswith(".JK"):
            symbol = symbol + ".JK"

        return yf.Ticker(symbol)
