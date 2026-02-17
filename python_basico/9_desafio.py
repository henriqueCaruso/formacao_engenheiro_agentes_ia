# Crie um programa que:
# - Escolhe um número secreto.
# - Pede por um chute do usuário
# - Indica de o usuário acertou ou não
# - se não acertou, dá uma dica dizendo
#  - se o número é mais alto ou mais baixo 
#  - Repete isso até 3 vezes

contador_de_chances = 1;
numero_secreto = 42;

print('--- Bem vindo ao Secreat Number ---\n')

palpite = int(input('Qual o número secreto? '));
palpite_correto = palpite == numero_secreto


if palpite_correto:
    print('Parabéns, você acertou o número correto!')
elif contador_de_chances < 3:
    if palpite > numero_secreto:
        print('Quase lá! Tente um número mais baixo ;)')
    else: 
        print('Bom palpite! Tente um número mais alto!')
else:
    print('Suas tentativas acabaram, você perdeu')

contador_de_chances = 2;

palpite = int(input('Qual o número secreto? '));
palpite_correto = palpite == numero_secreto

if palpite_correto:
    print('Parabéns, você acertou o número correto!')
elif contador_de_chances < 3:
    if palpite > numero_secreto:
        print('Quase lá! Tente um número mais baixo ;)')
    else: 
        print('Bom palpite! Tente um número mais alto!')
else:
    print('Suas tentativas acabaram, você perdeu')

contador_de_chances = 3;

palpite = int(input('Qual o número secreto? '));
palpite_correto = palpite == numero_secreto

if palpite_correto:
    print('Parabéns, você acertou o número correto!')
elif contador_de_chances <= 3:
    if palpite > numero_secreto:
        print('Quase lá! Tente um número mais baixo ;)')
    else: 
        print('Bom palpite! Tente um número mais alto!')
else:
    print('Suas tentativas acabaram, você perdeu')

