PYTHON = python3
MAIN = fly_in.py
CONFIG = map.txt
VENV = .venv
REQUIREMENTS = requirements.txt

VENV_PYTHON = $(VENV)/bin/python

install:
	$(PYTHON) -m venv $(VENV)
	$(VENV_PYTHON) -m pip install flake8 mypy -r $(REQUIREMENTS)
	@echo "Virtual environment ready."
	@echo "You could activate it manually with: source $(VENV)/bin/activate"

run:
	$(VENV_PYTHON) $(MAIN) $(CONFIG)

debug:
	$(VENV_PYTHON) -m pdb $(MAIN) $(CONFIG)

clean:
	rm -rf __pycache__  ./models/__pycache__ .mypy_cache build *.egg-info $(VENV)

lint:
	$(VENV_PYTHON) -m flake8 $(MAIN)
	$(VENV_PYTHON) -m mypy --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs $(MAIN)

lint-strict:
	$(VENV_PYTHON) -m flake8 $(MAIN)
	$(VENV_PYTHON) -m mypy --strict $(MAIN)

.PHONY: install run debug clean lint lint-strict
