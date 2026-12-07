from code.Entity import Entity

class Lata(Entity):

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
            size=(120, 150)
        )

        self.category = category

    def validate_waste(self, waste):

        return (
            self.category ==
            waste.category
        )