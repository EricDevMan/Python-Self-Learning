# Sets: Collecciones de elementos
# - No estan ordendos los elementos
# - Solo almacena elementos unicos

# Ejemplo de set: 
set1 = {"adbul","zacarias","juan","mateo"}
print(set1)

# Ejemplo de set con duplicados: 
set2 = {"adbul","zacarias","zacarias","juan","mateo","zacarias"}
print(set2)

#______ Function-set() ______

Lista_Rolas = ["Yo nunca vi television", "31 minutos", "31 minutos"]
Lista_Rolas = set(Lista_Rolas)
print(Lista_Rolas)

#______ Set operations _______
# .add: Añade un elemento al set
Lista_Rolas.add("lala")
print(Lista_Rolas)

# .remove: Quita un elemento del set
Lista_Rolas.add("Yo nunca vi television")
print(Lista_Rolas)

# in: Busca un elemento EXISTENTE del set. Retorna true o false
print("lala" in Lista_Rolas) # True 

#______ Set Mathematical operations _______
#        &    
# Son todos los elementos que estan en el Set1 y el Set2. Retorno lo elementos coincidentes
print(set1 & set2)

# .union
# Crea un nuevo set con todos los elementos juntos
set3 = set1.union(set2)
print(set3)

# .issubset
# Retorna true o false si un set coincide con los elementos de otro set
print(set1.issubset(set2))