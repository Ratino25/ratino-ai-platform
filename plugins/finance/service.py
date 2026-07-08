from .repository import FinanceRepository
from .dto import StockPrice


class FinanceService:

    def __init__(self):
        self.repository = FinanceRepository()

    def get_price(self, symbol: str) -> StockPrice:

        stock = self.repository.get_stock(symbol)

        info = stock.info

        return StockPrice(
            symbol=symbol,
            name=info.get("longName"),
            price=info.get("currentPrice"),
            currency=info.get("currency"),
            market_cap=info.get("marketCap"),
        )
