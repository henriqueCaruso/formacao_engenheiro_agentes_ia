capitais = dict()

capitais = {
    'Brasil' : 'Brasília',
    'França' : 'Paris',
    'Alemanha' : 'Berlim',
}

print(capitais['Brasil'])

capitais['Inglaterra'] = 'Londres'

for pais in capitais:
    capital = capitais[pais]
    print( f'Capital do {pais} é {capital}')

# OPERADOR IN 
print('Brasil' in capitais)
print('Brasília' in capitais)

print('palavra' in 'isso é uma palavra')

# Metodos em Python
# Funções definitas para cada tipo de objeto 

s= 'Ola String'
print(s.capitalize())
print(s.lower())
s.lower().find('ola')
print(s.replace('String', 'Palavra'))

num = 10
print(num.as_integer_ratio())


dec = 3.33

lista = [1,2,3]

lista.append(5)


tupla = ('a', 'b', 'c')

tupla.index(2)
tupla.count()

dic = {'chave1' : 'valor1', 'chave2': 'valor2'}

dic.get('chave1', 'nao achou')
dic.setdefault('valorx')

for chave in dic.keys():
    print(f'chave: {chave}')

for valor in dic.values():
    print(f'chave: {valor}')

for chave, valor in dic.items():
    print(f'chave: {chave} e valor: {valor}')

dic.update(
    {'chave1' : 'valor1000', 'chave3': 'valor3'}
)   

print(dic)

