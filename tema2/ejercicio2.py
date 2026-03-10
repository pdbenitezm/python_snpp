"""""
Escriba un programa para validar los datos de acceso ingresados por 
teclado por el usuario. Los datos leídos son user y password. Se 
deben imprimir “acceso correcto” si los valores ingresados son 
“admin” y 12345 respectivamente. En cualquier otro caso “acceso 
denegado”.
"""

user = "admin"
password = 12345

inpt1 = input("Ingrese el usuario: ")
inpt2 = int(input("Ingrese la contraseña: "))

if inpt1 == user and inpt2 == password:
    print("acceso correcto")
else:
    print("acceso denegado")