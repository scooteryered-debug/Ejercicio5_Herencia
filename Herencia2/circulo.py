from Herencia1.figura import Figura

class Circulo(Figura):
    def __init__(self, nombre, radio):
        super().__init__(nombre)
        self.radio = radio
        
    def __str__(self):
        return super().__str__() + " " + str(self.radio)
    
    def Dibujarcirc(self):
        print("Dibujando Circulo...")
    
    def EstablecerColorcirc(self):
        print("Estableciendo el Color del Circulo...")
    
    def ObtenerColorcirc(self):
        print("Obteniendo el Color del Ciruclo...")