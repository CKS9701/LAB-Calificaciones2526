def convert(n):
    if n == None:
        return 0 # No presentado es un cero
    else:
        return float(n) # Se convierte la nota a número


def media_teoria(t1, t2):
    nota1 = convert(t1) # Convertimos
    nota2 = convert(t2) # las notas

    return (nota1 + nota2) / 2


def nota_cuatri(t1, t2, p):
    teoria = media_teoria(t1, t2)
    if teoria >= 4:
        practica = convert(p)
        return teoria * 0.3 + practica * 0.7
    else:
        return 0
#fedwvfdv