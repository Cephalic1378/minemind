from collections import deque
from .rng import RNG
from .generator import place_mines_first_click_safe, neighbors

class Board:
    def __init__(self, width:int, height:int, n_mines:int, seed:int|None=None):
        if width<=0 or height<=0 or n_mines<0 or n_mines>=width*height:
            raise ValueError("invalid params")
        self.width,self.height,self.n_mines=width,height,n_mines
        self.rng=RNG(seed)
        self.is_mine=[[False]*width for _ in range(height)]
        self.adj_count=[[0]*width for _ in range(height)]
        self.is_open=[[False]*width for _ in range(height)]
        self.is_flag=[[False]*width for _ in range(height)]
        self.first_click_done=False
        self.lost=False

    def in_bounds(self,x,y): return 0<=x<self.width and 0<=y<self.height

    def open(self,x,y):
        if not self.in_bounds(x,y): return False, False
        if self.is_open[y][x] or self.is_flag[y][x]: return True, False
        if not self.first_click_done:
            self.is_mine, self.adj_count = place_mines_first_click_safe(self.width,self.height,self.n_mines,x,y,self.rng)
            self.first_click_done=True
        if self.is_mine[y][x]:
            self.is_open[y][x]=True; self.lost=True; return True, True
        self._flood_open(x,y)
        return True, False

    def toggle_flag(self,x,y):
        if not self.in_bounds(x,y) or self.is_open[y][x]: return
        self.is_flag[y][x]=not self.is_flag[y][x]

    def chord(self,x,y):
        if not self.in_bounds(x,y) or not self.is_open[y][x]:
            raise ValueError("chord requires an open numbered cell")
        n=self.adj_count[y][x]
        if n==0: return 0, False
        unknown=[]; flagged=0
        for nx,ny in neighbors(self.width,self.height,x,y):
            if self.is_flag[ny][nx]: flagged+=1
            elif not self.is_open[ny][nx]: unknown.append((nx,ny))
        if flagged!=n: raise ValueError("flags around do not match number")
        changed=0
        for (nx,ny) in unknown:
            ok,lost=self.open(nx,ny)
            if lost: return changed, True
            if ok: changed+=1
        return changed, False

    def _flood_open(self,sx,sy):
        dq=deque([(sx,sy)])
        while dq:
            x,y=dq.popleft()
            if self.is_open[y][x]: continue
            self.is_open[y][x]=True
            if self.adj_count[y][x]==0:
                for nx,ny in neighbors(self.width,self.height,x,y):
                    if not self.is_open[ny][nx] and not self.is_flag[ny][nx] and not self.is_mine[ny][nx]:
                        dq.append((nx,ny))
    # -------------------- persistence --------------------

    def to_snapshot(self) -> dict:
        """
        Serialize the current board to a JSON-safe dict.
        Only uses plain Python lists so json.dumps() works.
        """
        return {
            "version": 1,
            "w": self.width,
            "h": self.height,
            "n_mines": self.n_mines,
            "seed": getattr(self.rng, "seed", None),
            "first_click_done": self.first_click_done,
            "lost": self.lost,
            # grids (copy to avoid aliasing)
            "is_mine":   [row[:] for row in self.is_mine],
            "adj_count": [row[:] for row in self.adj_count],
            "is_open":   [row[:] for row in self.is_open],
            "is_flag":   [row[:] for row in self.is_flag],
        }

    @classmethod
    def from_snapshot(cls, snap: dict) -> "Board":
        """
        Re-create a Board from to_snapshot() output WITHOUT regenerating mines.
        Bypasses __init__ so nothing random happens.
        """
        self = cls.__new__(cls)  # do not call __init__
        # core scalars
        self.width  = snap["w"]
        self.height = snap["h"]
        self.n_mines = snap["n_mines"]
        # RNG (seed kept for consistency; not needed after first click)
        seed = snap.get("seed", None)
        self.rng = RNG(seed)
        # state flags
        self.first_click_done = snap.get("first_click_done", True)
        self.lost = snap.get("lost", False)
        # grids (deep copies)
        self.is_mine   = [row[:] for row in snap["is_mine"]]
        self.adj_count = [row[:] for row in snap["adj_count"]]
        self.is_open   = [row[:] for row in snap["is_open"]]
        self.is_flag   = [row[:] for row in snap["is_flag"]]
        return self
