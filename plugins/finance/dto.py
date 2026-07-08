from pydantic import BaseModel


class StockPrice(BaseModel):
    symbol: str
    name: str
    price: float | None = None
    currency: str | None = None
    market_cap: int | None = None


class CompanyProfile(BaseModel):
    symbol: str
    name: str | None = None
    sector: str | None = None
    industry: str | None = None
    website: str | None = None
    employees: int | None = None
    country: str | None = None
    currency: str | None = None