#funcion para crear una lista de diccionarios
def crear_lista_diccionarios(cantidadEstudiantes):
    estudiantes=[]
    for _ in range(cantidadEstudiantes):#el guion bajo se usa para indicar que no se va a usar la variable de iteracion, en este caso el numero de estudiante
        estudiante={}
        estudiante["id"]=input("id: ")
        estudiante["documento"]=input("documento: ")
        estudiante["nombre"]=input("nombre: ")
        estudiante["esBecado"]=input("esBecado: ")
        estudiantes.append(estudiante)#agrega el diccionario del estudiante a la lista de estudiantes
    return estudiantes #devuelve la lista de diccionarios de estudiantes
        