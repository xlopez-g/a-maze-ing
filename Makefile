PYTHON_SYS  := python3
VENV        := .venv
PYTHON      := $(VENV)/bin/python3
PIP         := $(VENV)/bin/pip
FLAKE8      := $(VENV)/bin/flake8
MYPY        := $(VENV)/bin/mypy
PACKAGE 	:= mazegen-*.whl

CONFIG      ?= config.txt

.PHONY: install run debug clean lint lint-strict build

install:
	@test -x $(PYTHON) || $(PYTHON_SYS) -m venv $(VENV)
	$(PIP) install -r requirements.txt

run:
	$(PYTHON) a_maze_ing.py $(CONFIG)

debug:
	$(PYTHON) -m pdb a_maze_ing.py $(CONFIG)

clean:
	find . -type d -name "__pycache__" -prune -exec rm -rf {} +
	rm -rf .mypy_cache .pytest_cache
	rm -rf build/ dist/ *.egg-info/

lint:
	$(FLAKE8) --extend-exclude=$(VENV),build,dist .
	$(MYPY) --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs \
		--check-untyped-defs --exclude='(\.venv|build|dist)/' .

lint-strict:
	$(FLAKE8) --extend-exclude=$(VENV),build,dist .
	$(MYPY) --exclude='(\.venv|build|dist)/' . --strict

build: install
	$(PYTHON) -m build --wheel --outdir .

install-package: build
	$(PIP) install $(PACKAGE)