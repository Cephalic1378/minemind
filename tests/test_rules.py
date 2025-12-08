import pytest
from minemind.core.board import Board
from minemind.core.rules import deterministic_step

def test_rules_stub_returns_list_and_not_crash():
    b = Board(9, 9, 10, seed=1337)
    ok, lost = b.open(3, 3)
    assert ok and not lost
    res = deterministic_step(b)
    # Stub returns empty list in MVP
    assert isinstance(res, list)
    for step in res:
        assert isinstance(step, (tuple, dict))
