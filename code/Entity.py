import pygame

class Entity:

    def __init__(
        self,
        name,
        image_path,
        position,
        size
    ):

        self.name = name

        self.image = pygame.image.load(
            image_path
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            size
        )

        self.rect = self.image.get_rect(
            center=position
        )

        self.active = True

    def draw(self, window):

        if self.active:

            window.blit(
                self.image,
                self.rect
            )

    def update(self):
        pass

    def collide(self, other):

        return self.rect.colliderect(
            other.rect
        )