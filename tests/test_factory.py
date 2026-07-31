from tuvbot.clients.client import ChatClient
from tuvbot.config import ChatConfig

from tuvbot.clients.openai import OpenApiClient


def test_factory():

    config = ChatConfig(
        provider="openapi"
    )

    client = ChatClient.create(config)

    assert isinstance(client, OpenApiClient)