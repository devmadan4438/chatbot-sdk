from dataclasses import dataclass
from typing import Literal, Optional


@dataclass
class ChatConfig:
    provider: Literal["openapi"]
    api_key: Optional[str] = None
    timeout: int = 30
    env: Literal["production" , "stagging" , "development"]  = "development"