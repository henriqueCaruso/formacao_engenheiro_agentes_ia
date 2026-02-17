# Ambientes Virtuais

Aqui sim ta um tema que é bem importante revisar, pois quem nunca fez merda, ou teve conflito com ambiente virtuais, ou quem nunca criou um venv dentro de outro venv, ainda não virou adulto kkkk


## O que são ambientes virtuais em python?

Começando vendo um exemplo de como um usuário criou um projeto com python 3.12 

Depois outra pessoa pega o mesmo pyton mas cria um projeto com o pandas em outra versão

da ruim

Ai nós precisamos criar um venv para cada projeto, onde nós instalamos bibliotecas do zero para cada projeto.

basicamente criamos uma nova cópia do python, para evitar erros de conflito

Eu prefiro usar o uv

### Como criar e gerenciar um venv

primeiro verificamos oque tem instalado no pip global

```bash
pip list
```
Depois aprendemos como inicializar o venv

```bash
pithon -m venv nome_do_venv
```
Ativar venv

```bash
nome_do_venv\Scripts\activate
```

AI nós vemos o nome do ambiente antes do path no terminal


```bash

```
Desativar venv

```bash
deactivate
```

Dica utilizar o pip freeze e copiar o nome das dependencias para um arquivo chamado requirements.txt

pip freeze > requirements.txt

```bash
pip install -r requirements.txt
```


---

Por fim, como selecionar o interpretador de Python nas IDEs

Mostrando o exemplo dos 2 projetos, onde cada um tem seu venv

Ai ele mostra como abrindo o projeto e executando o python pelo botão padrão, acontece um erro.

Mas isso poderia ter sido evitado se tivéssemos ativado o venv

ou podemos apenas selecionar o python dentro do venv que é identificado automaticamente pela maioria das IDEs

No pycharm por exemplo podemos criar novos imterpretadores ou criar um ambeinte virtual

