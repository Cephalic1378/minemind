from minemind.core.board import Board

def test_first_click_safe():
    b=Board(9,9,10,seed=123)
    ok,lost=b.open(4,4)
    assert ok and not lost
    assert not b.is_mine[4][4]
    for dy in (-1,0,1):
        for dx in (-1,0,1):
            if dx==0 and dy==0: continue
            x,y=4+dx,4+dy
            assert not b.is_mine[y][x]
