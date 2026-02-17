"""
# **Desafio: Simulador de Baralho de Cartas**

###Crie um código em Python que gerencie um baralho utilizando as seguintes funções:

* **`gerar_baralho()`**: Retorna um novo baralho. Parâmetros: quantidade de cópias (1, 2, etc), inclusão de coringas (True/False) e se deve ser embaralhado.
* **`mostrar_baralho()`**: Exibe a quantidade total de cartas e quais são as cartas presentes no baralho.
* **`dar_as_cartas()`**: Distribui  cartas para  jogadores, removendo-as do baralho original.
* **`mostrar_jogadores()`**: Exibe a mão de cada jogador (quantidade e cartas).

**Fluxo de execução:**

1. Gerar e exibir o baralho inicial.
2. Distribuir as cartas entre os jogadores.
3. Exibir o estado do baralho após a distribuição.
4. Exibir a mão final de cada jogador.

**Dicas de implementação:**

* Use os símbolos: ♠ ♥ ♦ ♣ para os naipes.
* Use `random.shuffle` para embaralhar.
"""
from random import shuffle as embaralha

jogos = ['canastra', 'poker']
naipes = ["♠", "♥", "♦" , "♣"]

def gerar_baralho(quantidade=2, com_coringa=False, embaralhado=False):
    baralho = []
    for naipe in naipes:
        baralho += [
            str(carta_numero) + naipe
            for carta_numero in range(2,11)
        ]
        baralho += [
            carta_alta + naipe
            for carta_alta in ('J','Q','K','A')
        ]
    if com_coringa: baralho += ['JK1🃏','JK2🃏'];
    if embaralhado: embaralha(baralho);
    return baralho * quantidade

def mostrar_baralho(baralho = list(gerar_baralho())):
    print(f"O Baralho tem {len(baralho)}")
    print(f"Aqui está o baralho atual:\n {baralho}")
    
def dar_as_cartas(baralho, jogadores = 4 ,jogo='canastra'):

    if jogo not in jogos:
        print(f'Jogo inválido.\n Esolha uma das opções disponíveis: {jogos}') 
        return
    elif jogo == 'canastra' and jogadores not in [2,4]: 
        print(f'Para jogar Canastra, somente 2 ou 4 jogadores permetidos') 
        return
    elif jogo == 'poker' and jogadores not in range(1,9): 
        print(f'Para jogar Poker, devemos ter entre 2 e 8 jogadores') 
        return
    elif jogo == 'canastra':
        cartas_jogadores= dict()
        for jogador in range(jogadores):
            
            cartas_jogador = [
                baralho.pop() 
                for _ in range(11)
            ];
            cartas_jogadores.update({jogador : cartas_jogador})
        return cartas_jogadores
    else:
        cartas_jogadores= dict()
        for jogador in range(jogadores):
            
            cartas_jogador = [
                baralho.pop() 
                for _ in range(2)
            ];
            cartas_jogadores.update({jogador : cartas_jogador})
        return cartas_jogadores

def mostrar_cartas(baralho, cartas_jogadores = dar_as_cartas(gerar_baralho())):
    for jogador,cartas in cartas_jogadores.items():
        print(f'Jogador {jogador} tem {len(cartas)} cartas:')
        print(f'{cartas}\n')

print("\n=== SIMULADOR DE BARALHO ===")

# Escolha do Jogo
jogo_escolhido = None
while jogo_escolhido not in ['canastra', 'poker']:
    entrada = input("Escolha o jogo (canastra / poker): ").strip().lower()
    if entrada in ['canastra', 'poker']:
        jogo_escolhido = entrada
    else:
        print("Opção inválida.")

# Escolha dos Jogadores
num_jogadores = 0
while True:
    try:
        n = int(input(f"Número de jogadores para {jogo_escolhido}: "))
        
        if jogo_escolhido == 'canastra' and n in [2, 4]:
            num_jogadores = n
            break
        elif jogo_escolhido == 'poker' and 2 <= n <= 8:
            num_jogadores = n
            break
        print(f"Quantidade inválida para {jogo_escolhido}.")
    except ValueError:
        print("Digite apenas números.")

# Configuração do Baralho
qtd_baralhos = 1
usar_coringa = False

if jogo_escolhido == 'canastra':
    while True:
        try:
            q = int(input("Quantos baralhos (1 ou 2)? "))
            if q in [1, 2]:
                qtd_baralhos = q
                break
        except ValueError: pass
    
    resp_coringa = input("Incluir coringas (s/n)? ").strip().lower()
    usar_coringa = (resp_coringa == 's')

# Execução
print(f"\nGerando baralho para {jogo_escolhido.capitalize()}...")
baralho_jogo = gerar_baralho(quantidade=qtd_baralhos, com_coringa=usar_coringa, embaralhado=True)

# 1. Exibir Baralho Inicial
print("\n--- Baralho Inicial ---")
mostrar_baralho(baralho_jogo)

# 2. Distribuir Cartas
print(f"\nDistribuindo cartas para {num_jogadores} jogadores...")
maos = dar_as_cartas(baralho_jogo, jogadores=num_jogadores, jogo=jogo_escolhido)

# 3. Exibir Mãos
print("\n--- Mãos dos Jogadores ---")
mostrar_cartas(baralho_jogo, maos)

# 4. Exibir Baralho Final 
print("\n--- Baralho Final (Sobras) ---")
mostrar_baralho(baralho_jogo)

modo_test = False;
if modo_test:
    ## Teste Geração Baralho
    print("## Teste Geração Baralho ##\n")

    print(gerar_baralho())
    print('-' * 125)
    print(gerar_baralho(com_coringa=True))
    print('-' * 125)
    print(gerar_baralho(com_coringa=True, embaralhado=True))

    ## Teste Mostrar Baralho
    print("## Teste Mostrar Baralho ##\n")

    baralho = gerar_baralho(com_coringa=True);

    mostrar_baralho(baralho)
    print('-' * 125)
    mostrar_baralho()

    ## Teste Dar as cartas
    print("## Teste Dar as cartas ##\n")

    dar_as_cartas(gerar_baralho())

    print('-' * 125)

    print('Teste Canastra de 2 jogadores embaralhado')

    dar_as_cartas(gerar_baralho(quantidade=1,embaralhado=True),2,'canastra')

    ## Teste mostrar as cartas
    print("## Teste Mostar as cartas ##\n")

    baralho_teste_mostrar_baralho=gerar_baralho()
    mostrar_cartas(baralho_teste_mostrar_baralho,dar_as_cartas(baralho_teste_mostrar_baralho))

