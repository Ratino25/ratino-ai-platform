from pydantic import BaseModel


class StockPrice(BaseModel):
    symbol: str
    name: str
    price: float | None = None
    currency: str | None = None
    market_cap: int | None = None
