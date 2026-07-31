from tuvbot.adapters.base import BaseAdapter
from tuvbot.models.response import ChatResponse

class OpenApiAdapter(BaseAdapter):

    def adapt(self, response: dict) -> ChatResponse:
        return ChatResponse(
            message=response["assistantMessage"]
        )