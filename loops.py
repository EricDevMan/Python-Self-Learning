#
# Range. Secuencia numerica que va desde 0 hasta la cantidad de numeros escrita

# Cuando el numero es positivo siempre inciara desde 0
r1 = range(3) # 0,1,2
for i in r1:
    print(i)

# Este iniciara desde 3 y llegara hasta la catidad de numeros para llegar a 6
r2 = range(3,6) # 3,4,5
for i in r2:
    print(i)

#Loop: for
color = ["red","blue","green","orange","purple"]
for i in range(5):
    color[i] = "white"
print(color)

color2 = ["red","blue","green"]
for square in color2:
    print(square)

color3 = ["red","yellow","green"]
for i,square in enumerate(color3):

    square
    i

#Loop: while
squares = ["orange","orange","orange","purple","orange"]
new_color = []
j = 0
while(squares[j] == 'orange'):
    new_color.append(squares[j])
    j = j + 1
print(new_color)

ase = ['1','2','3']
for a in ase:
    print(a)