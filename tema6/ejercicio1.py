# Programa una calculadora en Python

class Calculadora:
    #atributos
    numero1 = None
    numero2 = None
    resultado = None
    historial = []
    #constructor
    def __init__(self):
        self.numero1 = 0
        self.numero2 = 0
        self.resultado = 0
        self.historial.append("Iniciando...")
    #metodos
    def cargar(self,x,y):
        self.numero1 = x
        self.numero2 = y
