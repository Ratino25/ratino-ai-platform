from dataclasses import dataclass
import pandas as pd

from .service import FinanceService


@dataclass
class AnalysisResult:
    symbol: str
    company: str
    price: float
    trend: str
    momentum: str
    valuation: str
    recommendation: str
    confidence: int
    reasons: list[str]


class AnalysisService:

    def __init__(self):
        self.finance = FinanceService()

    def analyze(self, symbol: str) -> AnalysisResult:
        """
        Analyze stock using technical indicators and
        return structured analysis.
        """

        # Load data
        price = self.finance.get_price(symbol)
        profile = self.finance.get_profile(symbol)
        indicator = self.finance.get_indicator(symbol)

        latest = indicator.iloc[-1]

        # Analysis
        trend = self._trend(latest)
        momentum = self._momentum(latest)
        valuation = self._valuation(symbol)
        recommendation = self._recommendation(trend, momentum)
        confidence = self._confidence(trend, momentum)
        reasons = self._reasons(latest, trend, momentum)

        return AnalysisResult(
            symbol=symbol,
            company=profile.name,
            price=price.price,
            trend=trend,
            momentum=momentum,
            valuation=valuation,
            recommendation=recommendation,
            confidence=confidence,
            reasons=reasons,
        )

    # ----------------------------------------------------
    # Trend Analysis
    # ----------------------------------------------------

    def _trend(self, row: pd.Series) -> str:

        if row["Close"] > row["SMA20"] > row["SMA50"]:
            return "Bullish"

        if row["Close"] < row["SMA20"] < row["SMA50"]:
            return "Bearish"

        return "Sideways"

    # ----------------------------------------------------
    # Momentum Analysis
    # ----------------------------------------------------

    def _momentum(self, row: pd.Series) -> str:

        rsi = row["RSI"]

        if pd.isna(rsi):
            return "Unknown"

        if rsi >= 70:
            return "Overbought"

        if rsi <= 30:
            return "Oversold"

        return "Neutral"

    # ----------------------------------------------------
    # Valuation
    # ----------------------------------------------------

    def _valuation(self, symbol: str) -> str:

        fundamental = self.finance.get_fundamental(symbol)

        pe = fundamental.get("trailing_pe")

        if pe is None:
            return "Unknown"

        if pe < 15:
            return "Undervalued"

        if pe < 25:
            return "Fair"

        return "Overvalued"

    # ----------------------------------------------------
    # Recommendation
    # ----------------------------------------------------

    def _recommendation(
        self,
        trend: str,
        momentum: str,
    ) -> str:

        if trend == "Bullish":

            if momentum in ["Neutral", "Oversold"]:
                return "BUY"

            return "HOLD"

        if trend == "Bearish":
            return "SELL"

        return "HOLD"

    # ----------------------------------------------------
    # Confidence Score
    # ----------------------------------------------------

    def _confidence(
        self,
        trend: str,
        momentum: str,
    ) -> int:

        score = 50

        if trend == "Bullish":
            score += 20

        if trend == "Bearish":
            score -= 20

        if momentum == "Oversold":
            score += 20

        if momentum == "Neutral":
            score += 10

        if momentum == "Overbought":
            score -= 10

        score = max(score, 0)
        score = min(score, 100)

        return score

    # ----------------------------------------------------
    # Explain Reason
    # ----------------------------------------------------

    def _reasons(
        self,
        row: pd.Series,
        trend: str,
        momentum: str,
    ) -> list[str]:

        reasons = []

        if trend == "Bullish":
            reasons.append("Harga berada di atas SMA20 dan SMA50.")

        elif trend == "Bearish":
            reasons.append("Harga berada di bawah SMA20 dan SMA50.")

        else:
            reasons.append("Harga bergerak sideways.")

        if momentum == "Oversold":
            reasons.append("RSI menunjukkan kondisi oversold.")

        elif momentum == "Overbought":
            reasons.append("RSI menunjukkan kondisi overbought.")

        else:
            reasons.append("RSI berada pada area netral.")

        return reasons