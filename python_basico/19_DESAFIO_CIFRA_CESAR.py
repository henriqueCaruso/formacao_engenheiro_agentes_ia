alfabeto = 'abcdefghijklmnopqrstuvwxyz'

def cifra_cesar(texto='a', chave=1):
    
    lista_de_updates = [
        alfabeto.find(caracter.lower())
        for caracter in texto
    ]
    texto_lista = list(texto)
    updater = 0;
    for i in lista_de_updates:

        if not i < 0:
            if(texto[updater].isupper()):
                texto_lista[updater] = alfabeto[(i + chave) % 26].upper()
            else: 
                texto_lista[updater] = alfabeto[(i + chave) % 26]
        updater += 1;
    return "".join(texto_lista);

teste1 = 'abc'
teste2 = 'XYZ'


print(cifra_cesar(teste1))         
print(cifra_cesar(teste1, 2))         
print(cifra_cesar(teste2, 2))         

