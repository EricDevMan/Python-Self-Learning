## trabajar con pandas
import pandas as pd #importacion de la libreria pandas
csv_path = 'file1.csv' # ruta del archivo
df = pd.read_csv(csv_path) # leer el archivo csv y convertirlo a un dataframe
print(df) # imprimir un dataframe

df.head() # Mostrar las primeras 5 filas del dataframe
df.tail() # Mostrar las ultimas 5 filas del dataframe

## _____Leer archivos de excel_____

xlsX_path = 'file1.xlsx' # ruta del archivo de excel
df2 = pd.read_excel(xlsX_path) # leer el archivo .xslx y convertirlo a un dataframe
df2.head() # Mostrar las primeras 5 filas del dataframe
df2.tail() # Mostrar las utlimas 5 filas del dataframe

## _____Dataframes_____
data = {
    'Nombre': ['Ana', 'Luis', 'Carlos', 'Marta'],
    'Edad': [28, 34, 29, 42],
    'Ciudad': ['Madrid', 'Barcelona', 'Valencia', 'Sevilla']}

personas = pd.DataFrame(data) # Crear un dataframe apartir de un diccionario
print(personas) #dataframe 

## Cortar un dataframe y crear otro
x = personas[['Nombre']]
print(x)
y = personas[['Ciudad', 'Edad']]
print(y)

## Buscar en un dataframe
## LAS POSISCIONES SON COMO LOS ARRAYS -> Van desde 0

##      fila | Columna
print(personas.ix[0, 0]) # Ana     \
print(personas.ix[3, 2]) # Sevilla  |>>> Posicion cartesiana
print(personas.ix[1, 'Edad']) #34  /

print(personas.ix[0]) # Toda la fila 0
print(personas.ix[0, 2]) # Toda la fila 0, columna 2

print(personas.ix[0:1, 1:2]) # Cortar filas y columnas            \
print(personas.ix[0:2, 'Nombre':'Edad']) # Cortar filas y columnas/   Cortar filas
print(personas.loc[personas['Edad'] > 30]) # Buscar en el dataframe

##________ Guardar datos con pandas ________
print(personas['Nombre'].unique()) ## solo los nombre unicos
print(personas['Edad']>30) ##Lista de booleanos segun la condicion | True o False
print(personas[personas['Edad']>30]) ## filtrar el dataframe con la condicion | Solo las filas

##Guardar en un archivo .csv
personasMayores30 = personas[personas['Edad']>30]
personasMayores30.to_csv('Mayores30.csv')
