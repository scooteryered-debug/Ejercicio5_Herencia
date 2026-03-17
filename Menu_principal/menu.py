from Herencia2.circulo import Circulo
from Herencia2.triangulo import Triangulo
from Herencia2.rectangulo import Rectangulo

def menu():
    cir = Circulo("Circulo", 100)
    tri = Triangulo("Triangulo ", 10, 200)
    rec = Rectangulo("Rectangulo", "(5,2)", "(50,20)")
    
    while True:
        print(":: Menú ::")
        print("1. Circulo")
        print("2. Triangulo")
        print("3. Rectangulo")
        print("4. Salir")
        OP = int(input("Ingrese la opción: "))
        match(OP):
            case 1:
                print(cir)
                cir.Dibujarfig()
                cir.Dibujarcirc()
                cir.EstablecerColorfig()
                cir.EstablecerColorcirc()
                cir.ObtenerColorfig()
                cir.ObtenerColorcirc()
                print()
            case 2:
                print(tri)
                tri.Dibujarfig()
                tri.Dibujartr()
                tri.EstablecerColorfig()
                tri.EstablecerColortr()
                tri.ObtenerColorfig()
                tri.ObtenerColortr()
                print()
            case 3:
                print(rec)
                rec.Dibujarfig()
                rec.Dibujarrec()
                rec.EstablecerColorfig()
                rec.EstablecerColorrec()
                rec.ObtenerColorfig()
                rec.ObtenerColorrec()
                print()
            case 4:
                print("Hasta pronto... ")
                break
            case _:
                print("Valor Invalido, vuelva a ingresar")               
                print()
    