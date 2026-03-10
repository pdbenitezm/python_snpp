# Dados dos números leídos por teclado, imprimir el mayor y si es par o impar

num1 = int(input("Ingrese el primer número: "))
num2 = int(input("Ingrese el segundo número: "))

# ver si es par o impar

if num1 > num2:
    print("El número mayor es:", num1)
    if num1 % 2 == 0:
        print(num1, "es un número par")
    else:
        print(num1, "es un número impar")
else:
    print("El número mayor es:", num2)
    if num2 % 2 == 0:
        print(num2, "es un número par")
    else:
        print(num2, "es un número impar")
    