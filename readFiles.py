## Leer y escribir archivos
## 
# Ejemplo:      Ruta                  Modo => w=escribir, r=leer, a=agregar
# F1 = open("/src/backend/server.js", "w")
# F1.mode = imprimir el modo
# F1.name = imprimir el nombre del archivo
# F1.close() = cerrar el archivo

with open("prueba.txt", "r") as p1:
    file_stuff = p1.read()  ## Leer como un string
    print(file_stuff)

print(p1.closed)
print(file_stuff)

with open("prueba.txt", "r") as p1:
    file_stuff = p1.readlines() ## Leer como un array
    print(file_stuff)

    p1.seek(0) ## Mover el puntero al inicio del archivo
    file_stuff2= p1.read(5) ## Leer los primeros 5 caracteres
    print(file_stuff2)
    file_stuff2= p1.read(2) ## Leer los siguientes 2 caracteres
    print(file_stuff2)    

print(p1.closed)
print(file_stuff)

with open("prueba.txt", "r") as p1:
    file_stuff = p1.readline() ## Leer la primera linea
    print(file_stuff)          
    file_stuff = p1.readline() ## Leer la segunda linea
    print(file_stuff)          

print(p1.closed)

with open("prueba.txt", "r") as p1:
    for line in p1:            ## Imprimir linea por linea
        print(line)


