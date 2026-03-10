# Repository Guidelines

## Project Structure & Module Organization
The CLI entry point is [`main.py`](/Users/mek/Desktop/CLI%20Project/main.py), which loads environment variables, starts the MCP document server, and launches the interactive chat app. Core application logic lives in [`core/`](/Users/mek/Desktop/CLI%20Project/core): `cli.py` handles prompt-toolkit UI, `cli_chat.py` and `chat.py` coordinate chat flow, `claude.py` wraps the Anthropic model, and `tools.py` contains MCP-facing helpers. MCP transport code is split between [`mcp_client.py`](/Users/mek/Desktop/CLI%20Project/mcp_client.py) and [`mcp_server.py`](/Users/mek/Desktop/CLI%20Project/mcp_server.py). There is no `tests/` directory yet.

## Build, Test, and Development Commands
Use `uv` when possible:

- `uv venv && source .venv/bin/activate` creates and activates the local environment.
- `uv pip install -e .` installs the project in editable mode.
- `uv run main.py` starts the CLI against the bundled MCP server.
- `python main.py` is the fallback if you are not using `uv`.

Set required values in `.env` before running, especially `GPT_MODEL` and `OPENAI_API_KEY`.

## Coding Style & Naming Conventions
Target Python 3.10+ and follow existing style: 4-space indentation, `snake_case` for functions and variables, `PascalCase` for classes, and concise type hints where they add clarity. Keep modules focused by responsibility, matching the current `core/` split. Prefer small async methods over large mixed-responsibility functions. The repository does not currently enforce formatting or linting tools, so keep changes `black`-compatible and avoid introducing a second style.

## Testing Guidelines
Automated tests are not set up yet. For new behavior, add `pytest` tests under `tests/` using names such as `test_cli_chat.py` or `test_mcp_client.py`. Until a suite exists, verify changes by running `uv run main.py` and exercising document references (`@deposition.md`) and command-style prompts (`/summarize deposition.md`).

## Commit & Pull Request Guidelines
Local git history is not available in this workspace, so no repository-specific commit convention could be verified. Use short, imperative commit subjects such as `Add MCP resource listing`, and keep each commit scoped to one change. Pull requests should describe the user-visible behavior, note any `.env` or MCP setup changes, and include terminal output or screenshots when CLI behavior changes.

## Security & Configuration Tips
Do not commit `.env` secrets. Keep API keys local, and prefer sample placeholders when updating docs or examples.
