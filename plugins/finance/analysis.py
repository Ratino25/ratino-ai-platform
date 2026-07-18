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
    financial_health: str
    risk: str

    score: int
    recommendation: str
    confidence: int

    reasons: list[str]

    summary: str


class AnalysisService:

    def __init__(self):
        self.finance = FinanceService()

    def analyze(self, symbol: str) -> AnalysisResult:
        """
        Analyze stock and return structured analysis.
        """

        price = self.finance.get_price(symbol)
        profile = self.finance.get_profile(symbol)
        indicator = self.finance.get_indicator(symbol)

        latest = indicator.iloc[-1]

        trend = self._trend(latest)

        momentum = self._momentum(latest)

        valuation = self._valuation(symbol)

        financial = self._financial_health(symbol)

        risk = self._risk(latest)

        score = self._score(
            trend,
            momentum,
            valuation,
            financial,
            risk,
        )

        recommendation = self._recommendation(score)

        confidence = score

        reasons = self._reasons(
            latest,
            trend,
            momentum,
            valuation,
            financial,
            risk,
        )

        summary = self._summary(
            profile.name,
            score,
            recommendation,
        )

        return AnalysisResult(
            symbol=symbol,
            company=profile.name,
            price=price.price,
            trend=trend,
            momentum=momentum,
            valuation=valuation,
            financial_health=financial,
            risk=risk,
            score=score,
            recommendation=recommendation,
            confidence=confidence,
            reasons=reasons,
            summary=summary,
        )

    # =====================================================
    # Trend
    # =====================================================

    def _trend(self, row: pd.Series) -> str:

        if row["Close"] > row["SMA20"] > row["SMA50"]:
            return "Bullish"

        if row["Close"] < row["SMA20"] < row["SMA50"]:
            return "Bearish"

        return "Sideways"

    # =====================================================
    # Momentum
    # =====================================================

    def _momentum(self, row: pd.Series) -> str:

        rsi = row["RSI"]

        if pd.isna(rsi):
            return "Unknown"

        if rsi >= 70:
            return "Overbought"

        if rsi <= 30:
            return "Oversold"

        return "Neutral"

    # =====================================================
    # Valuation
    # =====================================================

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

    # =====================================================
    # Financial Health
    # =====================================================

    def _financial_health(self, symbol: str) -> str:

        fundamental = self.finance.get_fundamental(symbol)

        roe = fundamental.get("return_on_equity")
        debt = fundamental.get("debt_to_equity")

        if roe is None:
            return "Unknown"

        if roe >= 0.20 and (debt is None or debt < 1):
            return "Excellent"

        if roe >= 0.15:
            return "Good"

        if roe >= 0.10:
            return "Average"

        return "Weak"

    # =====================================================
    # Risk
    # =====================================================

    def _risk(self, row: pd.Series) -> str:

        close = row["Close"]

        upper = row["BB_HIGH"]

        lower = row["BB_LOW"]

        if close >= upper:
            return "High"

        if close <= lower:
            return "Low"

        return "Medium"

    # =====================================================
    # Score
    # =====================================================

    def _score(
        self,
        trend: str,
        momentum: str,
        valuation: str,
        financial: str,
        risk: str,
    ) -> int:

        score = 0

        # Trend (30)

        if trend == "Bullish":
            score += 30

        elif trend == "Sideways":
            score += 15

        # Momentum (20)

        if momentum == "Neutral":
            score += 20

        elif momentum == "Oversold":
            score += 15

        elif momentum == "Overbought":
            score += 5

        # Valuation (20)

        if valuation == "Undervalued":
            score += 20

        elif valuation == "Fair":
            score += 15

        elif valuation == "Overvalued":
            score += 5

        # Financial (20)

        if financial == "Excellent":
            score += 20

        elif financial == "Good":
            score += 15

        elif financial == "Average":
            score += 10

        # Risk (10)

        if risk == "Low":
            score += 10

        elif risk == "Medium":
            score += 5

        return max(0, min(score, 100))

    # =====================================================
    # Recommendation
    # =====================================================

    def _recommendation(self, score: int) -> str:

        if score >= 80:
            return "BUY"

        if score >= 60:
            return "HOLD"

        return "SELL"

    # =====================================================
    # Reasons
    # =====================================================

    def _reasons(
        self,
        row: pd.Series,
        trend: str,
        momentum: str,
        valuation: str,
        financial: str,
        risk: str,
    ) -> list[str]:

        reasons = []

        # Trend

        if trend == "Bullish":
            reasons.append("Harga berada di atas SMA20 dan SMA50.")

        elif trend == "Bearish":
            reasons.append("Harga berada di bawah SMA20 dan SMA50.")

        else:
            reasons.append("Harga bergerak sideways.")

        # Momentum

        if momentum == "Oversold":
            reasons.append("RSI menunjukkan kondisi oversold.")

        elif momentum == "Overbought":
            reasons.append("RSI menunjukkan kondisi overbought.")

        else:
            reasons.append("RSI berada pada area netral.")

        # Valuation

        if valuation == "Undervalued":
            reasons.append("Valuasi relatif murah berdasarkan PER.")

        elif valuation == "Fair":
            reasons.append("Valuasi masih berada pada kisaran wajar.")

        elif valuation == "Overvalued":
            reasons.append("Valuasi relatif mahal berdasarkan PER.")

        # Financial

        if financial == "Excellent":
            reasons.append("ROE tinggi dengan tingkat utang yang sehat.")

        elif financial == "Good":
            reasons.append("Kondisi fundamental perusahaan tergolong baik.")

        elif financial == "Average":
            reasons.append("Fundamental perusahaan berada pada tingkat rata-rata.")

        else:
            reasons.append("Fundamental perusahaan relatif lemah.")

        # Risk

        if risk == "Low":
            reasons.append("Harga berada pada area bawah Bollinger Band.")

        elif risk == "Medium":
            reasons.append("Risiko pergerakan harga berada pada tingkat normal.")

        else:
            reasons.append("Harga berada dekat batas atas Bollinger Band.")

        return reasons

    # =====================================================
    # Summary
    # =====================================================

    def _summary(
        self,
        company: str,
        score: int,
        recommendation: str,
    ) -> str:

        return (
            f"{company} memperoleh skor {score}/100 "
            f"dengan rekomendasi {recommendation}."
        )