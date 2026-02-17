# Crie um código que conta o número de vogais de um bloco de texto qualquer
# O código deve desconsiderar letras maiúsculas/ minúsculas

texto = """
Python is a high-level, general-purpose programming language. 
Its design philosophy emphasizes code readability with the use of significant indentation.[33] Python is dynamically type-checked and garbage-collected.
It supports multiple programming paradigms, including structured (particularly procedural), object-oriented and functional programming.
"""

vogais = {
    'a': 0,
    'e': 0,
    'i': 0,
    'o': 0,
    'u': 0
}
nvogais = 0

for caracter in texto:
    if caracter.lower() in ('a','e', 'i', 'o', 'u'):
        vogais[caracter.lower()] += 1;



for vogal, valor in vogais.items():
    nvogais += valor
    print(f'Há {valor} "{vogal} no texto"')

print(f'Numero de voguais: {nvogais}')