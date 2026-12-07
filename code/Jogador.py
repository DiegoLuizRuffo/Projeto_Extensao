class Jogador:

    def __init__(self):

        self.acertos = 0
        self.erros = 0

    def adicionar_acerto(self):
        self.acertos += 1

    def adicionar_erro(self):
        self.erros += 1

    def venceu(self):
        return self.acertos >= 10

    def perdeu(self):
        return self.erros >= 3