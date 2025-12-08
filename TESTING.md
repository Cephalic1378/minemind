# (recommended) create & activate a venv, then:
pip install -U pip pytest

# run all tests
pytest -q

# show progress/prints
pytest -q -s

# run a single file
pytest tests/test_board.py -q

# run tests matching a keyword (e.g., “frontier”)
pytest -k frontier -q

# stop after first failure
pytest -x

# show full trace on failure
pytest -q -vv --maxfail=1
