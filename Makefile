.PHONY: install test lint run clean

install:
	python -m pip install -e ".[dev]"

test:
	python -m pytest --cov

lint:
	python -m compileall -q src tests

run:
	PYTHONPATH=src python -m repophantom.cli "Payment failed" "I was charged twice."

clean:
	rm -rf .pytest_cache .coverage htmlcov build dist *.egg-info
