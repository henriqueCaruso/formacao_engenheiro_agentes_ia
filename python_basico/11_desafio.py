# Dado uma sequencia de números, calcule a soma e média dos números

sequencia = [10,20, 30,40, 50]
soma = 0

for n in sequencia:
    soma = soma + n
 
print(f'Soma Total: {soma}\nMédia: {soma / len(sequencia) }')

# Dado uma sequencia de números, calcule o maior valor da sequencia
maior = sequencia[0];

for n in sequencia[1:]:
    if (n > maior):
        maior = n
 
print(f'Maior Numero: {maior}')

# Dado uma lista de palavras, printe todas as palavras com pelo menos 5 caractéres

string_de_palavras = "Eu Sou uma string, que na verdade me tornarei uma lista de palavras"
lista_de_palavras = []
hold = 0
slicer = 0

for caracter in string_de_palavras:
    slicer +=1
    if caracter == " ":
        lista_de_palavras += [string_de_palavras[hold:slicer]]
        hold = slicer
print(lista_de_palavras)

for palavra in lista_de_palavras:
    if len(palavra) > 4:
        print(f'palavra com pelo menos 5 caracteres: {palavra}')
