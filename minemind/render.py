CELL = 3  # width of each column (chars)

def _cell(text: str) -> str:
    # Center inside a fixed-width cell
    return f"{text:^{CELL}}"

def render_board(board, reveal: bool = False) -> str:
    """
    ASCII-only renderer with strict fixed-width cells.
    Symbols:
      '.' = hidden, 'F' = flag, '*' = mine (reveal mode), ' ' (blank) = opened zero.
    """
    W, H = board.width, board.height
    lines = []

    # Column header
    header = " " * (CELL) + "".join(_cell(str(x)) for x in range(W))
    lines.append(header)

    # Rows
    for y in range(H):
        row = [_cell(str(y))]  # row index in first cell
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
            row.append(_cell(ch))
        lines.append("".join(row))

    return "\n".join(lines)
