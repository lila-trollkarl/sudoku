import tkinter as tk
import sudokuSolver as solv
from tkinter import messagebox

# create main window
root = tk.Tk()

# title and window size 
root.title("Sudoku") 
root.geometry("900x700")


# set up 9x9 grid
entries = []

for row in range(9):
    row_entries = []
    for col in range(9):
        # choose border thickness
        top = 3 if row%3 == 0 else 1
        left = 3 if col%3 == 0 else 1
        bot = 3 if row == 8 else 1
        right = 3 if col == 8 else 1

        e = tk.Entry(root, width=2, font=('Arial', 18), justify='center')
        e.grid(row=row, column=col, padx=(left, right), pady=(top, bot))
        row_entries.append(e)
    entries.append(row_entries)


# show sudoku numbers on entries grid
board = solv.generate_puzzle()

for r in range(9):
    for c in range(9):
        x = board[r][c]
        if x != 0:
            entries[r][c].insert(0, str(x))
            entries[r][c].config(state="disabled")


# get value
def get_Value():
    val = entries[0][0].get()
    print(val)


# check if user solution is correct
def check_solution():
    print(board)
    solv.solveSudoku(board)
    print(board)
    test = [[0 for x in range(9)] for x in range(9)]
    for r in range(9):
        for c in range(9):
            if not entries[r][c].get().isdigit():
                messagebox.showwarning("Please fill all empty boxes")
                return
            test[r][c] = int(entries[r][c].get())

    if test == board:
        messagebox.showinfo("Correct!")
    else:
        messagebox.showerror("Wrong!")
        for r in range(9):
            for c in range(9):
                if test[r][c] != board[r][c]:
                    entries[r][c].config(bg="red")
                    entries[r][c].after(2000, lambda e=entries[r][c]: e.config(bg="white"))


# set up button for check solution
btn = tk.Button(root, text="Check", command=check_solution)
btn.grid(row=10, column=10, pady=10)


#root.after(2000, get_Value)

# run application
root.mainloop()
