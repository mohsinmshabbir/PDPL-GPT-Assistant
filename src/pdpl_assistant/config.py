from __future__ import annotations

import os
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

DEFAULT_MODEL = "gpt-4o-mini"


@dataclass(frozen=True)
class Settings:
    openai_api_key: str
    openai_model: str


def load_settings(secrets: Mapping[str, Any] | None = None) -> Settings:
    effective_secrets: Mapping[str, Any] = secrets if secrets is not None else {}

    api_key = effective_secrets.get("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY not found. Set it in .streamlit/secrets.toml or "
            "as an environment variable."
        )

    model = effective_secrets.get("OPENAI_MODEL") or os.getenv("OPENAI_MODEL") or DEFAULT_MODEL
    return Settings(openai_api_key=api_key, openai_model=model)
