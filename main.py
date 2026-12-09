def imp():
    import operaciones.geometria as geo
    import operaciones.matematica as mat

    print(mat.multiplicacion(10, 5))
    print(mat.division(10, 5))
    print(geo.area_rectangulo(10, 5))
    print(geo.perimetro_rectangulo(10, 5))

imp()


#https://stackoverflow.com/questions/1250103/attributeerror-module-object-has-no-attribute