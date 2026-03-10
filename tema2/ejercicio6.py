"""
Imprimir un cuadrado y un triángulo con asteriscos o cualquier otra 
letra usando la estructura de repetición for()
"""

# cuadrado 10 * 10

for i in range(5):
    for j in range(5):
        print("*", end=" ")
    print()

print("\n")
# triangulo b = 10, h = 5

for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()