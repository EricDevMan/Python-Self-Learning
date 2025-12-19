##___________Escribir en un archivo_______________

## Si el archivo no existe, lo crea. NOTA: SOBREESCRIBE EL ARCHVO

f1 = open("prueba2.txt", "w") # "w" para modo lectura
f1.write("Lina agrada 1\n")
f1.write("Lina agrada 2\n")
f1.close()
f1 = open("prueba2.txt", "r") # "w" para modo lectura
doc = f1.read()
print(doc)

Lineas = ["Linea agregada 3\n", "Linea agregada 4\n"]
with open("prueba2.txt", "w") as f2:
    for linea in Lineas:
        f2.write(linea)

with open("prueba2.txt", "a") as f2: # "a" para agregar SIN SOBREESCRIBIR
    f2.write("Linea agregada 5\n")

f3 = open("prueba2.txt", "r")
doc = f3.read()
print(doc)


#___________Copiar contenido de un archivo a un nuevo archivo_______________
with open("prueba.txt", "r") as f4: # linea 1 linea 2, linea 3, linea 4, linea 5
    with open("prueba3.txt", "w") as f5: # archivo nuevo: prueba3.txt
        for linea in f4:
            f5.write(linea)

f6 = open("prueba3.txt", "r")
nose = f6.read()
print(nose)