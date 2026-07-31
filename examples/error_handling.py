from tuvbot import ChatClient, ChatConfig
from tuvbot.exception import ChatBotError

config = ChatConfig(
    provider="openapi",
    api_key="YOUR_API_KEY"
)

client = ChatClient.create(config)

try:
    response = client.chat("Hello!")
    print(response.message)
except ChatBotError as ex:
    print(f"Chatbot error: {ex}")