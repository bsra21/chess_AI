import tkinter as tk
from tkinter import ttk
import chess
import chess.engine
import os
import socket
import threading
from PIL import Image, ImageTk

# --- AYARLAR ---
TILE = 80
WIDTH = 900
HEIGHT = 640
import sys
import os

if getattr(sys, 'frozen', False):
    base_dir = sys._MEIPASS
else:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
engine_path = os.path.join(base_dir, "stockfish-windows-x86-64-avx2.exe")
engine = chess.engine.SimpleEngine.popen_uci(engine_path)

board = chess.Board()

# --- NETWORK ---
class Network:
    def __init__(self, host=None):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        if host:
            self.sock.connect((host, 5555))
        else:
            self.sock.bind(("0.0.0.0", 5555))
            self.sock.listen(1)
            self.sock, _ = self.sock.accept()

    def send(self, move):
        self.sock.send(move.encode())

    def receive(self):
        return self.sock.recv(1024).decode()

# --- GUI ---
root = tk.Tk()
root.title("Chess PRO")

canvas = tk.Canvas(root, width=640, height=640)
canvas.grid(row=0, column=0)

right_frame = tk.Frame(root)
right_frame.grid(row=0, column=1, sticky="n")

move_list = tk.Text(right_frame, width=25, height=30)
move_list.pack()

eval_bar = tk.Canvas(right_frame, width=40, height=300, bg="black")
eval_bar.pack(pady=10)

# --- PNG LOAD ---
piece_images = {}
for p in ["wp","wr","wn","wb","wq","wk","bp","br","bn","bb","bq","bk"]:
    img = Image.open(os.path.join(base_dir, "pieces", f"{p}.png"))
    img = img.resize((60,60))
    piece_images[p] = ImageTk.PhotoImage(img)

def get_piece_image(piece):
    color = "w" if piece.color else "b"
    return piece_images[color + piece.symbol().lower()]

dragging = None
start_sq = None
legal_moves = []
history = []

# --- DRAW ---
def draw():
    canvas.delete("all")

    for r in range(8):
        for c in range(8):
            color = "#EEEED2" if (r+c)%2==0 else "#769656"
            canvas.create_rectangle(c*TILE, r*TILE, (c+1)*TILE, (r+1)*TILE, fill=color)

    for m in legal_moves:
        c = chess.square_file(m.to_square)
        r = 7 - chess.square_rank(m.to_square)
        canvas.create_oval(c*TILE+30, r*TILE+30, c*TILE+50, r*TILE+50, fill="green")

    for sq in chess.SQUARES:
        p = board.piece_at(sq)
        if p:
            c = chess.square_file(sq)
            r = 7 - chess.square_rank(sq)
            if sq != start_sq:
                canvas.create_image(c*TILE+40, r*TILE+40, image=get_piece_image(p))

    if dragging:
        x, y = canvas.winfo_pointerx()-canvas.winfo_rootx(), canvas.winfo_pointery()-canvas.winfo_rooty()
        canvas.create_image(x, y, image=get_piece_image(dragging))

# --- EVENTS ---
def get_square(e):
    return chess.square(e.x//TILE, 7-(e.y//TILE))

def press(e):
    global dragging, start_sq, legal_moves
    sq = get_square(e)
    p = board.piece_at(sq)
    if p and p.color == board.turn:
        dragging = p
        start_sq = sq
        legal_moves = [m for m in board.legal_moves if m.from_square == sq]
    draw()

def drag(e):
    if dragging:
        draw()

def release(e):
    global dragging, start_sq, legal_moves

    if dragging:
        sq = get_square(e)
        move = chess.Move(start_sq, sq)

        if move in board.legal_moves:
            board.push(move)
            history.append(move.uci())
            move_list.insert(tk.END, move.uci()+"\n")

            # AI
            result = engine.play(board, chess.engine.Limit(time=0.2))
            board.push(result.move)
            history.append(result.move.uci())
            move_list.insert(tk.END, result.move.uci()+"\n")

            update_eval()

    dragging = None
    start_sq = None
    legal_moves = []
    draw()

canvas.bind("<ButtonPress-1>", press)
canvas.bind("<B1-Motion>", drag)
canvas.bind("<ButtonRelease-1>", release)

# --- EVALUATION ---
def update_eval():
    info = engine.analyse(board, chess.engine.Limit(time=0.1))
    score = info["score"].white().score(mate_score=10000)

    eval_bar.delete("all")

    if score is None:
        return

    normalized = max(min(score,1000),-1000)
    height = 300*(normalized+1000)/2000

    eval_bar.create_rectangle(0, 300-height, 40, 300, fill="white")

# --- START ---
draw()
root.mainloop()