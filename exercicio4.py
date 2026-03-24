usuario = input("Digite o nome de usuario: ")
senha = input("Digite a senha: ")

if usuario == "admin":
    if senha == "python123":
        print("acesso concedido")
    else:
        print("senha incorreta")
else:
    print("Usuario nao encontrado")