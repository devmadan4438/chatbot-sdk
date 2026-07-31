from tuvbot.adapters.openai import OpenApiAdapter
from tuvbot.http.http_client import HttpClient
from tuvbot.models.response import ChatResponse
from tuvbot.clients.base import BaseClient
from tuvbot.exception import ChatCreationError
from tuvbot.constants.openai_endpoint import OpenApiEndpoints

class OpenApiClient(BaseClient):

    def __init__(self, http_client: HttpClient):
        self.http = http_client
        self.adapter = OpenApiAdapter()
        self.chat_id = None

    def create(self):

        response = self.http.post(
            OpenApiEndpoints.CREATE_CHAT,
            {}
        )

        try:
            self.chat_id = response["chatId"]

        except KeyError as ex:
            raise ChatCreationError(
                "chatId missing in response"
            ) from ex

    def chat(self, message: str) -> ChatResponse:

        if not self.chat_id:
            self.create()

        payload = {
            "chatId": self.chat_id,
            "message": message
        }

        response = self.http.post(
            OpenApiEndpoints.CHAT_COMPLETION,
            payload
        )

        return self.adapter.adapt(response)