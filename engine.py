def get_moves(board, r, c):
    piece = board.get_piece(r, c)
    moves = []

    if piece.lower() == "p":
        direction = -1 if piece.isupper() else 1
        if board.in_bounds(r+direction, c) and board.get_piece(r+direction, c) == ".":
            moves.append((r+direction, c))

    if piece.lower() == "n":
        for dr, dc in [(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]:
            nr, nc = r+dr, c+dc
            if board.in_bounds(nr, nc):
                moves.append((nr, nc))

    if piece.lower() == "k":
        for dr in [-1,0,1]:
            for dc in [-1,0,1]:
                nr, nc = r+dr, c+dc
                if board.in_bounds(nr, nc):
                    moves.append((nr, nc))

    return moves


def is_check(board, white=True):
    king = "K" if white else "k"

    for r in range(8):
        for c in range(8):
            if board.board[r][c] == king:
                kr, kc = r, c

    for r in range(8):
        for c in range(8):
            p = board.board[r][c]
            if p != "." and (p.islower() if white else p.isupper()):
                for m in get_moves(board, r, c):
                    if m == (kr, kc):
                        return True
    return False


def legal_moves(board, r, c):
    moves = []
    for mr, mc in get_moves(board, r, c):
        new_board = board.copy()
        new_board.move(r, c, mr, mc)
        if not is_check(new_board, board.turn == "white"):
            moves.append((mr, mc))
    return moves