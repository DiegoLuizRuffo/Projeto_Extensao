import random

from code.Lixo import Lixo


class GerenciadorLixos:

    def __init__(self):

        self.lista_lixos = [

            # PAPEL
            (
                "Folha de Papel",
                "papel",
                "./assets/papel_1.png"
            ),

            (
                "Papel Amassado",
                "papel",
                "./assets/papel_2.png"
            ),

            (
                "Caixa de Papelao",
                "papel",
                "./assets/papel_3.png"
            ),

            # VIDRO

            (
                "Garrafa de Vidro",
                "vidro",
                "./assets/vidro_1.png"
            ),

            (
                "Pote de Vidro",
                "vidro",
                "./assets/vidro_2.png"
            ),

            (
                "Copo de Vidro",
                "vidro",
                "./assets/vidro_3.png"
            ),

            # METAL

            (
                "Lata de Refrigerante",
                "metal",
                "./assets/metal_1.png"
            ),

            (
                "Lata de Metal",
                "metal",
                "./assets/metal_2.png"
            ),

            (
                "Tampa Metalica",
                "metal",
                "./assets/metal_3.png"
            ),

            # PLASTICO

            (
                "Garrafa PET",
                "plastico",
                "./assets/plastico_1.png"
            ),

            (
                "Sacola Plastica",
                "plastico",
                "./assets/plastico_2.png"
            ),

            (
                "Pote Plastico",
                "plastico",
                "./assets/plastico_3.png"
            ),

            # NAO RECICLAVEL

            (
                "Papel Higienico Usado",
                "nao_reciclavel",
                "./assets/nao_reciclavel_1.png"
            ),

            (
                "Fralda",
                "nao_reciclavel",
                "./assets/nao_reciclavel_2.png"
            ),

            (
                "Copo de Isopor Quebrado",
                "nao_reciclavel",
                "./assets/nao_reciclavel_3.png"
            ),

            # ORGANICO

            (
                "Maca",
                "organico",
                "./assets/organico_1.png"
            ),

            (
                "Cenoura",
                "organico",
                "./assets/organico_2.png"
            ),

            (
                "Casca de Ovo",
                "organico",
                "./assets/organico_3.png"
            )

        ]

    def sortear_lixo(self):
        nome, categoria, imagem = random.choice(
            self.lista_lixos
            )
        
        return Lixo(
            nome,
            categoria,
            imagem,
            640,
            180
            )