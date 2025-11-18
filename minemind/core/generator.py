from .rng import RNG

def neighbors(W,H,x,y):
    for dy in (-1,0,1):
        for dx in (-1,0,1):
            if dx==0 and dy==0: continue
            nx,ny=x+dx,y+dy
            if 0<=nx<W and 0<=ny<H:
                yield nx,ny

def place_mines_first_click_safe(W,H,M,sx,sy,rng:RNG):
    forb={(sx,sy), *list(neighbors(W,H,sx,sy))}
    cells=[(x,y) for y in range(H) for x in range(W) if (x,y) not in forb]
    if M>len(cells): raise ValueError("Too many mines for first-click safety.")
    chosen=set(rng.sample(cells,M))
    is_mine=[[ (x,y) in chosen for x in range(W)] for y in range(H)]
    adj=[[0]*W for _ in range(H)]
    for (mx,my) in chosen:
        for nx,ny in neighbors(W,H,mx,my):
            adj[ny][nx]+=1
    return is_mine, adj
