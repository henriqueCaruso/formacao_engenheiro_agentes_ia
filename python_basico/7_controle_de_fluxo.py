idade = int(input("Digite sua idade: "))

if idade > 18:
    print('Você é maior de ideade')
elif idade == 18:
    print('Você tem exatamente 18 anos')
else:
    print('voce é menor de idade')


# Operadores de comparação
# == | != | > | < | >= | <=

print("----Inicio----\n")

resposta1 = input('Estou come fome? (Digite s para sim)' )

if resposta1 == "s":
    resposta2 = input('Tenho comida (Digite s para SIM)')
    if resposta2 != 's':
        print('Ir ao mercado')
    print('preparar uma refeição')
    print('Comer comida')

print('\n----FIM----')

## Operadores Boleanos

# and | or | not

print("----Inicio----\n")

estou_com_fome = input('Estou come fome? (Digite s para sim)' ) == 's'
tenho_comida = input('Tenho comida (Digite s para SIM)') == 's'

if estou_com_fome and not tenho_comida:
    print('Ir ao mercado')
    print('preparar uma refeição')
    print('Comer comida')

if(estou_com_fome and tenho_comida):
    print('preparar uma refeição')
    print('Comer comida')

print('\n----FIM----')