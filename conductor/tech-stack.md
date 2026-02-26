# Technology Stack: Comment Clean

## Core Technologies
- **Python 3.14**: The primary programming language for the project, offering modern features and robust standard library support.
- **uv**: A high-performance Python package and project manager, ensuring fast and reliable dependency management.

## Parsing & Validation
- **tree-sitter (v0.25.2)**: A robust parsing tool used to build an incremental syntax tree for various source files, enabling accurate comment identification.
- **tree-sitter-python (v0.25.0)**: Python grammar for tree-sitter.
- **pydantic**: Used for data validation and settings management, ensuring structured and safe data handling within the application.

## CLI Frameworks
- **click**: A Python package for creating beautiful command line interfaces in a composable way with as little code as possible.

## Terminal Formatting
- **rich**: A Python library for rich text and beautiful formatting in the terminal, used to enhance CLI output and status messages.

## Development Tools
- **pytest**: (Inferred) Testing framework for ensuring code quality and correctness.
- **ruff**: (Inferred) Linter and formatter for maintaining consistent code style.
