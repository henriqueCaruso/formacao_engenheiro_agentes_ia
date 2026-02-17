# Como estruturar projetos em Python

Primeiro aprendemos a inicializar um script utilizando um ponto de entrada, sem precisar carregar todo o script

Ao executar print(__name__), o script printa o nome main, quando o script roda diretamente e o __name__ vale o nome do scirpt, quando o script está sendo importado.

Isso é importante, pois podemos chamar um conjunto de códigos dentro dessse script, que só é executado quando o script é chamado diretamente, e quando o script é apenas chamado por outro script, que só precisa utiliza-lo para usar as funções e variáveis dele, o código dentro de (if __name__ == '__main__': ), é ignorado

Por isso o pycharm já criava o primeiro arquivo do projeto com o nome main e com esse if já adicionado no código. 

Isso é muito útil para testar o código, mas servi-lo para apenas ver as definições, sem rodar o script de teste da função

---

## Importações e organizações com projetos complexos

Para exemplificar nós vemos um projeto com multiplas pastas

1- meus pacote
    1- codigo_principal.py
    2- modula_a
    3- modula_b
    4- modula_c
2- venv

Ai no codigo_principal.py, que importa todos os módulos e inicia utilizando o if __name__ == '__main__':

Mas o problema é quando nós tentamos criar um script de inicialização na raiz do projeto, exemplo:

1- meus_pacote
    1- codigo_principal.py
    2- modula_a
    3- modula_b
    4- modula_c
2- venv
3- main.py

Ai qunando tentamos fazer import do meus_pacotes.codigo_principal

pois mesmo que o codigo_principal consiga fazer a importação, o main não consegue achar os módulos de impostação, pois o main não está no mesmo nível do path do arquivo.

Para resolver esse problema, podemos fazer diversos tipos de gambiarra, mas aqui está a forma correta de solucionar o problema.

Instalar os módulos dentro do nosso venv e
Importar os módulos sempre referenciando da pasta raiz, para sempre evitar

1- Criar o arquivo __init__.py na raiz do módulo
2- pip install setuptools
3- na raiz do projeto, criar o arquivo setup.py 
    - from setuptools import setup, find_packages()
    - setup (name="meuProjeto", packages=find_packages())
4- ai no terminal usamos o comando pip install -e .
    - Isso vai instalar os pacotes dentro do ambiente virtual
    - Utilizando o "-e" nós podemos sempre editar e instalar dinamicamente o pacote que está instalado
  




