
run ARGS="--help":
	uv run main.py {{ARGS}}

install:
	uv run pre-commit install

format:
	uv run ruff format .

test CASE="":
	PYTHONPATH=. uv run pytest {{CASE}}
