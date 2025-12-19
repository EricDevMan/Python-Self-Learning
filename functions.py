#Funciontions bloques de codigo que se pueden reutilziar
def suma1(a):
    a = a + 1
    return a

def x2(a):
    a = a * 2
    return a

print(suma1(x2(suma1(1))))
#expect: 5

#devuelve el tamaño de una lista
##       len()

cinco_letras = len("Hello")
print(cinco_letras)

cinco_palabras = len(["Hello","Hola","Ciao","Salut","Hallo"])
print(cinco_palabras)

## sum() devuelve la suma de todos los elementos en una lista
suma = sum([1,2,3,4,5])
print(suma)

## sorted() Funcion : devuelve una lista ordenada
lista = [54,34,2,31,60]
lista_ordenada = sorted(lista)
print(lista_ordenada)

## sort() Metodo : devuelve una lista ordenada
lista.sort()
print(lista)

print("lol",2*" hola")

album_rating = [10,2.5,9.8]
def printStuff(stuff):
    for i,s in enumerate(stuff):
        print("Album: ",i, " rating: ", s)

printStuff(album_rating)

## Collecting Arguments 
def ArtistNames (*names): #El asterisco indica que se pueden ingresar varios argumentos
    for name in names:
        print(name)
ArtistNames("Drake","Eminem","2Pac","Biggie Smalls")


# Si la variable no esta en la funcion, python buscara en el entorno global
def ACDC(x):
    print(rating)
    return x + rating
rating = 10
print(ACDC(1))


# variable: global. Variable que se puede usar en cualquier parte del codigo
def pinkFloyd():
    global sales
    sales = 1000000
    return sales
pinkFloyd()
print(sales)
