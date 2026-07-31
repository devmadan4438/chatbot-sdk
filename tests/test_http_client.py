import responses
from tuvbot.http.http_client import HttpClient

@responses.activate
def test_post():

    responses.add(
        responses.POST,
        "http://localhost/chat",
        json={
            "assistantMessage": "Hi"
        },
        status=200
    )

    http = HttpClient("http://localhost")

    result = http.post(
        "/chat",
        {}
    )

    assert result["assistantMessage"] == "Hi"