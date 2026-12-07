import pygame

from code.Jogador import Jogador
from code.Lata import Lata
from code.GerenciadorLixos import GerenciadorLixos


class Level:

    def __init__(
        self,
        window,
        name,
        game_mode
    ):

        self.window = window
        self.name = name
        self.game_mode = game_mode

        self.running = True

        # jogador
        self.player = Jogador()

        # gerenciador dos lixos
        self.waste_manager = (
            GerenciadorLixos()
        )

        # lixo atual
        self.current_waste = (
            self.waste_manager.sortear_lixo()
        )

        # fonte
        self.font = pygame.font.SysFont(
            "Arial",
            32
        )

        # fundo
        self.background = pygame.image.load(
            "./assets/fundo_level.jpg"
        ).convert()

        # som do jogo
        pygame.mixer.music.load(
            "./assets/level_sound.mp3"
        )

        pygame.mixer.music.play(-1)

        # cria as lixeiras
        self.create_bins()

    def create_bins(self):

        self.bins = [

            Lata(
                "Papel",
                "papel",
                "./assets/lata_papel.png",
                100,
                600
            ),

            Lata(
                "Vidro",
                "vidro",
                "./assets/lata_vidro.png",
                300,
                600
            ),

            Lata(
                "Metal",
                "metal",
                "./assets/lata_metal.png",
                500,
                600
            ),

            Lata(
                "Plastico",
                "plastico",
                "./assets/lata_plastico.png",
                700,
                600
            ),

            Lata(
                "Nao Reciclavel",
                "nao_reciclavel",
                "./assets/lata_nao_reciclavel.png",
                900,
                600
            ),

            Lata(
                "Organico",
                "organico",
                "./assets/lata_organico.png",
                1100,
                600
            )
        ]

    def draw_hud(self):

        acertos_text = self.font.render(
            f"Acertos: {self.player.acertos}/10",
            True,
            (0, 255, 0)
        )

        erros_text = self.font.render(
            f"Erros: {self.player.erros}/3",
            True,
            (255, 0, 0)
        )

        self.window.blit(
            acertos_text,
            (20, 20)
        )

        self.window.blit(
            erros_text,
            (20, 60)
        )

    def draw(self):

        self.window.blit(
            self.background,
            (0, 0)
        )

        self.current_waste.draw(
            self.window
        )

        for bin in self.bins:

            bin.draw(
                self.window
            )

        self.draw_hud()

        pygame.display.flip()

    def process_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                pygame.quit()
                quit()

            # clicar no lixo

            if event.type == pygame.MOUSEBUTTONDOWN:

                if self.current_waste.rect.collidepoint(
                    event.pos
                ):

                    self.current_waste.start_drag()

            # arrastar

            elif event.type == pygame.MOUSEMOTION:

                self.current_waste.move(
                    event.pos
                )

            # soltar

            elif event.type == pygame.MOUSEBUTTONUP:

                self.current_waste.stop_drag()

                self.check_bin()

    def check_bin(self):

        for bin in self.bins:

            if bin.rect.collidepoint(
                self.current_waste.rect.center
            ):

                if bin.validate_waste(
                    self.current_waste
                ):

                    self.player.adicionar_acerto()

                else:

                    self.player.adicionar_erro()

                self.current_waste = (
                    self.waste_manager.sortear_lixo()
                )

                break

    def check_game_state(self):

        if self.player.venceu():

            pygame.mixer.music.stop()

            return "VITORIA"

        if self.player.perdeu():

            pygame.mixer.music.stop()

            return "GAME_OVER"

        return None

    def update(self):

        pass

    def run(self):

        clock = pygame.time.Clock()

        while self.running:

            clock.tick(60)

            self.process_events()

            self.update()

            self.draw()

            state = self.check_game_state()

            if state is not None:

                return state