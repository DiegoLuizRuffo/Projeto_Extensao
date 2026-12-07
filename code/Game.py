import pygame

from code.Const import (
    WIN_WIDTH,
    WIN_HEIGHT,
    MENU_OPTION
)

from code.Menu import Menu
from code.Level import Level
from code.TelaVitoria import TelaVitoria
from code.TelaGameOver import TelaGameOver


class Game:

    def __init__(self):

        pygame.init()

        pygame.mixer.init()

        self.window = pygame.display.set_mode(
            (WIN_WIDTH, WIN_HEIGHT)
        )

        pygame.display.set_caption(
            "Mundo Reciclável"
        )

    def run(self):

        while True:

            # MENU
            menu = Menu(self.window)

            menu_return = menu.run()

            # JOGAR

            if menu_return == MENU_OPTION[0]:

                level = Level(
                    self.window,
                    "LevelUnico",
                    "NORMAL"
                )

                level_return = level.run()

                # TELA DE VITÓRIA

                if level_return == "VITORIA":

                    tela_vitoria = TelaVitoria(
                        self.window
                    )

                    tela_vitoria.run()

                # TELA GAME OVER

                elif level_return == "GAME_OVER":

                    tela_game_over = (
                        TelaGameOver(
                            self.window
                        )
                    )

                    tela_game_over.run()

            # SAIR

            elif menu_return == MENU_OPTION[1]:

                pygame.quit()

                quit()