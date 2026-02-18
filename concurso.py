# crear una lista de 200 notas

# en Python debo usar librerias para facilitar el tabajo, en este caso usare la libreria random para generar las notas de forma aleatoria
import random

# genera un numero aleatorio entre 0 y 100
numeroAleatorio = random.randint(1, 5)
# la f sirve para poder hacer concatenacion con variables dentro de un string
print(f"El numero aleatorio generado es: {numeroAleatorio}")

notas = []
for i in range(5):

    nota = random.randint(1, 5)  # genera un numero aleatorio entre 1 y 5
    # Como agregar un elemento a una lista, se usa el metodo append
    notas.append(nota)  # agrega el numero aleatorio a la lista de notas
print(f"La notas generada es: {notas}")  # imprime la lista de notas generadas

#probando los metodos de las listas(list methods)
#notas.insert(2,4)# inserta el numero 4 en la posicion 2 de la lista de notas
#notas.remove(2) # elimina el numero 2 de la lista de notas
#notas.pop(0) # elimina el primer elemento de la lista de notas, en este caso el numero 1
#notas.sort(reverse=True) # ordena la lista de notas de menor a mayor
#valor=notas.index(4) # devuelve la posicion del numero 4 en la lista de notas
#notas.clear() # elimina todos los elementos de la lista de notas

