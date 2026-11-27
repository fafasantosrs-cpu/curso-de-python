produto=[]

def adicionar_produto():
    nome=input("Digite o produto?")
    produto.append(nome)

def listar_produto():
    print(f"sua lista de produto è:{produto}")

def menu():
    print("1 Para adicionar produto")
    print("2 para listar produtos")
    print("3 para sair")
opcao=""

while opcao!="3":
    menu()
    opcao=input("escolha uma opção:")
    if opcao== "1":
        adicionar_produto()
    elif opcao=="2":
        listar_produto()
    elif opcao== "3":  
        print("saindo....")
    else:
        print("opção invalida")