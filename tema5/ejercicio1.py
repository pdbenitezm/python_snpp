"""
Crear una aplicación Python  que muestre una lista de 
aplicaciones de Windows y las permita invocar utilizando un 
dato ingresado por teclado. Las aplicaciones pueden ser el 
bloc de notas, la calculadora…
"""

import os
import time
def main():
    print("-"*10)
    print("Menu principal")
    print("-"*10)
    print("1. Bloc de notas")
    print("2. Calculadora")
    op = int(input("Ingrese una opción: "))
    if op == 1:
        os.system("notepad")
        os.system("cls")
        return main()
    elif op == 2:
        os.system("calc")
        os.system("cls")
        return main()
    else:
        print("Opción no válida, intente nuevamente")
        time.sleep(0.3)
        os.system("cls")
        return main()

if __name__ == "__main__":
    main()