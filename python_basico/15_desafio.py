# Crie um jogo do estados, onde o usuário tenta responder o nome da capital de cada estado do Brasil
# O jogo pergunta ao usuário Qual a capital do Estado x?
# Após cada pergunta o usuário pode escolher parar o jogo ou continuar para a próxima pergunta.
# Quando parar, o jogo mostra quantas perguntas foram acertadas e porcentagem de acertos

capitais_brasil = {
    'Acre': 'Rio Branco',
    'Alagoas': 'Maceió',
    'Amapá': 'Macapá',
    'Amazonas': 'Manaus',
    'Bahia': 'Salvador',
    'Ceará': 'Fortaleza',
    'Distrito Federal': 'Brasília',
    'Espírito Santo': 'Vitória',
    'Goiás': 'Goiânia',
    'Maranhão': 'São Luís',
    'Mato Grosso': 'Cuiabá',
    'Mato Grosso do Sul': 'Campo Grande',
    'Minas Gerais': 'Belo Horizonte',
    'Pará': 'Belém',
    'Paraíba': 'João Pessoa',
    'Paraná': 'Curitiba',
    'Pernambuco': 'Recife',
    'Piauí': 'Teresina',
    'Rio de Janeiro': 'Rio de Janeiro',
    'Rio Grande do Norte': 'Natal',
    'Rio Grande do Sul': 'Porto Alegre',
    'Rondônia': 'Porto Velho',
    'Roraima': 'Boa Vista',
    'Santa Catarina': 'Florianópolis',
    'São Paulo': 'São Paulo',
    'Sergipe': 'Aracaju',
    'Tocantins': 'Palmas'
}

print('Bem Vindo ao Jogo Capitais do Brasil!\n')

tentativas = 0;
acertos = 0;

for estado, capital in capitais_brasil.items():
    resposta_certa = input(f'Qual a capital do estado de {estado}?').lower() == capital.lower()
    if resposta_certa:
        print('Correto! Parabéns')
        acertos += 1
    else:
        print(f'Errado, na verdade a capital de {estado} é {capital}\n')
    tentativas += 1
    
    continuar = input(f'Você deseja continuar para a próxima pergunta? ("S" para continuar ou "N" para parar")')
    while continuar.upper() not in ("S", "N"):
        continuar = input(f'Escolha S ou N para Continuar ou parar o jogo')
    if continuar.upper() == "N": break;

print(f"Ótimo jogo!\n Você acertou {acertos} das {tentativas} tentativas.\n Sua porcentagem de acertos foi de {(acertos / tentativas) * 100}")