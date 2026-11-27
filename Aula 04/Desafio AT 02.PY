nome_inserido=(input("Digite seu nome?"))
idade_inserida=(input("digite sua idade?"))
cidade_inserida=(input("digite sua cidade?"))

usuario={
        "nome":nome_inserido,
        "idade":idade_inserida,
        "cidade":cidade_inserida,
}
print(usuario["nome"])
print(usuario["idade"])
print(usuario["cidade"])