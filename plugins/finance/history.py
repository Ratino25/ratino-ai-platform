from pandas import DataFrame

from .repository import FinanceRepository


class HistoryService:

    def __init__(self):
        self.repository = FinanceRepository()

    def get(
        self,
        symbol: str,
        period: str = "1y",
        interval: str = "1d",
    ) -> DataFrame:

        history = self.repository.get_history(
            symbol,
            period,
            interval,
        )

        history.reset_index(inplace=True)

        return history