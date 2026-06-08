import pygame as pg
from source import tool
from source import constants as c
from source.state import mainmenu, level_select, screen, level

def main():
    pg.init()
    screen = pg.display.set_mode(c.SCREEN_SIZE)
    pg.display.set_caption(c.ORIGINAL_CAPTION)
    clock = pg.time.Clock()

    game = tool.Control()
    state_dict = {
        c.MAIN_MENU: mainmenu.Menu(),
        c.LEVEL_SELECT: level_select.LevelSelect(),
        c.LEVEL: level.Level()
    }
    game.setup_states(state_dict, c.MAIN_MENU)
    game.main()

if __name__ == '__main__':
    main()