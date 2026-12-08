.PHONY: setup data test lint
setup: 
	uv sync
data:
	uv run python -m ads_ml.data.download
test:
	uv run pytest
lint:
	uv run ruff check && uv run ruff format --check