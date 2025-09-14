import tkinter as tk
from tool.image_rate_conversion import image_rate_conversion
from component.sidebar import ResizableSidebar
from component.button import StylishButton


version = 0.0
Canvas_size = [600, 450]

class InspectionWindow(tk.Tk):
    def __init__(self):

        #インスタンスの生成 ---------------------------------------------------
        super().__init__()
        rate_conver = image_rate_conversion()

        # メインウィンドウの作成　-----------------------------------------------------
        self.title("RPA支援ツール v" + str(version))
        rate_conver.resize_by_aspect_ratio((800, 480))
        self.geometry(rate_conver.get_string_window_size())
        self.resizable(True, True) 
        self.configure(bg="#FFFFFF")

        # アイコンの作成　-----------------------------------------------------
        self.iconbitmap("../data\ロボット.ico") 
    
        # メニューバーの作成　-----------------------------------------------------
        self.menu_bar = tk.Menu(self)

        # ファイルメニュー　-----------------------------------------------------
        self.file_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.file_menu.add_command(label="新規作成")
        self.file_menu.add_command(label="コードを開く")
        self.file_menu.add_command(label="保存")
        self.file_menu.add_separator()
        self.file_menu.add_command(label="終了")
        self.menu_bar.add_cascade(label="ファイル", menu=self.file_menu)

        # 編集メニュー　-----------------------------------------------------
        self.editing = tk.Menu(self.menu_bar, tearoff=0)
        self.editing.add_command(label="切り取り")
        self.editing.add_command(label="コピー")
        self.editing.add_command(label="貼り付け")
        self.editing.add_command(label="削除")
        self.editing.add_separator()
        self.editing.add_command(label="全選択")
        self.editing.add_separator()
        self.editing.add_command(label="挿入")
        self.editing.add_separator()
        self.editing.add_command(label="上に移動")
        self.editing.add_command(label="下に移動")
        self.menu_bar.add_cascade(label="編集", menu=self.editing)

        # 設定メニュー　-----------------------------------------------------
        self.setting = tk.Menu(self.menu_bar, tearoff=0)
        self.setting.add_command(label="実行速度")
        self.setting.add_command(label="操作記録")
        self.setting.add_cascade(label="設定")
        self.setting.add_separator()
        self.setting.add_cascade(label="スケジュール")
        self.setting.add_cascade(label="トリガー")
        self.setting.add_separator()
        self.menu_bar.add_cascade(label="設定",  menu=self.setting)


        # ヘルプメニュー　-----------------------------------------------------
        self.help_menu = tk.Menu(self.menu_bar, tearoff=0)
        self.help_menu.add_command(label="バージョン情報")
        self.menu_bar.add_cascade(label="ヘルプ", menu=self.help_menu)

        # self.config(menu=self.menu_bar)
        # self.bind("<Configure>", self.callback)


        # サイドバーの作成　-----------------------------------------------------
        self.resizable_sidebar = ResizableSidebar(self)

        # # エクスポートbuttonの追加
        # self.export_button = StylishButton(self, text="csv ➡ python", font=("Helvetica", 16), command = self.ExportCsv)
        # self.export_button.place(x=1800-200, y=10)

    # def callback(self, event):
    #     self.main_width, self.main_height

    #     # Main Window以外のイベントは無視
    #     if (event.type != 'configure') and (event.widget != self):
    #         return

    #     # サイズが変わってなかった無視
    #     if (event.width == self.main_width) and (event.height == self.main_height):
    #         return

    #     # グローバル変数を更新
    #     self.main_width = event.width
    #     self.main_height = event.height

    #     # ボタンを移動する
    #     self.export_button.place_forget() 
    #     self.export_button.place(x=(self.main_width-200), y=10, width=160, height=30)



    # def ExportCsv(self):

        