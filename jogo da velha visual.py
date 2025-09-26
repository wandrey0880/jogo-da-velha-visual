import tkinter as tk
from tkinter import messagebox

# Setup
root = tk.Tk()
root.title("Jogo da Velha")
player = "X"
board = [["" for _ in range(3)] for _ in range(3)]
buttons = [[None]*3 for _ in range(3)]
score_x = score_o = 0
current_theme = "claro"

# Funções principais
def check_winner():
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != "":
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != "":
            return board[0][i]
    if board[0][0] == board[1][1] == board[2][2] != "":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != "":
        return board[0][2]
    return None

def check_draw():
    return all(cell != "" for row in board for cell in row)

def button_click(r, c):
    global player
    if board[r][c] == "":
        board[r][c] = player
        buttons[r][c].config(text=player, state="disabled")
        winner = check_winner()
        if winner:
            update_score(winner)
            messagebox.showinfo("Vitória", f"{winner} venceu!")
            disable_buttons()
        elif check_draw():
            messagebox.showinfo("Empate", "Deu velha!")
        else:
            player = "O" if player == "X" else "X"

def update_score(w):
    global score_x, score_o
    if w == "X": score_x += 1
    else: score_o += 1
    label_score.config(text=f"Placar - X: {score_x} | O: {score_o}")

def disable_buttons():
    for row in buttons:
        for btn in row:
            btn.config(state="disabled")

def reset_board():
    global board, player
    board = [["" for _ in range(3)] for _ in range(3)]
    player = "X"
    for i in range(3):
        for j in range(3):
            buttons[i][j].config(text="", state="normal")
    apply_theme()

def reset_score():
    global score_x, score_o
    score_x = score_o = 0
    label_score.config(text="Placar - X: 0 | O: 0")
    reset_board()

def show_credits():
    messagebox.showinfo("Créditos", "Feito por Você com Python 🐍")

# 🌙 Troca de Tema
def toggle_theme():
    global current_theme
    current_theme = "escuro" if current_theme == "claro" else "claro"
    apply_theme()

def apply_theme():
    bg = "#f0f0f0" if current_theme == "claro" else "#333333"
    fg = "#000000" if current_theme == "claro" else "#ffffff"
    btn_bg = "#ffffff" if current_theme == "claro" else "#555555"

    root.config(bg=bg)
    frame.config(bg=bg)
    btn_frame.config(bg=bg)
    label_score.config(bg=bg, fg=fg)
    for i in range(3):
        for j in range(3):
            btn = buttons[i][j]
            btn.config(bg=btn_bg, fg=fg)
    for widget in btn_frame.winfo_children():
        widget.config(bg=btn_bg, fg=fg)

# UI
frame = tk.Frame(root)
frame.pack(pady=10)
for i in range(3):
    for j in range(3):
        btn = tk.Button(frame, text="", width=6, height=3,
                        font=("Arial", 24),
                        command=lambda r=i, c=j: button_click(r, c))
        btn.grid(row=i, column=j, padx=5, pady=5)
        buttons[i][j] = btn

label_score = tk.Label(root, text="Placar - X: 0 | O: 0", font=("Arial", 14))
label_score.pack(pady=5)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="🔁 Reiniciar", width=12, command=reset_board).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="🧹 Zerar Placar", width=12, command=reset_score).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="ℹ️ Créditos", width=12, command=show_credits).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="🎨 Mudar Tema", width=12, command=toggle_theme).grid(row=0, column=3, padx=5)

apply_theme()
root.mainloop()