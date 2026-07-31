from tuvbot.adapters.openai import OpenApiAdapter


def test_adapter():

    adapter = OpenApiAdapter()

    response = {
        "assistantMessage": "Hello"
    }

    result = adapter.adapt(response)

    assert result.message == "Hello"