import tkinter as tk
from tkinter import ttk
import ctypes
import pyautogui
import time
from pynput import keyboard
from pynput.keyboard import Key, Listener

class KeyboardWindow(tk.Toplevel):
    def __init__(self, root, main_root, sidebar):
        self.key = ""
        self.main_root = main_root
        self.sidebar = sidebar
        self.root = root
        self.root.title("キーボード操作")
        self.root.iconbitmap("../data\キーボード.ico") 
        self.root.geometry("320x200")
        self.root.resizable(False, False)

        # Frame1 ------------------------------------------------------------------------------
        self.frame1 = tk.Frame(self.root, bg="#9A9EA1")
        self.frame1.pack(side="top", fill="x")
        self.explanation1 = tk.Label(self.frame1, text= "挿入したいキーアクションを選択し", anchor="w", font=("メイリオ", "11", "normal"), bg="#9A9EA1")
        self.explanation2 = tk.Label(self.frame1, text= "任意のキーボードのボタンを入力します", anchor="w", font=("メイリオ", "11", "normal"), bg="#9A9EA1")
        self.explanation1.pack(side="top", fill="x")
        self.explanation2.pack(side="top", fill="x")


        # Frame2 ------------------------------------------------------------------------------
        self.frame2 = tk.Frame(self.root)
        self.frame2.pack(side="top", fill="x",pady=5)
        self.labelX = tk.Label(self.frame2, text="キーボードアクションを選択", font=("メイリオ", "10", "normal"))
        self.labelX.pack(side="left", padx=10)

        # 選択肢のリスト
        options = ["キーボタンクリック", "キーボタンリック-down", "キーボタンクリック-up"]

        # Comboboxの作成
        self.combobox = ttk.Combobox(self.frame2, values=options, state="readonly")  # state="readonly"で入力を制限
        self.combobox.set("選択してください")  # 初期値を設定
        self.combobox.pack(side="left", padx=10)

        # Frame3 ------------------------------------------------------------------------------
        self.frame3 = tk.Frame(self.root)
        self.frame3.pack(side="top", fill="x",pady=5)

        self.label_key = tk.Label(self.frame3, text="実行キー", font=("メイリオ", "10", "normal"))
        self.label_key.pack(side="left", padx=10)
        
        self.txt_key = ttk.Entry(self.frame3, width=10)
        self.txt_key.pack(side="left", padx=10)

        # Frame4 ------------------------------------------------------------------------------
        self.frame4 = tk.Frame(self.root)
        self.frame4.pack(side="top", fill="x", pady=15)

        self.button1 = tk.Button(self.frame4, text="キーを選択", command=self.SelectCoordinates)
        self.button1.pack(side="left", padx=20)

        self.button2 = tk.Button(self.frame4, text="挿入", command=self.SendValue)
        self.button2.pack(side="left",  padx=20)

        self.button3 = tk.Button(self.frame4, text="キャンセル", command=self.root.destroy)
        self.button3.pack(side="left",  padx=20)

        self.listener = None


    def on_press(self, Key):
        try:
            self.key =str(Key)
            if  "'" in self.key:
                self.key = self.key.replace("'", "")
            if  "Key." in self.key:
                self.key = self.key.replace("Key.", "")

            self.txt_key.delete(0,tk.END)
            self.txt_key.insert(0,str(self.key))
        except AttributeError:
            pass

        if self.listener:
            self.listener.stop()
            self.listener = None
        
            self.main_root.deiconify()
            self.root.deiconify()
        
    def SelectCoordinates(self):
        # ウィンドウを最小化fdgdgfxd
        self.main_root.iconify()
        self.root.iconify()

        self.listener = keyboard.Listener(on_press=self.on_press)
        self.listener.start()


    def SendValue(self):
        # 親ウィンドウのメソッドを呼び出して値を渡す
        value = [[self.combobox.get(), self.key ]]
        self.sidebar.GetValue(value)
        self.root.destroy()  # 子ウィンドウを閉じる
