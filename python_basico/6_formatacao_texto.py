# Desafio - crie um programa que:
# Pede pelo seu nome e idade
# Dá oi para você
# Conta quantas letras seu nome possui
# Fala quantos anos você terá daqui a 5 anos

print("Bem vindo ao programa do Desadio!")

nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
tamanho_nome = str(len(nome))
idade_futura = idade + 5

print("Olá " + nome)
print("Seu nome tem " + tamanho_nome + " letras!")
print("Você terá " +  str(idade_futura) + " daqui 5 anos.")

## Como facilitar a formatação de texto

print(f"Olá {nome}")
print(f"Seu nome tem {tamanho_nome} letras! ")

##Poderiamos trocar tudo por uma string

print(f"Olá {nome}, seu nome tem {len(nome)} letras!\nVocê terá {idade + 5} daqui 5 anos.")