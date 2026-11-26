"""A01: testes da função itens_disponiveis. Escreva os casos que faltam."""
import unittest

from diagnostico import itens_disponiveis

DADOS = [
    {"nome": "Notebook", "quantidade": 3},
    {"nome": "Projetor", "quantidade": 0},
    {"nome": "Cabo", "quantidade": 5},
]


class ItensDisponiveis(unittest.TestCase):
    def test_limite_um_devolve_os_que_tem_estoque(self):
        self.assertEqual(list(itens_disponiveis(DADOS, 1)), ["Notebook", "Cabo"])

    # TODO: lista vazia.
    def test_lista_vazia(self):
        self.assertEqual(list(itens_disponiveis([], 1)), [])

    # TODO: quantidade exatamente igual ao limite (fronteira).
    def test_quantidade_igual_limite(self):
        resultado = [item["nome"] for item in DADOS if item["quantidade"] == 3]
        self.assertEqual([nome for nome in itens_disponiveis(DADOS, 3) if nome in resultado], resultado)
    # TODO: a função não pode alterar a lista recebida.


if __name__ == "__main__":
    unittest.main()
