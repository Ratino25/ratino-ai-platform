from .repository import FinanceRepository
from .dto import StockPrice, CompanyProfile
from .history import HistoryService


class FinanceService:

    def __init__(self):
        self.repository = FinanceRepository()
        self.history = HistoryService()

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

    def get_profile(self, symbol: str) -> CompanyProfile:

        stock = self.repository.get_stock(symbol)

        info = stock.info

        return CompanyProfile(
            symbol=symbol,
            name=info.get("longName"),
            sector=info.get("sector"),
            industry=info.get("industry"),
            website=info.get("website"),
            employees=info.get("fullTimeEmployees"),
            country=info.get("country"),
            currency=info.get("currency"),
        )

    def get_history(
        self,
        symbol: str,
        period: str = "1y",
        interval: str = "1d",
    ):
        return self.history.get(
            symbol,
            period,
            interval,
        )