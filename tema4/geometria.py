import math

def menu():
    print("1. Calular area triangulo")
    print("2. Calcular perimetro triangulo")
    op = input("Opcion: ")
    return op

def getAreaTriangulo(base, altura):
    return (base * altura) / 2

def getPerimetroTriangulo(lado1, lado2, lado3):
    return lado1 + lado2 + lado3

def getAreaRectangulo(largo, ancho):
    return largo * ancho

def getPerimetroRectangulo(largo, ancho):
    return 2 * (largo + ancho)

def getAreaElipse(radio, excentricidad=1):
    pass

def getPerimetroElipse(radio):
    return 2 * math.pi * radio

if __name__ == "__main__":
    while True:
        opcion = menu()
        if opcion == "1":
            base = float(input("Base: "))
            altura = float(input("Altura: "))
            resultado = getAreaTriangulo(base, altura)
            print(f"El area del triangulo es: {resultado} u²")
        elif opcion == "2":
            l1 = float(input("Lado 1: "))
            l2 = float(input("Lado 2: "))
            l3 = float(input("Lado 3: "))
            resultado = getPerimetroTriangulo(l1, l2, l3)
            print(f"El perimetro del triangulo es: {resultado} u")
