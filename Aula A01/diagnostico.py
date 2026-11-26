"""A01: complete somente a função. Dados fictícios."""


def itens_disponiveis(equipamentos, limite):
    # TODO: devolver, na ordem original, os nomes com quantidade maior ou igual ao limite.
    for equipamento in equipamentos:
        if equipamento["quantidade"] >= limite:
            yield equipamento["nome"]
    # Lacuna intencional: None faz o programa mostrar PENDENTE.
   


equipamentos = [
    {"nome": "Notebook", "quantidade": 3},
    {"nome": "Projetor", "quantidade": 0},
    {"nome": "Caixa de som RGB", "quantidade": 2},
    {"nome": "Cabo", "quantidade": 5},
]

if __name__ == "__main__":
    for registros, limite in [(equipamentos, 1), (equipamentos, 4), ([], 1)]:
        resultado = list(itens_disponiveis(registros, limite))
        print("Limite", limite, "=>", "PENDENTE" if not resultado else resultado)
        
        
