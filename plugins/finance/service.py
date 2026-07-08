from .repository import FinanceRepository
from .dto import StockPrice, CompanyProfile
from .history import HistoryService
from .financials import FinancialService
from .fundamental import FundamentalService
from .indicator import IndicatorService


class FinanceService:

    def __init__(self):
        self.repository = FinanceRepository()
        self.history = HistoryService()
        self.financial = FinancialService()
        self.fundamental = FundamentalService()
        self.indicator = IndicatorService()

    def get_price(self, symbol: str) -> StockPrice:

        info = self.repository.get_info(symbol)

        return StockPrice(
            symbol=symbol,
            name=info.get("longName"),
            price=info.get("currentPrice"),
            currency=info.get("currency"),
            market_cap=info.get("marketCap"),
        )

    def get_profile(self, symbol: str) -> CompanyProfile:

        info = self.repository.get_info(symbol)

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

    def get_income_statement(self, symbol: str):
        return self.financial.income_statement(symbol)

    def get_balance_sheet(self, symbol: str):
        return self.financial.balance_sheet(symbol)

    def get_cashflow(self, symbol: str):
        return self.financial.cashflow(symbol)
    
    def get_fundamental(self, symbol: str):
        return self.fundamental.get(symbol)
    
    def get_indicator(
        self,
        symbol: str,
        period: str = "6mo",
    ):
        return self.indicator.calculate(
            symbol,
            period,
        )