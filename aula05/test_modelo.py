"""Testes do modelo em objetos. Rode da raiz: python -m unittest -v"""
import unittest

import kit_legado
from kits.modelo import ItemKit, Kit
from kits.regras import QuantidadeInvalida


class ItemKitTests(unittest.TestCase):
    def test_criacao_e_retirada(self):
        item = ItemKit("Notebook", 2)
        self.assertEqual(item.retirar(1), 1)
        self.assertEqual(item.quantidade, 1)

    # TODO: retirar tudo deixa 0 (limite).
    # TODO: nome vazio, quantidade 0, negativa e True são recusados.
    # TODO: retirada inválida (0, -1, acima do disponível) não altera a quantidade.
    # TODO: item.quantidade = 10 levanta AttributeError.
    # TODO: repr(ItemKit("Cabo", 3)) == "ItemKit('Cabo', 3)".


class KitTests(unittest.TestCase):
    # TODO: adicionar devolve o mesmo objeto guardado em kit.itens.
    # TODO: dois kits não compartilham itens.
    # TODO: kit.itens não permite append por fora.
    pass


class Regressao(unittest.TestCase):
    # TODO: com kit_legado.Kit, um item adicionado a Redes não pode aparecer em Suporte.
    pass


if __name__ == "__main__":
    unittest.main()
