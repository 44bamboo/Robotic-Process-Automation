import pyautogui as pag
from PIL import Image

class image_rate_conversion():
    
    def __init__(self):
        self.screen_width = pag.size()[0]
        self.screen_height = pag.size()[1]
        self.monitor_aspect_ratio = self.screen_width /self.screen_height
        self.new_width = None
        self.new_height = None


    def resize_by_aspect_ratio(self, window_size):

        aspect_ratio = window_size[0] / window_size[1]

        if  self.monitor_aspect_ratio > aspect_ratio:
            # 高さを基準にリサイズ
            new_height = self.screen_height
            new_width = int(self.screen_height * aspect_ratio)
        else:
            # 幅を基準にリサイズ
            new_width = self.screen_width
            new_height = int(self.screen_width / aspect_ratio)

        self.new_width = new_width
        self.new_height = new_height

        return self.new_width, self.new_height
    
    def get_string_window_size(self):
        return str(self.new_width)+ "x" + str(self.new_height)
    
    def get_monitor_aspect_ratio(self):
        return self.monitor_aspect_ratio
