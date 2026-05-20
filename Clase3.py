class Empleados:
    def __init__(self, id_empleado, nombre, apellido, sexo, edad):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.apellido = apellido
        self.sexo = sexo
        self.edad = edad
        self.estatus = False
        
    def alta(self):
        self.estatus = True
        print("El empleado", self.nombre, "se ha registrado con éxito.")
        
registro1 = Empleados(1, "Pedro", "Sánchez", "Hombre", 35)
registro2 = Empleados(2, "María", "López", "Mujer", 30)
registro3 = Empleados(3, "Jorge", "Ramírez", "Hombre", 42)

print(type(registro1))
print(registro1.id_empleado, registro1.nombre, registro1.apellido, 
      registro1.sexo, registro1.edad, registro1.estatus)
print(registro2.id_empleado, registro2.nombre, registro2.apellido, 
      registro2.sexo, registro2.edad, registro2.estatus)
print(registro3.id_empleado, registro3.nombre, registro3.apellido, 
      registro3.sexo, registro3.edad, registro3.estatus)

registro1.alta()