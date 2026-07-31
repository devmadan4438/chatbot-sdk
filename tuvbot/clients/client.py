from tuvbot.clients.openai import OpenApiClient
from tuvbot.config import ChatConfig
from tuvbot.http.http_client import HttpClient
from tuvbot.constants.base_urls import BASE_URLS

class ChatClient:

    _providers = {
        "openapi": OpenApiClient,
    }

    @classmethod
    def create(cls, config: ChatConfig):
        provider_name =  config.provider.lower()
        provider = cls._providers.get(provider_name)
    
        if not provider:
            raise ValueError("Unsupported provider")

        http_client = HttpClient(
            BASE_URLS[config.env][provider_name],
            config.api_key,
            config.timeout
        )

        return provider(http_client)