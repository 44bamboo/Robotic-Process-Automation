import tkinter as tk
from tkinter import ttk
import ctypes
import pyautogui

class MouseWindow(tk.Toplevel):
    def __init__(self, root, main_root, sidebar):
        self.x_coordinates = 0
        self.y_coordinates = 0
        self.main_root = main_root
        self.sidebar = sidebar
        self.root = root
        self.root.title("マウス操作")
        self.root.iconbitmap("../data\マウス.ico") 
        self.root.geometry("320x200")
        self.root.resizable(False, False)

        self.frame1 = tk.Frame(self.root, bg="#9A9EA1")
        self.frame1.pack(side="top", fill="x")

        self.explanation1 = tk.Label(self.frame1, text= "挿入したいマウスアクションを選択し", anchor="w", font=("メイリオ", "11", "normal"), bg="#9A9EA1")
        self.explanation2 = tk.Label(self.frame1, text= "カーソルの座標を入力します", anchor="w", font=("メイリオ", "11", "normal"), bg="#9A9EA1")
        self.explanation1.pack(side="top", fill="x")
        self.explanation2.pack(side="top", fill="x")

        self.frame2 = tk.Frame(self.root)
        self.frame2.pack(side="top", fill="x",pady=5)

        
        self.labelX = tk.Label(self.frame2, text="マウスアクションを選択", font=("メイリオ", "10", "normal"))
        self.labelX.pack(side="left", padx=10)

        # 選択肢のリスト
        options = ["マウス移動",  "マウス右クリック", "マウス左クリック", "マウス中央クリック", 
                   "マウススクロール-down", "マウススクロール-up"]

        # Comboboxの作成
        self.combobox = ttk.Combobox(self.frame2, values=options, state="readonly")  # state="readonly"で入力を制限
        self.combobox.set("選択してください")  # 初期値を設定
        self.combobox.pack(side="left", padx=10)

        self.frame3 = tk.Frame(self.root)
        self.frame3.pack(side="top", fill="x",pady=5)

        self.labelX = tk.Label(self.frame3, text="X座標", font=("メイリオ", "10", "normal"))
        self.labelX.pack(side="left", padx=10)
        
        self.txtX = ttk.Entry(self.frame3, width=10)
        self.txtX.pack(side="left", padx=10)

        self.labelY = tk.Label(self.frame3, text="Y座標", font=("メイリオ", "10", "normal"))
        self.labelY.pack(side="left", padx=10)

        self.txtY = ttk.Entry(self.frame3, width=10)
        self.txtY.pack(side="left", padx=10)

        self.frame4 = tk.Frame(self.root)
        self.frame4.pack(side="top", fill="x", pady=15)

        self.button1 = tk.Button(self.frame4, text="座標を選択", command=self.SelectCoordinates)
        self.button1.pack(side="left", padx=20)

        self.button2 = tk.Button(self.frame4, text="挿入", command=self.SendValue)
        self.button2.pack(side="left",  padx=20)

        self.button3 = tk.Button(self.frame4, text="キャンセル", command=self.root.destroy)
        self.button3.pack(side="left",  padx=20)
        
    def SelectCoordinates(self):
        # ウィンドウを最小化
        self.main_root.iconify()
        self.root.iconify()
        while True:
            if ctypes.windll.user32.GetAsyncKeyState(0x01) == 0x8000:
                self.x_coordinates, self.y_coordinates = pyautogui.position()

                self.txtX.delete(0,tk.END)
                self.txtX.insert(0,str(self.x_coordinates))
                self.txtY.delete(0,tk.END)
                self.txtY.insert(0,str(self.y_coordinates))

                break

        self.root.deiconify()
        self.main_root.deiconify()

    def SendValue(self):
        # 親ウィンドウのメソッドを呼び出して値を渡す
        value = [[self.combobox.get(), self.txtX.get(),self.txtY.get() ]]
        self.sidebar.GetValue(value)
        self.root.destroy()  # 子ウィンドウを閉じる
