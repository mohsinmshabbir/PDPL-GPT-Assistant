from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol


class _OpenAIClientProtocol(Protocol):
    responses: Any


@dataclass(frozen=True)
class ChatTurn:
    text: str
    response_id: str


class PDPLChatClient:
    def __init__(
        self,
        openai_client: _OpenAIClientProtocol,
        model: str,
        instructions: str,
    ) -> None:
        self._client = openai_client
        self._model = model
        self._instructions = instructions

    def send(self, user_message: str, *, previous_response_id: str | None = None) -> ChatTurn:
        kwargs: dict[str, Any] = {
            "model": self._model,
            "instructions": self._instructions,
            "input": user_message,
        }
        if previous_response_id is not None:
            kwargs["previous_response_id"] = previous_response_id
        response = self._client.responses.create(**kwargs)
        return ChatTurn(text=response.output_text, response_id=response.id)
