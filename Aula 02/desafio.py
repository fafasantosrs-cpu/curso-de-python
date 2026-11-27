usuario_correto="rarafael"
senha_correta=1234

usuario=(input(f"digite o nome do usario"))
senha=int(input("senha do usuario"))

if senha==senha_correta and usuario==usuario_correto:
    print(f" senha ou usuario estão erradas")
else:
    print(f"login feito com sucesso")
   