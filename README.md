# EngineeringTeam Crew

Welcome to the EngineeringTeam Crew project, powered by [crewAI](https://crewai.com) and **Google Gemini**. This template sets up a multi-agent software engineering system with a **Gradio** web interface and **Telegram** completion notifications.

## Installation

Ensure you have Python >=3.10 <3.13 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management.

```bash
pip install uv
crewai install
```

### Configuration

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

- `GEMINI_API_KEY`: Your Google AI Studio API key
- `MODEL`: Defaults to `gemini/gemini-3.5-flash-lite` (you can also use `gemini/gemini-3.5-pro`)
- `TELEGRAM_BOT_TOKEN`: Bot token from `@BotFather`
- `TELEGRAM_CHAT_ID`: Your Telegram user or group chat ID

> **Note:** The Backend and Test Engineer agents have Docker-based safe code execution enabled (`code_execution_mode="safe"`). Make sure Docker is running locally, or set `allow_code_execution=False` in `src/engineering_team/crew.py` to run without Docker.

## Running the Project

### Option 1: Launch the Gradio Web UI (Recommended)

```bash
uv run gradio_app
```

Enter your software requirements, module name, and class name in the browser, run the crew, inspect all generated files in tabs, and receive a Telegram notification when complete.

### Option 2: Run from the CLI

```bash
crewai run
```

Generated files are saved to `output/`, and the crew automatically sends a Telegram notification once finished.

To launch the generated Gradio demo for the built module:

```bash
uv run output/app.py
```

## Project Structure

- `src/engineering_team/config/agents.yaml` — Gemini-powered agent definitions (Engineering Lead, Backend, Frontend, Test)
- `src/engineering_team/config/tasks.yaml` — Sequential tasks: design, backend code, Gradio demo, unit tests, and Telegram notification
- `src/engineering_team/tools/telegram_tool.py` — CrewAI tool and helper for Telegram Bot API notifications
- `src/engineering_team/crew.py` — `@CrewBase` crew definition wired with Gemini and Telegram tool
- `src/engineering_team/main.py` — CLI entry point
- `src/engineering_team/ui.py` — Gradio web UI for running the crew and viewing generated artifacts
