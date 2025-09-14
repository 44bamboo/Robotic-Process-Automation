import tkinter as tk

class FolderWindow(tk.Toplevel):
    def __init__(self, root):
        self.root = root
        self.root.title("フォルダ操作")
        self.root.geometry("300x400")
        self.root.resizable(False, False)


