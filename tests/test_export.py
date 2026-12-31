from pdpl_assistant.export import chat_to_text


def test_chat_to_text_formats_user_and_assistant():
    messages = [
        {"role": "user", "content": "hi"},
        {"role": "assistant", "content": "hello"},
    ]
    out = chat_to_text(messages)
    assert out == "User: hi\n\nAssistant: hello"


def test_chat_to_text_handles_empty():
    assert chat_to_text([]) == ""


def test_chat_to_text_strips_trailing_whitespace():
    out = chat_to_text([{"role": "user", "content": "hi   "}])
    assert out == "User: hi"


def test_chat_to_text_capitalizes_role():
    out = chat_to_text([{"role": "USER", "content": "x"}])
    assert out.startswith("User:")
