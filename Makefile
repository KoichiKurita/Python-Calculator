.PHONY: install test run format lint clean

install:
	pip install --upgrade pip
	pip install -e .[dev]

test:
	python -m pytest

run:
	python -m calculator.gui

format:
	python -m black src tests

lint:
	python -m flake8 src tests

clean:
	rm -rf build dist *.egg-info
	find . -type d -name "__pycache__" -exec rm -r {} +