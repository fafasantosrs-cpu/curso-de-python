usuarios = []

def adicionar_usuario():
    nome = input("Digite o nome do usuário: ")
    usuarios.append(nome)

def listar_usuarios():
    print(usuarios)

def menu():
    print("1 - Adicionar usuário")
    print("2 - Listar usuários")
    print("3 - Sair")

opcao = ""

while opcao != "3":
    menu()

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_usuario()

    elif opcao == "2":
        listar_usuarios()

    elif opcao == "3":
        print("Programa encerrado!")

    else:
        print("Opção inválida!")