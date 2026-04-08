import tkinter as tk
from board import Board
from engine import legal_moves
from ai import ai_move

TILE = 80

class Game:
    def __init__(self):
        self.board = Board()
        self.selected = None

        self.root = tk.Tk()
        self.canvas = tk.Canvas(self.root, width=640, height=640)
        self.canvas.pack()

        self.canvas.bind("<Button-1>", self.click)
        self.draw()

        self.root.mainloop()

    def draw(self):
        self.canvas.delete("all")
        for r in range(8):
            for c in range(8):
                color = "#EEEED2" if (r+c)%2==0 else "#769656"
                self.canvas.create_rectangle(c*TILE, r*TILE, (c+1)*TILE, (r+1)*TILE, fill=color)

                p = self.board.board[r][c]
                if p != ".":
                    self.canvas.create_text(c*TILE+40, r*TILE+40, text=p, font=("Arial", 24))

    def click(self, e):
        r, c = e.y//TILE, e.x//TILE

        if self.selected:
            r1, c1 = self.selected
            moves = legal_moves(self.board, r1, c1)

            if (r, c) in moves:
                self.board.move(r1, c1, r, c)

                # AI hamlesi
                move = ai_move(self.board)
                if move:
                    self.board.move(*move)

            self.selected = None
        else:
            self.selected = (r, c)

        self.draw()