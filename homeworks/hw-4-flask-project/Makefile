VENV := $(HOME)/venvs/ds-env
PIP := $(VENV)/bin/pip
PYTHON := $(VENV)/bin/python
PYTEST := $(VENV)/bin/pytest

install:
	$(PIP) install -r requirements.txt

run:
	$(PYTHON) server.py

test:
	$(PYTEST) -v ./test_controllers.py

.PHONY: install run test