.PHONY: lint test build run check

PYTHON ?= python

lint:
	$(PYTHON) scripts/dev.py lint

test:
	$(PYTHON) scripts/dev.py test

build:
	$(PYTHON) scripts/dev.py build

run:
	$(PYTHON) scripts/dev.py run

check: lint test build