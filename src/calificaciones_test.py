from calificaciones import *

def test_media_teoria(t1, t2):
    print("La media de teoría es", media_teoria())

def test_nota_cuatri(t1, t2, p):
    print("La nota final del cuatrimestre es", nota_cuatri(t1, t2, p))

if __name__ == "__main__":
    test_nota_cuatri(9.1, 7.2, 8.1)
    test_nota_cuatri(4.0, 6.0, 5.0)
    test_nota_cuatri(4.0, 3.0, None)
    test_nota_cuatri(None, 3.0, None)
    test_nota_cuatri(9.0, None, 4.5)
    test_nota_cuatri(9.0, None, None)
    test_nota_cuatri(None, None, None)