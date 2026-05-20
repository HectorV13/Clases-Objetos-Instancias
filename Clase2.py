class Usuario:
    def __init__(self, id_usuario, nombre, apellido, sexo, edad):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.apellido = apellido
        self.sexo = sexo
        self.edad = edad
        self.estatus = False  
        
    def alta(self):
        self.estatus = True
        print("El usuario", self.nombre, self.apellido, "ha sido dado de alta.")
        
registro1 = Clientes_Usuario = Usuario(1, "Carlos", "Gómez", "Hombre", 25)
registro2 = Usuario(2, "Ana", "Martínez", "Mujer", 22)
registro3 = Usuario(3, "Luis", "Hernández", "Hombre", 28)

print(type(registro1))
print(registro1.id_usuario, registro1.nombre, registro1.apellido, 
      registro1.sexo, registro1.edad, registro1.estatus)
print(registro2.id_usuario, registro2.nombre, registro2.apellido, 
      registro2.sexo, registro2.edad, registro2.estatus)
print(registro3.id_usuario, registro3.nombre, registro3.apellido, 
      registro3.sexo, registro3.edad, registro3.estatus)

registro1.alta()