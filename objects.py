# Cada Objeto tiene: tipo de dato, Blueprint(representacion) y metodos
# un Objeto es una instancia de un tipo particular

#Caracteriticas de los objetos

# Tipo de dato:
print(type(["a", "b", "c"]))
# out: <class 'list'>

# Metodos
nums = [1,2,4,6,2,7,2,5,19]
nums.sort()
print(nums)

# Creando objetos

# __init__: es el constructor
# 'self': se refiere a una nueva instancia creada por la clase

class pelota(object):
    def __init__(self, color, material, altura):
        self.color = color
        self.material = material
        self.altura = altura
    def rebotar(self): # Creacion de un metodo
        self.altura-=.1
        return(f"la pelota se gasto y ahora mide: {self.altura}")

# Instancia creada
balon = pelota("rojo", "caucho", 70)
print(balon.color)
print(balon.material)
print(balon.altura)
print(balon.rebotar())
print(balon.rebotar())
print(balon.rebotar())
print(balon.rebotar())
print(dir(pelota))
