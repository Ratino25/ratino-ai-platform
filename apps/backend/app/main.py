from fastapi import FastAPI

from app.api.v1.chat import router as chat_router
from app.api.v1.news import router as news_router
from app.api.v1.stocks import router as stock_router

app = FastAPI(
    title="Ratino AI Platform",
    version="0.1.0"
)

app.include_router(chat_router, prefix="/api/v1")
app.include_router(news_router, prefix="/api/v1")
app.include_router(stock_router, prefix="/api/v1")


@app.get("/")
def root():
    return {
        "name": "Ratino AI Platform",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "ok": True
    }
