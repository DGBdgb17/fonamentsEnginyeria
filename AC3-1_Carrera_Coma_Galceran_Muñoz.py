# Suponemos que esta actividad es la de los numeros aleatorios que hemos hecho en clase.
# La de la generación de datos para pasar temperaturas de C a F está entregada en la otra entrega.

import random

random.seed(55)

numeros = []
for _ in range(5):
  numeros.append(random.randrange(1, 11))

print(numeros)