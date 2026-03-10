# 3. Crear una aplicación para jugar a los dados. Defina la función lanzar_dados()

import random

def lanzar_dados():
    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)
    print(f"Has lanzado los dados: {dado1} y {dado2}")
    print(f"Suma de los dados: {dado1 + dado2}")
    return main()

def main():
    print("Presione enter para lanzar los dados")
    input()  # Espera a que el usuario presione una tecla
    lanzar_dados()

if __name__ == "__main__":
    main()