from tuvbot import ChatClient, ChatConfig
from tuvbot import ChatConfig

config = ChatConfig(
    provider="openapi",
    api_key="YOUR_API_KEY"
)

client = ChatClient.create(config)

response = client.chat("Hello!")

print(response.message)