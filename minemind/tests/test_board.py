from minemind.core.board import Board

def test_flood_zero_region():
    b=Board(9,9,10,seed=42)
    ok,lost=b.open(4,4)
    assert ok and not lost
    total_open=sum(sum(1 for c in row if c) for row in b.is_open)
    assert total_open>=1
