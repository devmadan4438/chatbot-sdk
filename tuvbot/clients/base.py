from abc import ABC, abstractmethod
from tuvbot.models.response import ChatResponse

class BaseClient(ABC):

    @abstractmethod
    def create(self):
        pass

    @abstractmethod
    def chat(self, message: str) -> ChatResponse:
        pass