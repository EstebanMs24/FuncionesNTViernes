#Crear una lista de 20 notas
import random
def crear_lista_notas(cantidadNotas): #La función recibe la cantidad de notas que se desea generar
    notas=[] #Lista vacia para almacenar las notas
    for _ in range(cantidadNotas): #Itera la cantidad de notas que se le indique, el guion bajo se utiliza para indicar que no se va a utilizar la variable de iteracion
        notas.append(random.randint(1,5)) #Agrega un valor aleatorio entre 1 y 5 al final de la lista de notas
    return notas #Retorna la lista de notas generada
        