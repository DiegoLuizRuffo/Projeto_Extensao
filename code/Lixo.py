from code.Entity import Entity

class Lixo(Entity):

    def __init__(
        self,
        name,
        category,
        image_path,
        x,
        y
    ):

        super().__init__(
            name=name,
            image_path=image_path,
            position=(x, y),
            size=(100, 100)
        )

        self.category = category

        self.dragging = False

    def start_drag(self):

        self.dragging = True

    def stop_drag(self):

        self.dragging = False

    def move(self, mouse_pos):

        if self.dragging:
            self.rect.center = mouse_pos