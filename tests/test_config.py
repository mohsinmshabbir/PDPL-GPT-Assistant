import pytest

from pdpl_assistant.config import Settings, load_settings


def test_load_settings_from_env(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test-123")
    monkeypatch.setenv("OPENAI_MODEL", "gpt-4o-mini")
    settings = load_settings()
    assert isinstance(settings, Settings)
    assert settings.openai_api_key == "sk-test-123"
    assert settings.openai_model == "gpt-4o-mini"


def test_load_settings_uses_default_model(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test-123")
    monkeypatch.delenv("OPENAI_MODEL", raising=False)
    settings = load_settings()
    assert settings.openai_model == "gpt-4o-mini"


def test_missing_api_key_raises(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="OPENAI_API_KEY"):
        load_settings(secrets={})
