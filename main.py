from tkinter import *
from game import TicTacToeGame
import settings

root = Tk()
root.title("Tic Tac Toe")

game = TicTacToeGame()
buttons = []

def click(index):
    if game.make_move(index):
        buttons[index]["text"] = game.current_player

        winner = game.check_winner()
        if winner:
            print("Winner:", winner)
            return

        if game.is_draw():
            print("Draw!")
            return

        game.switch_player()

# Create buttons
for i in range(9):
    btn = Button(root, text="", width=10, height=3,
                 command=lambda i=i: click(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

root.mainloop()