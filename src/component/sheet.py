from tksheet import Sheet
import tkinter as tk
class ExcelSheet(tk.Frame):
    def __init__(self, root, width=50, height=50):
        self.root = root
        self.frame = tk.Frame(self.root)
        self.frame .pack(side="left", fill="y")
        self.frame.grid_columnconfigure(0, weight = 1)
        self.frame.grid_rowconfigure(0, weight = 1)
        self.sheet = Sheet(self.frame,data = [["" for c in range(50)] for r in range(50)])
