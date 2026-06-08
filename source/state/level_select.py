import pygame as pg
from .. import tool
from .. import constants as c

class LevelSelect(tool.State):
    def __init__(self):
        self.next = c.MAIN_MENU
        self.selected = 0
        self.total_levels = 6
        self.key_cooldown = 0

    def startup(self, current_time, persist):
        self.persist = persist
        self.game_info = persist
        self.done = False
        try:
            self.font = pg.font.Font("C:/Windows/Fonts/msyh.ttc", 50)
        except:
            self.font = pg.font.Font(None, 50)

    def update(self, surface, current_time, mouse_pos, mouse_click):
        surface.fill((0,0,0))
        title = self.font.render("SELECT LEVEL", True, (255,255,255))
        surface.blit(title, (300, 50))

        for i in range(self.total_levels):
            color = (0,255,0) if i == self.selected else (100,100,100)
            txt = self.font.render(f"LEVEL {i+1}", True, color)
            surface.blit(txt, (350, 150 + i*60))

        back = self.font.render("BACK", True, (255,255,255))
        surface.blit(back, (50,500))

        self.key_cooldown -= 1
        keys = pg.key.get_pressed()
        if self.key_cooldown <= 0:
            if keys[pg.K_UP]:
                self.selected -= 1
                if self.selected < 0:
                    self.selected = self.total_levels - 1
                self.key_cooldown = 12
            elif keys[pg.K_DOWN]:
                self.selected += 1
                if self.selected >= self.total_levels:
                    self.selected = 0
                self.key_cooldown = 12
            elif keys[pg.K_RETURN]:
                self.game_info[c.LEVEL_NUM] = self.selected
                self.next = c.LEVEL
                self.done = True
            elif keys[pg.K_ESCAPE]:
                self.done = True

        if mouse_click and mouse_pos is not None:
            x, y = mouse_pos
            for i in range(self.total_levels):
                ry = 150 + i*60
                if 350 < x < 550 and ry < y < ry+50:
                    self.selected = i
                    self.game_info[c.LEVEL_NUM] = self.selected
                    self.next = c.LEVEL
                    self.done = True
            if 50 < x < 150 and 500 < y < 550:
                self.done = True