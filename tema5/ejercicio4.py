# 2.Utilizar la librería random para las siguientes pruebas

import random

# Letra aleatoria
print(random.choice('Hola mundo'))
# Elemento aleatorio
random.choice([1,2,3,4,5])
# Dos elementos aleatorios
random.sample([1,2,3,4,5], 2)
# Barajar una lista, queda guardado
lista = [1,2,3,4,5]
random.shuffle(lista)
print(lista)