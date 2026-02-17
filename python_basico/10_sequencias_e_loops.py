##Listas

alunos = [['Bruno', 'Roger', 'Carlos'],['Maria', 'Hugo', 'Pedro']]

primeira_turma = alunos[0]
ultimo_aluno_da_primeira_turma = alunos[0][len(alunos[1]) - 1]
ultimo_aluno_da_segunda_turma = alunos[-1][-1];

print(f"Primeria turma\n {primeira_turma} \n Ultimo Aluno da Primeira Turma\n {ultimo_aluno_da_primeira_turma} \n Ultimo Aluno da Segunda Turma\n {ultimo_aluno_da_segunda_turma} ")


## Tuplas
# Mesma coisa que a lista, mas imutável

alunos = ('Bruno', 'Roger', 'Carlos')

list(alunos)

print(f'Tipo: {type(alunos)}\n')
tuple(alunos)

print(f'Tipo: {type(alunos)}\n')
## Sequencias

# Strings são sequencias, com o comportamente semelhante a listas

# Mas str(lista) != lista

print(f'ListaAlunos 1: {alunos[1]}')
alunos = str(alunos);
print(f'String Alunos 1: {alunos[1]}')

print(f'ListaAlunos 2: {alunos[2]}')
alunos = str(alunos);
print(f'String Alunos 2: {alunos[2]}')

## Em python, se alguma lista, tupla ou string é vazia, ela é considerada false 

# SLICING

alunos = ('Bruno', 'Roger', 'Carlos')



print('Slice 1:2')
print(alunos[1:2])
# Aqui nos slice, nós sempre retornamos o segundo argumento menos o primeiro

print('Slice :3')
print(alunos[:3])

print('Slice :2')
print(alunos[:2])

print('Slice :1')
print(alunos[:1])

print('Slice 1:')
print(alunos[1:])

print('Slice 0:')
print(alunos[0:])

print('Slice :')
print(alunos[:])

## Terceiro Argumento: O PULO

numeros = [1,2,3,4,5,6,7,8,9]
print(numeros)

print('Slice 0:-1:2')
print(numeros[0:-1:2])

#Ir Até o final da lista
print('Slice 0::2')
print(numeros[0::2])

# RANGE
# Value between, with similar behavior as Slice

print('range(1, 5,2)')
print(tuple(range(0,5,2)))
print(list(range(0,5,2)))

# LOOPS

for n in range(10):
    print(f'Ovalor de n é: {n}')

for _ in range(10):
    print(f'Convenção de variavel _')
    

# Desafio 9 otimizado

numero_secreto = 42;

print('--- Bem vindo ao Secreat Number ---\n')

palpite_correto = False;

for n in range(3):
    if not palpite_correto:
        palpite = int(input('Qual o número secreto? '));
        palpite_correto = palpite == numero_secreto
        if palpite_correto:
            print('Parabéns, você acertou o número correto!')
        elif palpite > numero_secreto:
                print('Quase lá! Tente um número mais baixo ;)')
        else: 
                print('Bom palpite! Tente um número mais alto!')

if not palpite_correto:
     print('Suas tentativas acabaram, você perdeu')


# Iterando sobre sequencias

valores = [10,20,30,40,50]

for valor in valores:
     print(valor);


nome = "Henrique"

for caracter in nome:
     print(caracter);

clientes = [
     ('Ana', 'xxx', 'xxx@email.com'),
     ('Jorge', 'yyy', 'yyy@email.com'),
     ('Roberta', 'zzz', 'zzz@email.com'),
]

for cliente in clientes:
     nome = cliente[0]
     cpf = cliente[1]
     email = cliente[2]
     print(f"Nome: {nome}\n CPF: {cpf}nEmail: {email}\n")

# Ou assinalar de maneira inteligênte

print('-' * 25)

for cliente in clientes:
     nome, cpf, email = cliente;
     print(f"Nome: {nome}\n CPF: {cpf}nEmail: {email}\n")

# Ou assinalar de maneira inteligênte

print('-' * 25)

for nome, cpf, email in clientes:
     print(f"Nome: {nome}\n CPF: {cpf}nEmail: {email}\n")

# WHILE LOOP

n = 0;

while n <3:
     print(f'Ovalor de n é: {n}')
     n = n +1
print('o loop acabou')

# Como parar e continuar um loop

n = 0;

while n <10:
     print(f'Ovalor de n é: {n}')
     n = n +1
     if n == 5:
          break
print('o loop acabou')

## Continue

for n in range(-4,5):
     print(n)
     if n == 0:
        continue
     resultado = 1 / n
     print(f'O resultado de 1 / {n} é: {resultado}')

while True:
     entrada = input("Digite o que quiser ('q' para sair)")
     print(entrada)
     if(entrada == 'q'):
          break