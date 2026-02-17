import math
import datetime
import random
import os
import time

print(math.pi)

print(math.log(16,2))


agora = datetime.datetime.now()

print(agora)

print(random.randint(1,1000))

print(os.getcwd())

print(os.listdir())

inicio = time.time()

print('Primeira linha')

time.sleep(3)

print('Segunda linha')

final = time.time()

tempo_execucao = final - inicio
print(f'O Script levou {tempo_execucao:.3f}')

print(random.randint(5, 15))
lista = [1,2,3]
print(lista.append(6))