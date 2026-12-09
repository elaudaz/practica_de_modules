
pi = 3.14159265

def area_uncirculo(radio):
    rad = float(radio)

    area = pi * rad**2
    return area

def perimetro_circulo(radio):
    rad = float(radio)

    per = 2 * pi * rad

    return per 

def area_rectangulo(base, altura):

    area = base * altura

    return area 

def perimetro_rectangulo(base, altura):

    per = 2 * base + 2 * altura 

    return per

#print (area_rectangulo(2, 4))