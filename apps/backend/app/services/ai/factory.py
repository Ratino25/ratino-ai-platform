from app.core.config import settings

from app.services.ai.mock import MockAI
from app.services.ai.openai import OpenAIService


class AIServiceFactory:

    @staticmethod
    def create():

        if settings.AI_PROVIDER == "mock":
            return MockAI()

        if settings.AI_PROVIDER == "openai":
            return OpenAIService()

        raise ValueError("Unknown AI Provider")
