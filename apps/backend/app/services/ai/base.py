from abc import ABC, abstractmethod


class BaseAI(ABC):

    @abstractmethod
    async def chat(self, message: str) -> str:
        pass
