"""
Escriba un programa que recibe las calificaciones de los alumnos de 
la materia de Programación Python e imprime el promedio general. 
El programa se detiene cuando lee el número cero. Tenga en cuenta 
que se desconoce cuantas calificaciones serán introducidas.
"""

notas = []
trig1 = True

while trig1 == True:
    nota = int(input("Ingrese la calificación del alumno n°" + str(len(notas)+1) + " (0 para terminar): "))
    if nota == 0 or nota < 0:
        trig1 = False
    else:
        notas.append(nota)
        continue
promedio = sum(notas) / len(notas)
print("El promedio general de las calificaciones es:", promedio)