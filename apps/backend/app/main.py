from fastapi import FastAPI

app = FastAPI(title="Ratino AI")

@app.get("/")
def root():
    return {
        "status": "running",
        "service": "Ratino AI",
        "version": "0.1.0"
    }

@app.get("/health")
def health():
    return {"ok": True}
from fastapi import FastAPI

app = FastAPI(
    title="Ratino AI",
    version="0.1.0"
)

@app.get("/")
def root():
    return {
        "status": "running",
        "service": "Ratino AI"
    }

@app.get("/health")
def health():
    return {
        "ok": True
    }
