import difflib
'''
difflib se usa par comparar una secuencia, por ejemplo en este caso se usa para
comparar elementos en una tabla y asi no incluir elementos que son iguales
pero estan mal escritos
digamos ya esta Lechuga
si escribo lehusa, no lo mete porque es igual o similar a Lechuga
'''
comida = []#Lista donde se almacenan los inputs

while True:
    fer_input = input("Comida: ").lower()#Esto cuando inicie el programa te pedira escribir la comida, ingrediente
    coincide = difflib.get_close_matches(fer_input, comida, n=1, cutoff=0.8)#usamos difflib para comparar el valor de la entrada con la lista

    #Aqui le decimos que si el valor de salir, slir, aslir, etc es similar, cierra el bucle y ya no pide mas ingredientes
    if fer_input == 'salir' or difflib.get_close_matches(fer_input, ['salir'], n=1, cutoff=0.6):
        print('ADIOS')
        #Aqui lo que hace es crear un archivo con los elementos de guardados en la lista y crea un archivo
        with open('C:/Users/plata/Downloads/nutricion/comida.txt', 'w') as f:
            for elemento in comida:
                f.write(f"{elemento}\n")
        break
    #Si alguna entrada esta repetida no lo agrega y pide de nuevo la comida
    elif fer_input in comida or coincide:
        print('comida repetida')
    else:
        #Si no esta repetida la agrega
        comida.append(fer_input)
        print('Comida en condiciones')

print (comida)#Imprime la lista con todos los elementos