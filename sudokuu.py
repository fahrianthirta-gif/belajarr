#sudokuuu
import tkinter as tk
from tkinter import messagebox

board = [
    [5, 3, 4, 7, 7, 0, 0, 0, 0],
    [6, 0, 2, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],

    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],

    [0, 6, 0, 0, 0, 9, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Python GUI")
        self.cells = {}
        self.create_widgets()

    def create_widgets(self):
        frame = tk.Frame(self.root)
        frame.pack()

        for row in range(9):
            for col in range(9):
                value = board[row][col]
                e = tk.Entry(frame, width=2, font=('Arial', 24), justify='center')
                e.grid(row=row, column=col, padx=1, pady=1)

                if value != 0:
                    e.insert(0, str(value))
                    e.config(state='disabled', disabledforeground='blue')
                else:
                    e.bind('<KeyRelease>', self.validate_input)

                self.cells[(row, col)] = e

        for i in range(10):
            weight = 2 if i % 3 == 0 else 1
            frame.grid_rowconfigure(i, minsize=40, weight=weight)
            frame.grid_columnconfigure(i, minsize=40, weight=weight)

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        btn_check = tk.Button(btn_frame, text="Cek Jawaban", command=self.check_solution)
        btn_check.grid(row=0, column=0, padx=5)

        btn_reset = tk.Button(btn_frame, text="Reset", command=self.reset_board)
        btn_reset.grid(row=0, column=1, padx=5)

    def validate_input(self, event):
        widget = event.widget
        val = widget.get()
        if val == '':
            return
        if len(val) > 1 or val not in '123456789':
            widget.delete(0, tk.END)

    def check_solution(self):
        user_board = []
        for row in range(9):
            current_row = []
            for col in range(9):
                e = self.cells[(row, col)]
                val = e.get()
                if val == '' or not val.isdigit():
                    messagebox.showerror("Error", "Semua kotak harus diisi angka 1-9")
                    return
                current_row.append(int(val))
            user_board.append(current_row)

        if self.is_valid_board(user_board):
            messagebox.showinfo("Sukses", "Selamat! Sudoku benar.")
        else:
            messagebox.showerror("Salah", "Ada kesalahan di Sudoku.")

    def is_valid_board(self, board):
        for row in board:
            if not self.is_unique(row):
                return False
        for col in range(9):
            column = [board[row][col] for row in range(9)]
            if not self.is_unique(column):
                return False
        for box_row in range(3):
            for box_col in range(3):
                box = []
                for r in range(box_row*3, box_row*3 + 3):
                    for c in range(box_col*3, box_col*3 + 3):
                        box.append(board[r][c])
                if not self.is_unique(box):
                    return False
        return True

    def is_unique(self, nums):
        nums = [n for n in nums if n != 0]
        return len(nums) == len(set(nums))

    def reset_board(self):
        for (row, col), e in self.cells.items():
            if e['state'] == 'normal':
                e.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    root.mainloop()
