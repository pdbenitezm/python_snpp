"""
1. Crear una aplicación que utilice funciones para cargar una lista y 
otra para imprimir el contenido.
"""
import os
lista = []
def cargar_lista():
    cont=input("Ingrese un elemento a la lista en la posición " + str(len(lista)) + " (0 para terminar): ")
    while True:
        if cont == "0":
            os.system("cls")
            return main()
        else:
            lista.append(cont)
            return cargar_lista()

def imprimir_lista(lista):
    os.system("cls")
    print("-"*20)
    for i in range(len(lista)):
        print(lista[i],end=" ")

def main():
    print("-"*10)
    print("Menu principal")
    print("-"*10)
    print("1. Cargar lista")
    print("2. Imprimir lista")
    op = int(input("Ingrese una opción: "))
    if op == 1:
        cargar_lista()
    elif op == 2:
        imprimir_lista(lista)
    else:
        print("Opción no válida, intente nuevamente")
        main()

if __name__ == "__main__":
    main()