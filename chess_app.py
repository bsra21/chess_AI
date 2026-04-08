import tkinter as tk

# Tahta boyutu
SIZE = 8
TILE = 80

# Taş sembolleri (Unicode)
pieces = {
    "r": "♜", "n": "♞", "b": "♝", "q": "♛", "k": "♚", "p": "♟",
    "R": "♖", "N": "♘", "B": "♗", "Q": "♕", "K": "♔", "P": "♙"
}

# Başlangıç tahtası
board = [
    list("rnbqkbnr"),
    list("pppppppp"),
    list("........"),
    list("........"),
    list("........"),
    list("........"),
    list("PPPPPPPP"),
    list("RNBQKBNR"),
]

selected = None

root = tk.Tk()
root.title("Satranç")

canvas = tk.Canvas(root, width=SIZE*TILE, height=SIZE*TILE)
canvas.pack()


def draw_board():
    canvas.delete("all")
    for row in range(SIZE):
        for col in range(SIZE):
            x1 = col * TILE
            y1 = row * TILE
            x2 = x1 + TILE
            y2 = y1 + TILE

            color = "#EEEED2" if (row + col) % 2 == 0 else "#769656"
            canvas.create_rectangle(x1, y1, x2, y2, fill=color)

            piece = board[row][col]
            if piece != ".":
                canvas.create_text(
                    x1 + TILE/2,
                    y1 + TILE/2,
                    text=pieces[piece],
                    font=("Arial", 36)
                )


def on_click(event):
    global selected

    col = event.x // TILE
    row = event.y // TILE

    if selected is None:
        if board[row][col] != ".":
            selected = (row, col)
    else:
        r1, c1 = selected
        r2, c2 = row, col

        # Basit hareket (kuralsız)
        board[r2][c2] = board[r1][c1]
        board[r1][c1] = "."

        selected = None
        draw_board()


canvas.bind("<Button-1>", on_click)

draw_board()
root.mainloop()