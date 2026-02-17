## Aqui mostramos um facilidade de manipulação para trabalhar com listas, 
# Similar ao For each em javascript

## Exeplos pegar números pares de uma lista de Números

valores = [1,2,3,4,5,6,7,8,9,10]

numeros_pares = []

for valor in valores:
    if valor % 2 == 0:
        numeros_pares.append(valor)

pares = [
    valor + 2
    for valor in valores
    if valor % 2 == 0
]

print('Solução 1')
print(numeros_pares)

print('Solução 2')
print(pares)