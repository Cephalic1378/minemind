import pytest
from minemind.core.board import Board
from minemind.core.frontier import extract_frontier

def test_frontier_stub_returns_list_and_not_crash():
    b = Board(9, 9, 10, seed=42)
    ok, lost = b.open(4, 4)   # first-click safe region
    assert ok and not lost
    res = extract_frontier(b)
    assert isinstance(res, list)
    # For the stub MVP we accept empty frontier; just ensure elements (if any) are tuples or dicts later
    for item in res:
        assert isinstance(item, (tuple, dict))
