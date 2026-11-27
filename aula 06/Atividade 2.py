# Peça uma frase e informe se ela contém a palavra python.

while True:
    frase = input("Digite uma frase que tenha python: ")

    if "python" not in frase.lower():
        print("Não encontrei python. Tente novamente!")
        continue

    print("Parabéns! Você digitou python!")
    break