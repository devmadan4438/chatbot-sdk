import requests
from typing import Optional
from tuvbot.exception import (
    ApiError,
    AuthenticationError,
    NetworkError,
    RateLimitError,
    ValidationError
)

class HttpClient:
    def __init__(
        self,
        base_url: str,
        api_key: Optional[str] = None,
        timeout: int = 30
    ):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

        self.headers = {
            "Content-Type": "application/json"
        }

        if api_key:
            self.headers["Authorization"] = f"Bearer {api_key}"

    def post(self, endpoint, payload):
        url = f"{self.base_url}{endpoint}"

        try:

            response = requests.post(
                url,
                json=payload,
                headers=self.headers,
                timeout=self.timeout
            )

        except requests.Timeout as ex:
            raise NetworkError("Request timed out") from ex

        except requests.ConnectionError as ex:
            raise NetworkError("Unable to connect to server") from ex

        except requests.RequestException as ex:
            raise NetworkError(str(ex)) from ex

        if response.status_code == 401:
            raise AuthenticationError("Invalid API key")

        if response.status_code == 400:
            raise ValidationError(response.text)

        if response.status_code == 429:
            raise RateLimitError("Rate limit exceeded")

        if response.status_code >= 500:
            raise ApiError("Server error")

        return response.json()