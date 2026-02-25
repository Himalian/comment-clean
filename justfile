
run ARGS="--help":
	uv run main.py {{ARGS}}

test CASE="":
	PYTHONPATH=. uv run pytest {{CASE}}
