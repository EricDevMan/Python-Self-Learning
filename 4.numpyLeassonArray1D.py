## IMPORTANTE
## NO NOMBRAR TU ARCHIVO COMO "numpy.py"
## Ya que de este modo se llamara a si mismo y no a la libreria numpy

#Importamos la libreria numpy
import numpy as np

#Convertimos un array de lista a un array D1(array unidimesnsional de numpy)
b = np.array([0, 1, 2, 3, 4])

print(b) # se imprime el array
print(b.size) # se imprime el tamaño del array
print(b.ndim) # se imprime la cantidad de dimensiones del array
print(b.shape) # imprime la tamaño del array por cada dimension
print(b.dtype) # Imprime el tipo de dato del array

print(type(b))

# Slicing en numpy
c = np.array([123,2,3,5,4,90])
d = c[1:5] # Tomo el elemento 1 hasta el 4 para hacer otro array
print(d)

c[4:6] = 1,2 # Cambio los valores del array "c" por nuevos valores
print(c)

## Operaciones con numpy
# Suma y resta de vectores

u = np.array([1,0])
v = np.array([0,1])

u1 = np.array([3,2])
v1 = np.array([5,1])

z1 = u + v # Suma de vectores con numpy
print(z1)

z2 = u - v # Resta de vectores con numpy
print(z2)

# Suma con un escalar
z6 = u + 1
print(z6)

# Multiplicaciones con un scalar
z3 = u*3 # Multiplicacion de un vector por un scalar. Escalar por los valores del vector
print(z3)

# Producto de vectores ( Hamdamard "°" )
z4 = u1 * v1 # Producto de vectores elemento a elemento
print(z4)

# Produco de punto o "doc product" ( . )
z5 = np.dot(u1, v1) # Producto entre 2 vectores 

## Funciones Universales en numpy 
d = np.array([1,2,3,4])
d_prom = d.mean() # Promedio de los valores del elemento del array
print(d_prom) 

d_max = d.max() # Valor maximo del array
print(d_max)

# Ejemplo con varias funciones
ejem = np.array([0, np.pi/2, np.pi])
print(ejem)

ejem_sin = np.sin(ejem) # Aplicarle el seno a cada elemento del array
print(ejem_sin)

# Repartir valores de manera unifome en un array con numpy
ejem2 = np.linspace(1,4, num=7)
print(ejem2) # Crea un array asi: [1, 1.5, 2, 2.5, 3, 3.5, 4]

# Ploting expresiones matematicas
x = np.linspace(0, 2*np.pi, 100)
y = np.sin(x)

import matplotlib.pyplot as plt
plt.plot(x, y)