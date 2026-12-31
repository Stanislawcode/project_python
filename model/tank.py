import sys

WIDTH = 800
HEIGHT = 600

class Tank:
    def __init__(self,width_1=100, width_2=100, width_3=100, height_1 = 80, height_2 = 200, height_3 = 80, startx = 50,starty=100, flowrate = 2.0):

        self.center_x = startx/2
        self.start_y = starty
        self.top_h = height_2 ; self.mid_h = height_1; self.bot_h = height_3
        self.w_top_wide = width_2; self.w_mid = width_1; self.w_bot_narrow = width_3

        self.total_height = self.top_h + self.bot_h + self.mid_h

        self.current_lvl = 0.0

        self.is_filling = False
        self.is_draining = False
        self.flow_rate = flowrate

    def tank_shape(self):
        p1 = (self.center_x - self.w_top_wide //2, self.start_y)
        p2 = (self.center_x + self.w_top_wide //2, self.start_y)
        p3 = (self.center_x + self.w_mid //2, self.start_y + self.top_h)
        p4 = (self.center_x - self.w_mid //2, self.start_y + self.top_h)
        p5 = (self.center_x + self.w_mid //2, self.start_y + self.top_h + self.mid_h)
        p6 = (self.center_x - self.w_mid //2, self.start_y + self.top_h + self.mid_h)
        p7 = (self.center_x + self.w_bot_narrow //2, self.start_y + self.total_height)
        p8 = (self.center_x - self.w_bot_narrow //2, self.start_y + self.total_height)
        self.tank_points = [p1, p2, p3, p5, p7, p8, p6, p4]
        return self.tank_points
    def update(self):
        if self.is_filling and self.current_lvl < self.total_height:
            self.current_lvl += self.flow_rate

        if self.is_draining and self.current_lvl > 0:
            self.current_lvl -= self.flow_rate

        self.current_lvl = max(0.0, min(self.current_lvl, self.total_height))

    