lista1 = [0,1,2,3,4,5,6,7]
lista2 = [8,9,10]

## Dado duas listas, printe todos os valores que aparecem duplicados nas duas listas

for n in lista1:
    for n2 in lista2:
        if(n == n2):
            print(n)
        #print(f'{n} não é {n2}')

## Dados duas listas, printe uma mensagem dizendo se existe algum elemento comum entre elas ou não
existe = False
for n in lista1:
    if existe:
        break
    for n2 in lista2:
        if(n == n2):
            existe = True
            break;
if(existe):
    print('Existe Comum entre as listas')
else:
    print('não existe comum entre as listas')