# GEMINI.md

## Project Overview

`comment-clean` is a command-line utility designed to remove comments from source code files. It aims to support various file formats and provides options for cleaning comments based on line ranges or specific code symbols.

### Key Technologies
- **Python 3.14**: The primary programming language.
- **uv**: A fast Python package and project manager.
- **click**: A Python package for creating beautiful command line interfaces.
- **rich**: A Python library for rich text and beautiful formatting in the terminal.

## Building and Running

### Prerequisites
- [uv](https://github.com/astral-sh/uv) must be installed on your system.

### Installation
To install the project dependencies, run:
```bash
uv sync
```

### Running the CLI
You can run the tool directly using `uv run`:
```bash
uv run main.py --help
uv run main.py --version
```

### Planned Usage (from README)
- **Remove all comments**: `comment-clean <filename>`
- **Remove comments with ranges**: `comment-clean <filename>#<start>-<end>`
- **Use symbols**: `comment-clean <filename>@<symbol>`

## Development Conventions

### Code Structure
- `main.py`: The entry point for the CLI. It uses `click` to define commands and options.
- `src/help.txt`: Contains the help message text used by the CLI.
- `pyproject.toml`: Defines project metadata, dependencies, and build requirements.

### Coding Style
- Follow standard Python (PEP 8) conventions.
- Use `click` for CLI argument parsing and `rich` for terminal output formatting.
- The project uses `importlib.metadata` for version management.

### TODOs
- Implement the core comment-stripping logic.
- Add support for different programming languages (Python, TypeScript, etc.).
- Implement range-based and symbol-based comment removal as described in the README.
