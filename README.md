# Python Gemini Agent

A small AI coding agent built on the Gemini API. Give it a request in plain English and it can list, read, write, and run Python files to complete the task.

## How it works

The agent sends your prompt to Gemini along with four tools it can call. When Gemini asks for a tool, the agent runs it and sends back the result, for up to 20 rounds or until Gemini gives a final answer.

| Tool | Purpose |
| --- | --- |
| `get_files_info` | List files in a directory |
| `get_file_content` | Read a file, up to 10,000 characters |
| `write_file` | Overwrite a file |
| `run_python_file` | Run a Python file with a 30-second timeout |

The tools are pointed at the `calculator/` directory, a sample project for the agent to work on, and reject paths outside it.

## Setup

You need Python 3.13+, [uv](https://docs.astral.sh/uv/), and a [Gemini API key](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/eldalland/Python_Gemini_Agent.git
cd Python_Gemini_Agent
uv sync
cp .env.example .env   # then add your API key
```

## Usage

```bash
uv run main.py "how does the calculator render results to the console?"
```

Add `--verbose` after the prompt to see tool calls and token counts.

The model name is set in `main.py`.

## Safety

This is a learning project. The agent can overwrite files and run code, and its path checks are not a full sandbox, so don't point it at anything you can't afford to lose.
