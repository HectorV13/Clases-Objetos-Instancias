class Escuela:
    def __init__(self, id_escuela, nombre, institucion, materias, capacidad_alumnos):
        self.id_escuela = id_escuela
        self.nombre = nombre
        self.institucion = institucion
        self.materias = materias
        self.capacidad_alumnos = capacidad_alumnos
        self.estatus = True
        
    def agregar_sucursal(self):
        print("La sucursal para la escuela", self.nombre, "ha sido agregada.")
        
registro1 = Escuela(1, "Campus León", "UNITEC", "Programación", 500)
registro2 = Escuela(2, "Campus Centro", "UFM", "Matemáticas", 300)
registro3 = Escuela(3, "Campus Norte", "UG", "Química", 450)

print(type(registro1))
print(registro1.id_escuela, registro1.nombre, registro1.institucion, 
      registro1.materias, registro1.capacidad_alumnos, registro1.estatus)
print(registro2.id_escuela, registro2.nombre, registro2.institucion, 
      registro2.materias, registro2.capacidad_alumnos, registro2.estatus)
print(registro3.id_escuela, registro3.nombre, registro3.institucion, 
      registro3.materias, registro3.capacidad_alumnos, registro3.estatus)

registro1.agregar_sucursal()