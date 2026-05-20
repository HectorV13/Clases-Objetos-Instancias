class Profesor:
    def __init__(self, id_profesor, nombre, apellido, sexo, edad):
        self.id_profesor = id_profesor
        self.nombre = nombre
        self.apellido = apellido
        self.sexo = sexo
        self.edad = edad
        self.estatus = False
        
    def alta(self):
        self.estatus = True
        print("El profesor", self.nombre, "ha sido asignado al sistema.")
        
registro1 = Profesor(1, "Roberto", "Torres", "Hombre", 48)
registro2 = Profesor(2, "Elena", "Ríos", "Mujer", 39)
registro3 = Profesor(3, "Fernando", "Castro", "Hombre", 51)

print(type(registro1))
print(registro1.id_profesor, registro1.nombre, registro1.apellido, 
      registro1.sexo, registro1.edad, registro1.estatus)
print(registro2.id_profesor, registro2.nombre, registro2.apellido, 
      registro2.sexo, registro2.edad, registro2.estatus)
print(registro3.id_profesor, registro3.nombre, registro3.apellido, 
      registro3.sexo, registro3.edad, registro3.estatus)

registro1.alta()