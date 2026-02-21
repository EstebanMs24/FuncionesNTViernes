def crear_lista_estudiantes(cantidadEstudiantes):
    estudiantes=[] #Lista vacia para almacenar los estudiantes
    for i in range(cantidadEstudiantes): #Itera la cantidad de estudiantes que se le indique
        estudiante={} #Diccionario vacio para almacenar los datos de cada estudiante
        estudiante["id"]=input("id: ") 
        estudiante["nombres"]=input("nombres")
        estudiante["documento"]=input("documento: ")
        estudiante["correo"]=input("correo: ")
        estudiante["telefono"]=input("telefono: ")
        estudiante["promedio"]=input("promedio: ")
        estudiante["semestre"]=input("semestre: ")
        estudiante["esBecado"]=input("Tienes Beca?: ")
        estudiantes.append(estudiante) #Agrega el diccionario del estudiante a la lista de estudiantes
    return estudiantes #Retorna la lista de estudiantes

#Invocando la funcion
resultado=crear_lista_estudiantes(2)
print(resultado)
        