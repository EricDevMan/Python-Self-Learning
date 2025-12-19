######## Tuplas: Estructura ordendas y secuenciadas de elementos ######
# INMUTABLES

tupla = (0,1,2,3,4,5,6,7)

print("Ejemplos de tuplas", tupla)

#Se puede acceder a los elementos de una array o tupla de la siguiente manera

# Index normal 
#           0  1  2  3  4  5  6  7
# tupla = ( 1, 2, 3, 4, 5, 6, 7, 8)

print("Elemento final de la tupla: ", tupla[7])

# Index inverso
#          -8 -7 -6 -5 -4 -3 -2 -1
# tupla = ( 1, 2, 3, 4, 5, 6, 7, 8)

print("Elemento final de la tupla(tambien): ", tupla[-1])

#______ Adicion de elementos a tuplas _______
tupla2 = tupla + ("a", "b")
print("tupla2 = tupla + (a, b)")
print(tupla2)

#  LAS TUPLAS SON INMUTABLES
#  tupla[2] = 7 NO

#_____ Slicing _______

# Primeros 3 elementos
print(tupla[0:3])

# Ultimos 3 elementos
print(tupla[5:8])

#_____ Nesting Tuples _______ 
# Tuplas o listas anidadas o compuestas
#          0 , 1, [2][0] [2][1]  [3]   [4][0]  [4][1][0] [4][1][1]
tuplaNT = (1, 2, ( 3,    4),      "a", ("b",   ("hola,     adios")))

####### Listas: Estructura ordendas y secuenciadas de elementos #######
# MUTABLES

Lista = [0, 1, 2, 3, 4, 5, 6, 7]

print("Ejemplos de una lista", Lista)

#_____ Nesting Listas _______ 
# Listas o tuplas anidadas o compuestas

ListaCompleja = [1, 2, ["a", "b"], (3, "asshole", None)]
print(ListaCompleja)

#_____ Indexacion ________

# Index normal 
#           0  1  2  3  4  5  6  7
# Lista = ( 0, 1, 2, 3, 4, 5, 6, 7 )
print("Elemento final de la Lista: ", Lista[7])

# Index inverso
#          -8 -7 -6 -5 -4 -3 -2 -1
# Lista = ( 0, 1, 2, 3, 4, 5, 6, 7 )
print("Elemento final de la Lista(tambien): ", Lista[-1])

#_____ Slicing Strings _______

# Primeros 3 elementos
print(Lista[0:3])

# Ultimos 3 elementos
print(Lista[5:8])

# Elementos salteados en 2
print(Lista[0::2])
print(Lista[1::2])

#______ Adicion de elementos a listas _______
lista2 = Lista + ["a","b"]
print("lista2 = Lista + (a, b)")
print(lista2)

Lista.extend(["jajaja, lol"]) # Lista = Lista + jajaja + lol
print(Lista)

Lista.append(["hola, adios"]) # Lista = Lista + ["hola, adios"]
print(Lista)

# Funcion: del
# sirve para borrar elementos en una lista pasando como argumemento el indice del elemento que queremos borrar

del(Lista[-1]) # Borra el ultimo elemento
print(Lista)

# Funcion de array: .split
# sirve para convertir una lista de elementos a un string con los grupos de elementos separados por un espacio
# Ejem: "hola mundo".split() -> ["hola","mundo"]
print("hola mundo".split())

# Tambien se usa para seprar elementos por un determinado caracter
print("Aloha,oh,Aloha,oh".split(","))

#_______ Alias ________
# Se trata de Asignar a una varaible el valor de un objeto y de este modo ambos estan conectados
Alias = Lista

print(Alias[0])
print(Lista[0])

Alias[0] = "chango" # chango deberia ser el primer valor tanto del array "Lista" como el de "Alis"

print(Alias[0])
print(Lista[0])

#_______Clonacion_______
# Se trata de copiar todo un objeto a una nueva variable, en vez de que referencien al mismo objeto
clon = Lista[:]
clon = ["hola mundo"] 
print(Lista)
print(clon)

