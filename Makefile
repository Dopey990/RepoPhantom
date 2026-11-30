.PHONY: install test lint run clean

install:
	python -m pip install --disable-pip-version-check --only-binary=:all: -r requirements.txt
	python -m pip install --disable-pip-version-check --only-binary=:all: --no-deps --no-build-isolation .

test:
	python -m pytest --cov

lint:
	python -m compileall -q src tests

run:
	PYTHONPATH=src python -m repophantom.cli "Payment failed" "I was charged twice."

clean:
	rm -rf .pytest_cache .coverage htmlcov build dist *.egg-info src/*.egg-info
