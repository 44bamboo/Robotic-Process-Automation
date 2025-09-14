
from component.button import StylishButton
from window.mouse_window import MouseWindow
from window.keyboard_window import KeyboardWindow
from window.folder_window import FolderWindow
from window.time_window import TimeWindow
import pyautogui
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tksheet import Sheet

class ResizableSidebar(tk.Frame):
    def __init__(self, root, width=250, min_width=200, max_width=400):
        super().__init__(root)
        self.main_width = 1800
        self.main_height = 1080
        self.root = root
        self.width = width
        self.min_width = min_width
        self.max_width = max_width
        self.is_expanded = True

        self.pack(fill="both", expand=True)

        self.sidebar_container = tk.Frame(self)
        self.sidebar_container.pack(side="left", fill="y")

        self.sidebar = tk.Frame(self.sidebar_container, bg="#F0F4F8", width=self.width)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.sash = tk.Frame(self.sidebar_container, width=5, cursor="sb_h_double_arrow", bg="#D0D9E1")
        self.sash.pack(side="left", fill="y")




        # ワークスペース作成
        self.grid_columnconfigure(0, weight = 1)
        self.grid_rowconfigure(0, weight = 1)
        self.main_content = tk.Frame(self, bg="#DDE4EB")
        self.main_content.pack(side="left", fill="both", expand=True)


        # Create a Notebook widget (for tabs)
        self.notebook = ttk.Notebook(self.main_content)
        
        # Create frames for each tab
        self.tab1 = ttk.Frame( self.notebook)
        self.tab2 = ttk.Frame( self.notebook)

        # Add tabs to the Notebook
        self.notebook.add(self.tab1, text="CSV")
        self.notebook.add(self.tab2, text="Python")

        self.tab1.grid_columnconfigure(0, weight = 1)
        self.tab1.grid_rowconfigure(0, weight = 1)

        # トグルボタンの追加
        self.toggle_button = StylishButton(self, text="≡", command=self.toggle_sidebar, font=("Helvetica", 16))
        self.toggle_button.place(x=self.width + 10, y=10)

        # エクスポートボタンの追加
        self.export_button = StylishButton(self, text="csv ➡ python", font=("Helvetica", 16), command = self.GetAllSheetValues)
        self.export_button.place(x=1800-150, y=10)

        # サイドバーにスタイリッシュなコンテンツを追加
        self.sidebar_title = tk.Label(self.sidebar, text="Operation", bg="#F0F4F8", fg="#2C3E50", font=("Helvetica", 16, "bold"))
        self.sidebar_title.pack(pady=30)
        self.mouse_button = StylishButton(self.sidebar, text="🖱  マウス操作", anchor="w", command = self.OpenMouseWindow)
        self.mouse_button.pack(pady=5, padx=20, fill="x")
        self.keyboard_button = StylishButton(self.sidebar, text="⌨  キーボード操作", anchor="w", command = self.OpenKeyboardWindow)
        self.keyboard_button.pack(pady=5, padx=20, fill="x")
        self.time_button = StylishButton(self.sidebar, text="⏱  時間操作", anchor="w", command = self.OpenTimeWindow)
        self.time_button.pack(pady=5, padx=20, fill="x")
        self.file_button = StylishButton(self.sidebar, text="📁  フォルダ操作", anchor="w", command = self.OpenFolderWindow)
        self.file_button.pack(pady=5, padx=20, fill="x")
        self.application_button = StylishButton(self.sidebar, text="✉️  アプリケーション操作", anchor="w",command=lambda: tk.messagebox.showinfo("メッセージ", "未実装 " ))
        self.application_button.pack(pady=5, padx=20, fill="x")
        self.internet_button = StylishButton(self.sidebar, text="🌐  インターネット操作", anchor="w", command=lambda: tk.messagebox.showinfo("メッセージ", "未実装 " ))
        self.internet_button.pack(pady=5, padx=20, fill="x")
        self.pc_operation_button = StylishButton(self.sidebar, text="💻  PC操作", anchor="w", command=lambda: tk.messagebox.showinfo("メッセージ", "未実装 " ))
        self.pc_operation_button.pack(pady=5, padx=20, fill="x")
        self.monitor_button = StylishButton(self.sidebar, text="📷  画像操作", anchor="w")
        self.monitor_button.pack(pady=5, padx=20, fill="x")

        # メインコンテンツにサンプルウィジェットを追加
        main_label = tk.Label(self.main_content, text="Coding Table", bg="#DDE4EB", fg="#2C3E50", font=("Menlo", 24, "bold"))
        main_label.pack(pady=20)
        
        # Pack the Notebook into the main window
        self.notebook.pack(expand=True, fill="both")

        self.sheet = Sheet(self.tab1,data = [["" for c in range(50)] for r in range(50)], fill=tk.BOTH)
        self.sheet.enable_bindings()
        self.sheet.pack(side="bottom", fill="both", expand=True)

        self.python_txt = tk.Text(self.tab2)
        self.python_txt.pack(fill="both", expand=True)


        self.sash.bind("<ButtonPress-1>", self.start_resize)
        self.sash.bind("<B1-Motion>", self.resize_sidebar)
        self.sash.bind("<ButtonRelease-1>", self.StopResize)
        self.bind("<Configure>", self.callback)

    def start_resize(self, event):
        self.start_x = event.x_root
        self.start_width = self.sidebar.winfo_width()

    def resize_sidebar(self, event):
        if self.is_expanded:
            delta_x = event.x_root - self.start_x
            new_width = self.start_width + delta_x
            if self.min_width <= new_width <= self.max_width:
                self.width = new_width
                self.sidebar.config(width=self.width)
                self.UpdateToggleButton()

    def StopResize(self, event):
        self.start_x = None
        self.start_width = None

    def toggle_sidebar(self):
        if self.is_expanded:
            self.sidebar_container.pack_forget()
            self.toggle_button.config(text="☰")
        else:
            self.sidebar_container.pack(side="left", fill="y", before=self.main_content)
            self.toggle_button.config(text="≡")
        self.is_expanded = not self.is_expanded
        self.UpdateToggleButton()

    def UpdateToggleButton(self):
        if self.is_expanded:
            self.toggle_button.place(x=self.width + 10, y=10)
        else:
            self.toggle_button.place(x=10, y=10)

    def callback(self, event):
        self.main_width, self.main_height

        # Main Window以外のイベントは無視
        if (event.type != 'configure') and (event.widget != self):
            return

        # サイズが変わってなかった無視
        if (event.width == self.main_width) and (event.height == self.main_height):
            return

        # グローバル変数を更新
        self.main_width = event.width
        self.main_height = event.height

        # ボタンを移動する
        self.export_button.place_forget() 
        self.export_button.place(x=(self.main_width-150), y=10)

    def OpenMouseWindow(self):
        self.lower()
        self.newWindow = tk.Toplevel( self )
        self.app = MouseWindow( self.newWindow, self.root, self)

    def OpenFolderWindow(self):
        self.lower()
        self.newWindow = tk.Toplevel( self )
        self.app = FolderWindow( self.newWindow)

    def OpenKeyboardWindow(self):
        self.lower()
        self.newWindow = tk.Toplevel( self )
        self.app = KeyboardWindow(self.newWindow, self.root, self)

    def OpenTimeWindow(self):
        self.lower()
        self.newWindow = tk.Toplevel( self )
        self.app = TimeWindow( self.newWindow)

    def GetValue(self, value):
        row, column = self.GetSelectedSheetCell()
        for i in range(len(value[0])):
            self.sheet.set_cell_data(row, column + i, value[0][i])
        
    def GetSelectedSheetCell(self):
        selected = self.sheet.get_currently_selected()  # (row, column)形式で取得
        if selected:
            row= selected[0]
            column = selected[1]
            return row, column
        else:
            return 0, 0
        
        # すべての値を取得する関数
 
    def GetAllSheetValues(self):
        data = self.sheet.get_sheet_data()
        data = [[elem for elem in row if elem != ''] for row in data]  
        data = [elem for elem in data if elem != []] 
        self.python_txt.delete("1.0", tk.END)  # 全て削除
        self.python_txt.insert("1.0", "import\npython") 

    def GetAllSheetValues(self):
        data = self.sheet.get_sheet_data()
        data = [[elem for elem in row if elem != ''] for row in data]  
        data = [elem for elem in data if elem != []] 
        text = self.NormalizationCsvVaules(data)
        self.python_txt.delete("1.0", tk.END)  # 全て削除
        self.python_txt.insert("1.0", text) 

    def NormalizationCsvVaules(self, datas):
        txt = "import pyautogui\n\n"
        for data in datas:
            Order = data[0]
            Argument = data[1:]
            if Order == "キーボタンクリック":
                txt += "pyautogui.hotkey(\"" + Argument[0] + "\")\n"
                continue
            if Order == "キーボタンリック-down":
                txt +=  "pyautogui.keyDown(\"" + Argument[0] + "\")\n"
                continue
            if Order == "キーボタンクリック-up":
                txt +=  "pyautogui.keyUp(\"" + Argument[0] + "\")\n"
                continue

            if Order == "マウス移動":
                txt +=  "pyautogui.moveTo(" + Argument[0] +", " +  Argument[1]  + ")\n"
                continue
            if Order == "マウス右クリック":
                txt +=  "pyautogui.click(" + Argument[0] +", " +  Argument[1]  + ")\n"
                continue
            if Order == "マウス左クリック":
                txt +=  "pyautogui.rightClick(" + Argument[0] +", " +  Argument[1]  + ")\n"
                continue
            if Order == "マウス中央クリック":
                txt +=  "pyautogui.middleClick(" + Argument[0] +", " +  Argument[1]  + ")\n"
                continue
            if Order == "マウススクロール-down":
                txt +=  "pyautogui.scroll(" + Argument[0] +", " +  Argument[1] + ", " +  Argument[2]    + ")\n"
                continue
            if Order == "マウススクロール-up":
                txt +=  "pyautogui.scroll(" + Argument[0] +", " +  Argument[1] + ", " +  Argument[2]    + ")\n"
                continue
        return txt