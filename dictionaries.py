# Diccioanrios:
# Almancenan datos por medios de un ID unico y no un indice
# Key  | Value

#  S1  | "La la"
#  S2  | "Doggie style"
#  S3  | "Equilibrio espiritual"

# Ejemplo:
gogo={"key1":1, "key2": "2", "key3":[3,3,3], "key4":(4,4,4), ('key5'):5}

print(gogo["key1"])

# Agregar un nuevo elemento al diccioanrio
gogo['1984'] = 'George Horwel'
print(gogo)

# Borrar un elemento del diccionario
del(gogo['key2'])

# Verificar si un elemento esta en el diccionario
print('la la' in gogo) # false o true

# Como ver todas las claves del diccionario  
print(gogo.keys())

# Como ver todos los valores del diccionario
print(gogo.values())