# MiMo Code Assistant — AI-Powered Dev Toolkit

A lightweight CLI tool that leverages Xiaomi MiMo API to assist developers with code generation, review, and refactoring tasks. Built as a personal productivity tool for daily coding workflows.

## Features

- **Code Generation** — Generate boilerplate, functions, and modules from natural language prompts
- **Code Review** — Analyze code for bugs, security issues, and style improvements
- **Refactoring** — Suggest and apply refactoring patterns automatically
- **Multi-language** — Supports Python, JavaScript/TypeScript, Go, and Rust

## Tech Stack

- Python 3.11+
- MiMo API (MiMo-Reasoning-V2.5 model)
- Click (CLI framework)
- Rich (terminal output formatting)

## Installation

```bash
pip install -e .
```

## Usage

```bash
# Generate code from prompt
mimo gen "create a FastAPI endpoint for user authentication with JWT"

# Review a file
mimo review src/auth.py

# Refactor suggestions
mimo refactor src/legacy_module.py --pattern="extract-method"
```

## Configuration

Set your MiMo API key:

```bash
export MIMO_API_KEY="your-api-key"
```

Or create `.env` file:

```
MIMO_API_KEY=your-api-key
MIMO_MODEL=MiMo-Reasoning-V2.5
```

## Project Structure

```
mimo-code-assistant/
├── src/
│   ├── __init__.py
│   ├── cli.py          # CLI entry point
│   ├── generator.py    # Code generation module
│   ├── reviewer.py     # Code review module
│   └── refactor.py     # Refactoring module
├── tests/
│   └── test_generator.py
├── pyproject.toml
├── .env.example
└── README.md
```

## Development

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/ -v

# Lint
ruff check src/
```

## License

MIT
