from fastapi import APIRouter

router = APIRouter(tags=["Chat"])


@router.post("/chat")
def chat():
    return {
        "message": "Chat endpoint is ready."
    }
