# Desafio - crie um programa que: 
# - Pede por um nome de usuário e senha
# - Se amboms forem correto, eixibe uma mensagem de sucesso
# - Caso contrário, exibe uma mensagem de erro. A mensagem é diferente
# quando o usuário está incorreto e quando a senha está incorreta
# - O usuário/senha "corretos "

usuario_correto = input("usuário: ")  == "henrique"
senha_correta = input("senha: " ) == "caruso"

if usuario_correto and senha_correta:
    print(f"Login correto. \nSeja bem vindo: {usuario_correto}")
elif usuario_correto:
    print("Senha inválida")
elif senha_correta:
    print("usuário inválido")
else:
    print("Usuário e senha inválidos")

## Corrigindo, melhor lógica seria ter validado o usuário separadamente
# não tinha entendido o enunciado na questão

usuario = input("usuário: ")
usuario_correto = usuario ==  "henrique"
senha_correta = input("senha: " ) == "caruso"

if usuario_correto:
    if senha_correta:
        print(f"Login correto. \nSeja bem vindo: {usuario_correto}")
    else:
        print("Senha inválida")
else:
    print("Usuário não cadastrado no sistema")