#1 escribe un programa que solicite al usuario dos numeros y muestere el resultado de la division


num1 = 0 # se inicvialica  num 1 en 0 para que sea falso 

while True:

    try:
        if num1:
            print("------------------")
        else: # el primer paso es en esta parte if else 

            num1 = float(input ("primer numero\t"))
            num2 = float(input("segundo numero que no sea cero\t"))
        
        res = num1 / num2

        print ( f"la respuesta es {res}")

        break # esta parte del codigo no corre hasta que haya resuelto el calculo y impreso el resultado 

    except: # si el numero 2 no es un numero valido te pone este error y despues va a re intentar el while loop

        num2 = float(input( f"el segundo numero metido fue 0 mete otro numero\t"))


# una lista de almenos 5 numeros que el usuario modifica y scamos el 1 3 y 5 

nom = [] # inicialicamos una lista vacia 

while True:

    num_metido = int(input("que numero quere meter\t")) # desde aqui se introduce el primer numero 
    
    while num_metido != 0: # se revisa que el numero de diferente a zero 

        nom.append(num_metido) # .append agrega un articulo a la lista en este caso el articulo es num_metido 

        num_metido = int(input("que numero quere meter\t"))  #y pedimos un numero para la proxima vuelta del loop si es zero el loop se cierra 

    try:# aqui se r intenta ver si la lista es valida y termina con el break si esta bien 
        
        print( f"el primer {nom[0]} el terther {nom[2]} el quinto {nom[4]}")

        break

    except: # si no termina con el break es por que el nom[4] no existe o no es valido  y re intenta el loop inicial 
        
        print("no a ingresado suficientes numeros continue")

        #num_metido = True
        

filename = input("ingresael nombredel archivo")
try:
    file = open(filename,"r")
    content = file.read()
    print(content)

finally:
    file.close()
    print("el archivo a sido cerado")