import pandas as pd

from ta.trend import SMAIndicator
from ta.trend import EMAIndicator
from ta.trend import MACD

from ta.momentum import RSIIndicator

from ta.volatility import BollingerBands

from .history import HistoryService


class IndicatorService:

    def __init__(self):
        self.history = HistoryService()

    def calculate(
        self,
        symbol: str,
        period: str = "6mo",
    ) -> pd.DataFrame:

        df = self.history.get(symbol, period)

        close = df["Close"]

        df["SMA20"] = SMAIndicator(close, window=20).sma_indicator()

        df["SMA50"] = SMAIndicator(close, window=50).sma_indicator()

        df["EMA20"] = EMAIndicator(close, window=20).ema_indicator()

        df["RSI"] = RSIIndicator(close).rsi()

        macd = MACD(close)

        df["MACD"] = macd.macd()

        df["MACD_SIGNAL"] = macd.macd_signal()

        bb = BollingerBands(close)

        df["BB_HIGH"] = bb.bollinger_hband()

        df["BB_LOW"] = bb.bollinger_lband()

        return df