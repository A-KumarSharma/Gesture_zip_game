import tkinter as tk
from tkinter import messagebox
import random

class GridGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Zip Puzzle Game")
        self.master.configure(bg='#2c3e50')
        
        self.grid_size = 3
        self.numbers = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]  # 0 = empty space
        self.moves = 0
        
        self.create_ui()
        self.shuffle_puzzle()
    
    def create_ui(self):
        # Title
        title = tk.Label(self.master, text="Zip Puzzle Game", font=("Arial", 20, "bold"), 
                        fg='white', bg='#2c3e50')
        title.grid(row=0, column=0, columnspan=3, pady=10)
        
        # Moves counter
        self.moves_label = tk.Label(self.master, text=f"Moves: {self.moves}", 
                                   font=("Arial", 14), fg='white', bg='#2c3e50')
        self.moves_label.grid(row=1, column=0, columnspan=3, pady=5)
        
        self.create_grid()
        self.create_buttons()
    
    def create_grid(self):
        self.buttons = []
        for i in range(self.grid_size):
            row = []
            for j in range(self.grid_size):
                if self.numbers[i][j] == 0:
                    button = tk.Button(self.master, text="", width=8, height=4,
                                     font=("Arial", 16, "bold"), bg='#34495e', 
                                     relief=tk.FLAT, state=tk.DISABLED)
                else:
                    button = tk.Button(self.master, text=str(self.numbers[i][j]), 
                                     width=8, height=4, font=("Arial", 16, "bold"),
                                     bg='#3498db', fg='white', relief=tk.RAISED,
                                     command=lambda x=i, y=j: self.cell_clicked(x, y))
                button.grid(row=i+2, column=j, padx=2, pady=2)
                row.append(button)
            self.buttons.append(row)
        
    def create_buttons(self):
        btn_frame = tk.Frame(self.master, bg='#2c3e50')
        btn_frame.grid(row=5, column=0, columnspan=3, pady=10)
        
        shuffle_btn = tk.Button(btn_frame, text="Shuffle", command=self.shuffle_puzzle,
                               font=("Arial", 12), bg='#e67e22', fg='white', padx=10)
        shuffle_btn.pack(side=tk.LEFT, padx=5)
        
        new_game_btn = tk.Button(btn_frame, text="New Game", command=self.new_game,
                                font=("Arial", 12), bg='#27ae60', fg='white', padx=10)
        new_game_btn.pack(side=tk.LEFT, padx=5)
        
    def cell_clicked(self, x, y):
        if self.can_move(x, y):
            self.move_tile(x, y)
            self.moves += 1
            self.moves_label.config(text=f"Moves: {self.moves}")
            
            if self.is_solved():
                messagebox.showinfo("Winner!", f"Congratulations! You solved it in {self.moves} moves!")
                self.new_game()
    
    def can_move(self, x, y):
        empty_x, empty_y = self.find_empty()
        return (abs(x - empty_x) == 1 and y == empty_y) or (abs(y - empty_y) == 1 and x == empty_x)
    
    def move_tile(self, x, y):
        empty_x, empty_y = self.find_empty()
        
        # Swap tile with empty space
        self.numbers[empty_x][empty_y] = self.numbers[x][y]
        self.numbers[x][y] = 0
        
        # Update buttons
        self.buttons[empty_x][empty_y].config(text=str(self.numbers[empty_x][empty_y]),
                                             bg='#3498db', fg='white', relief=tk.RAISED, state=tk.NORMAL)
        self.buttons[x][y].config(text="", bg='#34495e', relief=tk.FLAT, state=tk.DISABLED)
    
    def find_empty(self):
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                if self.numbers[i][j] == 0:
                    return i, j
    
    def is_solved(self):
        expected = 1
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                if i == 2 and j == 2:  # Last position should be empty
                    return self.numbers[i][j] == 0
                if self.numbers[i][j] != expected:
                    return False
                expected += 1
        return True
    
    def shuffle_puzzle(self):
        # Perform random valid moves to shuffle
        for _ in range(200):
            empty_x, empty_y = self.find_empty()
            moves = []
            
            for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
                nx, ny = empty_x + dx, empty_y + dy
                if 0 <= nx < self.grid_size and 0 <= ny < self.grid_size:
                    moves.append((nx, ny))
            
            if moves:
                move_x, move_y = random.choice(moves)
                self.numbers[empty_x][empty_y] = self.numbers[move_x][move_y]
                self.numbers[move_x][move_y] = 0
        
        self.create_grid()
    
    def new_game(self):
        self.moves = 0
        self.moves_label.config(text=f"Moves: {self.moves}")
        self.shuffle_puzzle()
    
    def gesture_click(self, grid_x, grid_y):
        """Called by gesture controller"""
        if 0 <= grid_x < self.grid_size and 0 <= grid_y < self.grid_size:
            if self.numbers[grid_x][grid_y] != 0:  # Don't click empty space
                self.cell_clicked(grid_x, grid_y)

if __name__ == "__main__":
    root = tk.Tk()
    game = GridGame(root)
    root.mainloop()
