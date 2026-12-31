# KSA PDPL GPT Assistant

[![CI](https://github.com/mohsinmshabbir/PDPL-GPT-Assistant/actions/workflows/ci.yml/badge.svg)](https://github.com/mohsinmshabbir/PDPL-GPT-Assistant/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> An interactive chatbot that answers questions about the Kingdom of Saudi Arabia's **Personal Data Protection Law (PDPL)**. Built with Streamlit and the OpenAI Responses API.

> **Live demo:** _Coming soon — see [Quickstart](#quickstart) to run it locally in 30 seconds._

![App screenshot](https://github.com/user-attachments/assets/36e43425-f82d-4d98-b257-b5537f01a9ec)

## What it does

- Answers natural-language questions about KSA PDPL articles in **English or Saudi dialect**.
- Defaults to the *Personal Data Protection Law* document when an article is referenced without context.
- Explains articles and suggests relevant follow-up questions. Answers come from the model's general knowledge, not from the law's text, so quotes and article numbers can be wrong: check them against the official PDPL before relying on them.
- Maintains conversation continuity across turns using the OpenAI Responses API (`previous_response_id`).
- Exports the chat transcript to a `.txt` file for record-keeping.

## Architecture

```
User ──► Streamlit UI ──► PDPLChatClient ──► OpenAI Responses API
                              │
                              └── system prompt: SYSTEM_PROMPT
```

The Streamlit layer is intentionally thin. All non-UI logic — settings loading, the Responses API wrapper, chat export — lives in plain Python modules that are unit-tested without spinning up Streamlit or hitting OpenAI.

## Tech stack

- **Python 3.12**, packaged with [`uv`](https://github.com/astral-sh/uv)
- **Streamlit** for the UI
- **OpenAI Responses API** (`gpt-4o-mini` by default)
- **ruff** for linting + formatting, **pytest** for tests, **pre-commit** for local hooks
- **GitHub Actions** for CI, **Streamlit Community Cloud** for hosting

## Quickstart

### Local

```bash
git clone https://github.com/mohsinmshabbir/PDPL-GPT-Assistant.git
cd PDPL-GPT-Assistant

# Install uv (once): https://github.com/astral-sh/uv
uv sync

# Configure your OpenAI key
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# edit .streamlit/secrets.toml and paste your OPENAI_API_KEY

uv run streamlit run src/pdpl_assistant/app.py
```

The app opens at http://localhost:8501.

### Docker

```bash
docker build -t pdpl-gpt-assistant .
docker run --rm -p 8501:8501 -e OPENAI_API_KEY=sk-... pdpl-gpt-assistant
```

## Development

```bash
uv sync                       # install dev deps
uv run pre-commit install     # install git hooks
uv run pytest                 # run the test suite
uv run ruff check .           # lint
uv run ruff format .          # format
```

## Project layout

```
src/pdpl_assistant/
├── app.py        # Streamlit entry point
├── config.py     # Secrets / settings loader
├── llm.py        # OpenAI Responses API wrapper
├── prompts.py    # System prompt (PDPL persona)
└── export.py     # Chat-export utilities
tests/            # Mock-based unit tests, no network calls
```

## Roadmap

- [ ] Streamed responses (token-by-token rendering)
- [ ] Retrieval-augmented answers grounded on official PDPL PDFs
- [ ] Arabic-script UI translation (in addition to the current Latin-spelled Saudi dialect support)
- [ ] OpenTelemetry traces for response latency and token usage

## License

[MIT](LICENSE) © Mohsin Shabbir
