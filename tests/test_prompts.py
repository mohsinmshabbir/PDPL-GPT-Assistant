from pdpl_assistant.prompts import SYSTEM_PROMPT


def test_system_prompt_is_non_empty_string():
    assert isinstance(SYSTEM_PROMPT, str)
    assert len(SYSTEM_PROMPT) > 100


def test_system_prompt_mentions_pdpl_scope():
    assert "Personal Data Protection Law" in SYSTEM_PROMPT


def test_system_prompt_mentions_languages():
    assert "English" in SYSTEM_PROMPT
    assert "Saudi" in SYSTEM_PROMPT
