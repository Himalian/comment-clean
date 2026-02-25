# Comment Clean

`Comment Clean` is a command-line utility designed to remove comments from source code files, enhancing the quality of AI-generated code.

## Project Documentation

Detailed project specifications, guidelines, and tracks are maintained in the [Conductor](./conductor/index.md) directory:

- **[Product Definition](./conductor/product.md)**: Vision, core features, and target users.
- **[Product Guidelines](./conductor/product-guidelines.md)**: Branding, prose style, and UX principles.
- **[Tech Stack](./conductor/tech-stack.md)**: Core technologies (Python 3.14, uv, tree-sitter, etc.).
- **[Development Workflow](./conductor/workflow.md)**: TDD process, task lifecycle, and commit guidelines.
- **[Code Style Guides](./conductor/code_styleguides/index.md)**: Language-specific coding standards ([Python](./conductor/code_styleguides/python.md), [TypeScript](./conductor/code_styleguides/typescript.md)).
- **[Project Tracks](./conductor/tracks.md)**: Current development progress and roadmap.

## Building and Running

### Prerequisites
- [uv](https://github.com/astral-sh/uv) must be installed.

### Installation
```bash
uv sync
```

### Running Tasks
It's recommended to use just to run tasks
```bash
# run the program with args
just run "clean main.py#1-3"

# show version
just run --version

# run the tests
just test

# Clean command help
uv run main.py clean --help
```

## Planned Usage
- **Remove all comments**: `comment-clean <filename>`
- **Remove comments with ranges**: `comment-clean <filename>#<start>-<end>`
- **Use symbols**: `comment-clean <filename>@<symbol>`


### Code Structure
- `main.py`: CLI entry point using `click`.
- `src/parser.py`: Comment identification logic using `tree-sitter`.
- `tests/`: Test suite (managed via `pytest`).
