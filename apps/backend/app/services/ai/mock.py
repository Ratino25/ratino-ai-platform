from .base import BaseAI


class MockAI(BaseAI):

    async def chat(self, message: str) -> str:
        return f"Mock AI received: {message}"
