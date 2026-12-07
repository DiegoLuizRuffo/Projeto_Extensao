import pygame


class TelaGameOver:

    def __init__(self, window):

        self.window = window

        self.background = pygame.image.load(
            "./assets/imagem_game_over.jpg"
        ).convert()

        self.font = pygame.font.SysFont(
            "Arial",
            80,
            bold=True
        )

    def run(self):

        pygame.mixer.music.stop()

        pygame.mixer.music.load(
            "./assets/game_over.wav"
        )

        pygame.mixer.music.play()

        while True:

            self.window.blit(
                self.background,
                (0, 0)
            )

            texto = self.font.render(
                "Você Perdeu",
                True,
                (255, 0, 0)
            )

            texto_rect = texto.get_rect(
                center=(
                    self.window.get_width() // 2,
                    self.window.get_height() // 2
                )
            )

            self.window.blit(
                texto,
                texto_rect
            )

            pygame.display.flip()

            for event in pygame.event.get():

                if event.type == pygame.QUIT:

                    pygame.quit()
                    quit()

                if event.type == pygame.KEYDOWN:

                    return