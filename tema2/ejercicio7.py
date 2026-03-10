"""
Ejercicios prácticos sobre bucles

XATACA 2018
Los matemáticos están de fiesta, ya que pueden presumir que una de sus más arraigadas
obsesiones sigue viva, que es la búsqueda de números primos. Hoy tenemos un nuevo
número primo con 23.249.425 dígitos, es decir, un millón de dígitos más que el
anterior descubierto a finales de 2015.
Ahora mismo, GIMPS y la Fundación Electronic Frontier están a la espera de descubrir el
"Santo Grial de los números primos", que será el primero que contenga 100 millones de
dígitos. El responsable de esta nada sencilla tarea se hará acreedor a un premio de 150.000
dólares y por supuesto el reconocimiento mundial.

7. Desarrollar un programa que encuentre números
primos. ¿Quién se lleva el premio de la sala?

8. Mejora el programa para que sea más eficiente y rápido
a la hora de buscar números primos
"""

num_p = 0
num = int(input("Ingrese un número para verificar cuantos números primos tiene: "))
for i in range(0, num + 1):
    if i % 2 != 0:
        num_p = num_p + 1
print("El número de números primos menores o iguales a", num, "es:", num_p)