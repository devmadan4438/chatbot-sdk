from abc import ABC, abstractmethod
from tuvbot.models.response import ChatResponse

class BaseAdapter(ABC):

    @abstractmethod
    def adapt(self, response: dict) -> ChatResponse:
        pass