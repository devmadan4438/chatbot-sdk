from tuvbot import (
    ChatClient,
    ChatConfig,
)

config = ChatConfig(
    provider="openapi",
    api_key="demo"
)

client = ChatClient.create(config)

reply = client.send_message(
    "Hello"
)

print(reply.message)