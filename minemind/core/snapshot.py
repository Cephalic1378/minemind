import json
from .board import Board

def save_snapshot(b: Board, path: str):
    data={
        "width": b.width, "height": b.height, "n_mines": b.n_mines, "seed": b.rng.seed,
        "first_click_done": b.first_click_done, "lost": b.lost,
        "is_mine": b.is_mine, "adj_count": b.adj_count,
        "is_open": b.is_open, "is_flag": b.is_flag
    }
    with open(path,"w",encoding="utf-8") as f: json.dump(data,f)

def load_snapshot(path: str) -> Board:
    with open(path,"r",encoding="utf-8") as f: d=json.load(f)
    b=Board(d["width"], d["height"], d["n_mines"], d.get("seed"))
    b.first_click_done=d["first_click_done"]; b.lost=d["lost"]
    b.is_mine=d["is_mine"]; b.adj_count=d["adj_count"]
    b.is_open=d["is_open"]; b.is_flag=d["is_flag"]
    return b

