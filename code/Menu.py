import pygame.image
from pygame import Surface, Rect
from pygame.font import Font
from code.Const import WIN_WIDTH, COLOR_BLACK, MENU_OPTION, COLOR_ORANGE, COLOR_RED

class Menu:
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load('./assets/imagem_menu.jpg')
        self.rect = self.surf.get_rect(left=0, top=0)

    def run(self, ):
        menu_option = 0
        pygame.mixer_music.load('./assets/menu_sound.mp3')
        pygame.mixer_music.play(-1)
        while True:
            self.window.blit(source=self.surf, dest=self.rect)
            self.menu_text(text_size=100, text='Mundo', text_color=COLOR_BLACK, text_center_pos=((WIN_WIDTH / 2), 200))
            self.menu_text(text_size=100, text='Reciclável', text_color=COLOR_BLACK, text_center_pos=((WIN_WIDTH / 2), 265))

            for i in range(len(MENU_OPTION)):
                if i == menu_option:
                    self.menu_text(text_size=50, text=MENU_OPTION[i], text_color=COLOR_RED, text_center_pos=((WIN_WIDTH / 2), 375 + 50 * i)) 
                else:
                    self.menu_text(text_size=50, text=MENU_OPTION[i], text_color=COLOR_ORANGE, text_center_pos=((WIN_WIDTH / 2), 375 + 50 * i))
            pygame.display.flip()
                    
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit() # Close Window
                    quit() # End pygame
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        if menu_option < len(MENU_OPTION) - 1:
                            menu_option += 1
                        else:
                            menu_option = 0
                    if event.key == pygame.K_UP:
                        if menu_option > 0:
                            menu_option -= 1
                        else:
                            menu_option = len(MENU_OPTION) - 1
                    if event.key == pygame.K_RETURN: # Tecla ENTER
                        return MENU_OPTION[menu_option]
                                      
    def menu_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        text_font: Font = pygame.font.SysFont(name="Lucida Sans Typewriter", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)