from __future__ import annotations

from collections.abc import Sequence
from typing import TypedDict


class ChatMessage(TypedDict):
    role: str
    content: str


def chat_to_text(messages: Sequence[ChatMessage]) -> str:
    lines = []
    for m in messages:
        role = m["role"].capitalize()
        content = m["content"].rstrip()
        lines.append(f"{role}: {content}")
    return "\n\n".join(lines)
