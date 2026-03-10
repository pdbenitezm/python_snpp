"""
Modifique el programa anterior para que las calificaciones 
permitidas solo sean 1 al 5.
"""

notas = []
trig1 = True

while trig1 == True:
    nota = int(input("Ingrese la calificación del alumno n°" + str(len(notas)+1) + " (0 para terminar): "))
    if nota == 0 or nota < 0:
        trig1 = False
        break
    if nota < 1 or nota > 5:
        print("La calificación debe ser entre 1 y 5. Intente nuevamente.")
    else:
        notas.append(nota)
        continue
promedio = sum(notas) / len(notas)
print("El promedio general de las calificaciones es:", promedio)