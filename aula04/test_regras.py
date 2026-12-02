"""Testes de kits.regras e do app. Rode da raiz: python -m unittest -v"""
import unittest

from kits.regras import QuantidadeInvalida, ler_quantidade


class LerQuantidade(unittest.TestCase):
    def test_inteiro_positivo_e_aceito(self):
        self.assertEqual(ler_quantidade("2"), 2)

    # TODO: espaços e sinal positivo (" +3 ") também são inteiros válidos.
    # TODO: zero e negativos levantam QuantidadeInvalida.
    # TODO: texto não inteiro ("abc", "3.5") levanta QuantidadeInvalida com __cause__ ValueError.
    # TODO: QuantidadeInvalida é um ValueError.
    # TODO: None está fora do contrato e deve continuar levantando TypeError.


class App(unittest.TestCase):
    # TODO: descrever("2") devolve "Quantidade pronta: 2".
    # TODO: descrever("abc") começa com "Entrada recusada: 'abc'".
    pass


if __name__ == "__main__":
    unittest.main()
