## IMPORTANTE
## NO NOMBRAR TU ARCHIVO COMO "numpy.py"
## Ya que de este modo se llamara a si mismo y no a la libreria numpy

#Importamos la libreria numpy
import numpy as np

# Convertir un array con arrays en un array 2D o matriz
a = [ [123, 2, 1], 
    [3, 2, 5],
    [23, 14, 2] 
    ]
b = np.array(a) # De este modo se convierte en una matriz
print(b)

# Imprimir el numero de dimenesiones de nuestra matriz
print(b.ndim)

# Imprime el tamaño del array por cada dimension
print(b.shape) 

# Imprime el numero total de elementos en la matriz
print(b.size)

# Acredemos a los indices del array 2D
print(b[1,2]) # salida: 5
print(b[0,0]) # salida: 123

## SLICING EN ARRAYS 2D
print(b[0:2, 2]) # Salida: [1,5]    

print(b[0:2,1:3]) 
# Salida: [[ 2,1]
#         [  2,5 ]]

## Operaciones con arrays 2D

lol = [[1,2]]

nose = [[5,6]]

x = np.array(lol)
y = np.array(nose)

z = x + y # Suma de elementos por posicion con arrays 2D
print(z)

# Multiplicaiones con scalar
print(x * 2)

# Multiplicar con Hadamard
print(x * y)

print(np.dot(x,y))

# Multiplicacio es de matrices
## IMPORTANTE: Comprobar que las columna del primer array sean iguales a las filas del segundo array
