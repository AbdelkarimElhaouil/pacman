import pygame
from gameInitializer import GameInitializer
from engine import GameEngine
from displayer import GameDisplayer
from typing import Any

# import sys


class GameMonitor:
    def __init__(self, game_configs: dict[str, Any]):
        pygame.init()
        # self.screen = pygame.display.moni
        pass


    def __init_components(self) -> None:
        infos = pygame.display.Info()
        w, h = infos.current_w, infos.current_h
        self.screen = pygame.display.set_mode((w, h), pygame.RESIZABLE)
        pygame.display.set_caption('PACMAN')
        pass



    def run(self):
        pass
        # menu

    pass