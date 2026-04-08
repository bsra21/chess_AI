import random
from engine import legal_moves

def evaluate(board):
    score = 0
    values = {"p":1,"n":3,"b":3,"r":5,"q":9,"k":100}
    for row in board.board:
        for p in row:
            if p != ".":
                val = values[p.lower()]
                score += val if p.isupper() else -val
    return score


def get_all_moves(board):
    moves = []
    for r in range(8):
        for c in range(8):
            p = board.board[r][c]
            if p != ".":
                if (board.turn == "white" and p.isupper()) or (board.turn == "black" and p.islower()):
                    for m in legal_moves(board, r, c):
                        moves.append((r, c, m[0], m[1]))
    return moves


def ai_move(board):
    moves = get_all_moves(board)
    best = None
    best_score = -9999 if board.turn == "white" else 9999

    for move in moves:
        new_board = board.copy()
        new_board.move(*move)
        score = evaluate(new_board)

        if board.turn == "white":
            if score > best_score:
                best_score = score
                best = move
        else:
            if score < best_score:
                best_score = score
                best = move

    return best if best else random.choice(moves)