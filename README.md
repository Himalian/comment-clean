# Comment clean

A tool to remove comments from source code.

## Usage

Currently supports Python (`.py`) files.

### Clean All Comments
To remove all single-line comments from a file:
```bash
uv run main.py <filename>
```
Example:
```bash
uv run main.py script.py
```

### Planned Features
- **Range-based cleaning**: `uv run main.py script.py#10-20`
- **Symbol-based cleaning**: `uv run main.py script.py@my_function`
- **Other languages**: TypeScript, Go, etc.
