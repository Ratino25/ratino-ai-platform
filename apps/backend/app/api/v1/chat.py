from fastapi import APIRouter

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.ai.factory import AIServiceFactory

router = APIRouter(tags=["Chat"])


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    ai = AIServiceFactory.create()

    answer = await ai.chat(request.message)

    return ChatResponse(
        response=answer
    )
