"""Modelo do domínio de kits em objetos."""
from kits.regras import QuantidadeInvalida


class ItemKit:
    def __init__(self, nome, quantidade):
        # TODO: nome precisa ser texto não vazio (ValueError).
        # TODO: quantidade precisa ser int positivo; bool não conta (QuantidadeInvalida).
        self.nome = nome
        self._quantidade = quantidade

    @property
    def quantidade(self):
        return self._quantidade

    def retirar(self, quantidade):
        # TODO: validar a retirada; recusar acima do disponível SEM alterar o estado;
        #       subtrair e devolver o restante.
        return None

    def __repr__(self):
        # TODO: devolver algo como ItemKit('Cabo', 3).
        return super().__repr__()


class Kit:
    def __init__(self, nome):
        self.nome = nome
        self._itens = []

    @property
    def itens(self):
        # TODO: devolver os itens de um jeito que não permita alterar a lista por fora.
        return self._itens

    def adicionar(self, nome, quantidade):
        # TODO: criar um ItemKit, guardar e devolver o mesmo objeto.
        return None

    def total(self):
        # TODO: somar as quantidades atuais dos itens deste kit.
        return None
