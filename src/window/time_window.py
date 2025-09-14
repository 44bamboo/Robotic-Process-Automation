import tkinter as tk

class TimeWindow(tk.Toplevel):
    def __init__(self, root):
        self.root = root
        self.root.title("時間操作")
        self.root.geometry("300x400")
        self.root.resizable(False, False)


