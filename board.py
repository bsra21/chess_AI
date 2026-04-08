class Board:
    def __init__(self):
        self.board = [
            list("rnbqkbnr"),
            list("pppppppp"),
            list("........"),
            list("........"),
            list("........"),
            list("........"),
            list("PPPPPPPP"),
            list("RNBQKBNR"),
        ]
        self.turn = "white"

    def is_white(self, p):
        return p.isupper()

    def is_black(self, p):
        return p.islower()

    def in_bounds(self, r, c):
        return 0 <= r < 8 and 0 <= c < 8

    def get_piece(self, r, c):
        return self.board[r][c]

    def move(self, r1, c1, r2, c2):
        piece = self.board[r1][c1]
        self.board[r2][c2] = piece
        self.board[r1][c1] = "."
        self.turn = "black" if self.turn == "white" else "white"

    def copy(self):
        new = Board()
        new.board = [row[:] for row in self.board]
        new.turn = self.turn
        return new