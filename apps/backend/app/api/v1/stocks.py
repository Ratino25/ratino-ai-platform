from fastapi import APIRouter

router = APIRouter(tags=["Stocks"])


@router.get("/stocks/{symbol}")
def stock(symbol: str):
    return {
        "symbol": symbol.upper(),
        "price": 0,
        "status": "dummy"
    }
