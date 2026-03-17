from Herencia1.figura import Figura

class Triangulo(Figura):
    def __init__(self, nombre, base, altura):
        super().__init__(nombre)
        self.base = base
        self.altura = altura 
        
    def __str__(self):
        return super().__str__() + " " + str(self.base) + " " + str(self.altura)
    
    def Dibujartr(self):
        print("Dibujando el Triangulo...")
    
    def EstablecerColortr(self):
        print("Estableciendo el Color del Triangulo...")
    
    def ObtenerColortr(self):
        print("Obteniendo el Color del Triangulo...")