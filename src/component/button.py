import tkinter as tk

class StylishButton(tk.Button):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, **kwargs)
        self.config(
            bg="#4A90E2",
            fg="white",
            activebackground="#85AEDD",
            activeforeground="white",
            relief=tk.FLAT,
            padx=10,
            pady=5,
            font=("Helvetica", 10)
        )
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)
        self.bind("<ButtonPress-1>", self.on_button)

    def on_enter(self, e):
        self['bg'] = self['activebackground']

    def on_leave(self, e):
        if  self['bg'] == "#DAA67D":
            self['bg'] = "#DAA67D"
        else :
            self['bg'] = "#4A90E2"

    def on_button(self, e):
        self['bg'] = "#DAA67D"
