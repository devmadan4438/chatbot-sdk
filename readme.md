# ChatBot SDK

A reusable Python SDK for interacting with a chatbot service defined by an OpenAPI specification.

The SDK abstracts the underlying REST API and provides a simple interface for creating chat sessions and exchanging messages.

---

# Features

* Clean and reusable SDK architecture
* Factory pattern for provider selection
* Adapter pattern for response transformation
* Custom exception handling
* Easily extensible to support additional providers (e.g., Gemini, OpenAI)

---

# Architecture

```
Application > ChatClient > OpenApiClient > HttpClient > Chatbot REST API > OpenApiAdapter >  ChatResponse
```

# Project Structure

```
chatbot/
│
├── sdk/
│   ├── adapters/
│   ├── clients/
│   ├── http/
│   ├── models/
│   ├── constants/
│   ├── config.py
│   ├── exception.py
│   └── __init__.py
│
├── examples/
├── tests/
├── README.md
├── pyproject.toml
└── requirements.txt
```

---

# Installation

Install dependencies

```bash
pip install -r requirements.txt
```

or

```bash
pip install .
```

---

# Quick Start

```python
from tuvbot import ChatClient, ChatConfig

config = ChatConfig(
    provider="openapi",
    api_key="YOUR_API_KEY"
)

client = ChatClient.create(config)

response = client.chat("Hello!")

print(response.message)
```

Output

```
Hello! How can I help you today?
```

---

# Testing

Run all tests

```bash
pytest
```

The project uses mocked HTTP responses to avoid dependencies on external services.

---

# Assumptions

Some aspects of the OpenAPI specification were not fully defined.

The following assumptions were made:

* Authentication uses a Bearer token.
* Unknown API fields are ignored.
* Only the `assistantMessage` field is returned to SDK consumers.
* Placeholder implementations are clearly marked where the API specification does not provide sufficient details.
* https://chatbot-dev.example.com is working

These assumptions can be replaced easily once the complete API behavior is available.

---