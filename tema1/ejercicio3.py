### Operadores aritméticos

# imprimir la suma de 3 + 4
print("La suma de 3 + 4 es:", 3 + 4)

# resolver todas las operaciones: 10 - 4, 10 * 4, 10/4, 10%4, 10//4, 10**4

print(10 - 4)
print(10 * 4)
print(10 / 4)
print(10 % 4)
print(10 // 4)
print(10 ** 4)

# resolver la ecuación cuadrática: 2x² + 7x + 3 = 0
a = 2
b= -7
c= 3

print("La 1ra raíz de de la ecuación cuadrática es:", (-b + (b**2 - 4*a*c)**0.5) / (2*a))
print("La 2da raíz de la ecuación cuadrática es:", (+b - (b**2 - 4*a*c)**0.5) / (2*a))

# Operaciones mixtas
print("Tun chi " * 5)
print("Ja " * (2 ** 3))

# Operaciones con cadenas de texto
print("SNPP " + "CTFPPJ " + "PROGRAMACIÓN PYTHON")
# print("AULA" + 2102) # aqui tendremos un error, 2102 no es una cadena de texto. usar str()

# Operadores de comparación
print(3 < 4)
print(3 > 4)
print(3 >= 4)
print(3 <= 4)
print(3 == 4)
print(3 != 4)

print("python" > "PYTHON")
print("aaaa" >= "abaa") # Ordenacion alfabetica por ASCII
print(len("aaaa") >= len("abaa")) # Cuenta caracteres
print("python" != "python")

### Operadores lógicos
print(10 > 4 and "Z" > "A")
print(10 > 4 or "Z" > "A")
print(not(10 > 4) and "Z" > "A")