"""
2. Crear una aplicación agenda para guardar el nombre y el teléfono
"""
import os
agenda = {}
def cargar_agenda():
    nombre = input("Ingrese el nombre del contacto (0 para terminar): ")
    while True:
        if nombre == "0":
            os.system("cls")
            return main()
        else:
            telefono = int(input("Ingrese el teléfono del contacto: "))
            agenda[nombre] = telefono
            return cargar_agenda()
def main():
    print("-"*10)
    print("Menu principal")
    print("-"*10)
    print("1. Cargar agenda")
    print("2. Imprimir agenda")
    op = int(input("Ingrese una opción: "))
    if op == 1:
        cargar_agenda()
    elif op == 2:
        os.system("cls")
        print("-"*20)
        print(agenda)
    else:
        print("Opción no válida, intente nuevamente")
        main()

if __name__ == "__main__":
    main()