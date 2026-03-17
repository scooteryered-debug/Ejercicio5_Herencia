class Figura(object):
    def __init__(self, nombre):
        self.nombre = nombre
    
    def __str__(self):
        return self.nombre + " "
    
    def Dibujarfig(self):
        print("Dibujando Figura...")
    
    def EstablecerColorfig(self):
        print("Estableciendo el Color de la Figura...")
    
    def ObtenerColorfig(self):
        print("Obteniendo el Color de la Figura...")