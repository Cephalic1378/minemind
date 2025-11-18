# If you used option A
pip install -e .
pytest -q

# If you used option B
PYTHONPATH=. pytest -q
