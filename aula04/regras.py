"""Regras do domínio de kits."""


class QuantidadeInvalida(ValueError):
    """Entrada que não representa uma quantidade inteira positiva."""


def ler_quantidade(texto):
    """Contrato: recebe str; devolve inteiro maior que zero ou levanta QuantidadeInvalida."""
    # TODO: converter com int(); se a conversão falhar, levantar QuantidadeInvalida
    #       com uma mensagem clara, preservando o erro original como causa.
    # TODO: recusar zero e negativos com QuantidadeInvalida.
    return None
