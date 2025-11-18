def render_board(board, reveal=False) -> str:
    W,H = board.width, board.height
    lines = []
    lines.append("   " + " ".join(f"{x:2d}" for x in range(W)))
    for y in range(H):
        row = [f"{y:2d}", " "]
        for x in range(W):
            if reveal and board.is_mine[y][x]:
                row.append(" *"); continue
            if board.is_flag[y][x]:
                row.append(" F")
            elif not board.is_open[y][x]:
                row.append(" ·")
            else:
                n = board.adj_count[y][x]
                row.append("  " if n==0 else f" {n}")
        lines.append("".join(row))
    return "\n".join(lines)

