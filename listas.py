# Necesito crear un programa que almacene una lista de 200 notas

import random
notas=[]
for i in range(5):
    notaSimulada=random.randint(1,5)
    notas.append(notaSimulada) #Agrega un valor al final de la lista


    
#Metodos para transformar, modificar o administrar listas
notas.insert(0,80) #Agrega un valor en el indice que se indique, si el indice no existe, lo crea
notas.remove(80) #Elimina el primer valor que se indique, si hay mas de un valor igual, solo elimina el primero que encuentre
notas.pop(0) #Elimina lo que este en el indice que se indique
notas.sort(reverse=True) #Ordena la lista de mayor a menor, si se omite el parametro reverse, ordena de menor a mayor
notas.clear() #Elimina todos los elementos de la lista, dejandola vacia
print(notas)

