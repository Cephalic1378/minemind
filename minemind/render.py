def render_board(board, reveal=False) -> str:
    """
    ASCII-only renderer with fixed 2-char cells.
    Symbols:
      '.' = hidden, 'F' = flag, '*' = mine (reveal mode), ' ' = opened zero.
    """
    W, H = board.width, board.height

    def cell(ch: str) -> str:
        # right-align into 2 columns so headers/rows line up
        return f"{ch:>2}"

    lines = []
    # column header
    lines.append("   " + "".join(cell(x) for x in range(W)))

    for y in range(H):
        row = [f"{y:>2} "]  # row index + a space
        for x in range(W):
            if reveal and board.is_mine[y][x]:
                ch = "*"
            elif board.is_flag[y][x]:
                ch = "F"
            elif not board.is_open[y][x]:
                ch = "."
            else:
                n = board.adj_count[y][x]
                ch = " " if n == 0 else str(n)
            row.append(cell(ch))
        lines.append("".join(row))
    return "\n".join(lines)
