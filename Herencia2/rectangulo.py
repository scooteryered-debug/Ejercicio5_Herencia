from Herencia1.figura import Figura

class Rectangulo(Figura):
    def __init__(self, nombre, punto1, punto2):
        super().__init__(nombre)
        self.punto1 = punto1
        self.punto2 = punto2
        
    def __str__(self):
        return super().__str__() + " " + self.punto1 + " " + self.punto2
    
    def Dibujarrec(self):
        print("Dibujando el Rectangulo...")
    
    def EstablecerColorrec(self):
        print("Estableciendo el Color del Rectangulo...")
    
    def ObtenerColorrec(self):
        print("Obteniendo el Color del Rectangulo...")