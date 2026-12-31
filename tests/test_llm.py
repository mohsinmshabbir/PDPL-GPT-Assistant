from unittest.mock import MagicMock

from pdpl_assistant.llm import ChatTurn, PDPLChatClient


def make_fake_openai_client(reply_text: str = "Hello world", response_id: str = "resp_abc"):
    fake = MagicMock()
    fake_response = MagicMock()
    fake_response.id = response_id
    fake_response.output_text = reply_text
    fake.responses.create.return_value = fake_response
    return fake


def test_send_returns_turn_with_text_and_id():
    fake = make_fake_openai_client(reply_text="Article 5 says...", response_id="resp_1")
    client = PDPLChatClient(openai_client=fake, model="gpt-4o-mini", instructions="be helpful")
    turn = client.send("What is Article 5?")
    assert isinstance(turn, ChatTurn)
    assert turn.text == "Article 5 says..."
    assert turn.response_id == "resp_1"


def test_send_passes_previous_response_id_for_continuity():
    fake = make_fake_openai_client()
    client = PDPLChatClient(openai_client=fake, model="gpt-4o-mini", instructions="be helpful")
    client.send("first", previous_response_id="resp_prev")
    kwargs = fake.responses.create.call_args.kwargs
    assert kwargs["previous_response_id"] == "resp_prev"
    assert kwargs["model"] == "gpt-4o-mini"
    assert kwargs["instructions"] == "be helpful"


def test_send_does_not_send_previous_id_on_first_turn():
    fake = make_fake_openai_client()
    client = PDPLChatClient(openai_client=fake, model="gpt-4o-mini", instructions="be helpful")
    client.send("first")
    kwargs = fake.responses.create.call_args.kwargs
    assert "previous_response_id" not in kwargs
