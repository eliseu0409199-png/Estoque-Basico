estoque = {
    'piso': 50,
    'rodape': 100,
    'cola_piso': 20,
    'cola_rodape': 20,
    'adesivo_acrilico':15,
    'selante': 20,
    'nivela':20
}

def ler_int(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite um número válido.")

def mostrar_estoque(estoque):
    print("\nESTOQUE ATUAL:\n")
    for item, quantidade in estoque.items():
        print(f"{item}: {quantidade}")


def adicionar_estoque(estoque, item, quantidade):
    if item in estoque:
        estoque[item] += quantidade
    else:
        print("Item não encontrado no estoque.")

def baixar_estoque(estoque,item,quantidade):
    if item in estoque:
        if estoque[item] >= quantidade:
            estoque[item] -= quantidade
        else:
            print("Estoque insuficiente")
    else:
        print("Item não encontrado")


def cadastrar_item(estoque):
    item = input("Digite o nome do novo item: ").lower()

    if item in estoque:
        print("Esse item já existe no estoque.")
    else:
        quantidade = ler_int("Digite a quantidade inicial: ")
        estoque[item] = quantidade
        print("Item cadastrado com sucesso!")


while True:
    print("\n1 - VER ESTOQUE")
    print("2 - ADICIONAR ESTOQUE")
    print("3 - BAIXAR ESTOQUE")
    print("4 - SAIR")
    print("5 - CADASTRAR ITEM\n")

    opcao = ler_int("Escolha uma opção: ")

    if opcao == 1:
        mostrar_estoque(estoque)

    elif opcao == 2:
        item = input("Digite o nome do item: ").lower()
        quantidade = ler_int("Digite a quantidade para adicionar:  ")
        adicionar_estoque(estoque, item, quantidade)
    elif opcao == 3:
        item = input("Digite o nome do item: ").lower()
        quantidade = ler_int("Digite a quantidade para baixar: ")
        baixar_estoque(estoque, item, quantidade)
    elif opcao == 4:
        print("Saindo do sitema")
        break
    elif opcao == 5:
        cadastrar_item(estoque)
    else:
        print("Opção Invalida.")


