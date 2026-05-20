class Alumno:
    def __init__(self, id_registro, nombre, grado, carrera, materias):
        self.id_registro = id_registro
        self.nombre = nombre
        self.grado = grado
        self.carrera = carrera
        self.materias = materias
        self.estatus = True
        
    def baja_escolar(self):
        self.estatus = False
        print("El alumno", self.nombre, "ha sido dado de baja escolar.")
        
registro1 = Alumno(1, "Sofía Castro", 3, "Sistemas", 5)
registro2 = Alumno(2, "Miguel Ángel", 2, "Industrial", 6)
registro3 = Alumno(3, "Diana Laura", 4, "Logística", 4)

print(type(registro1))
print(registro1.id_registro, registro1.nombre, registro1.grado, 
      registro1.carrera, registro1.materias, registro1.estatus)
print(registro2.id_registro, registro2.nombre, registro2.grado, 
      registro2.carrera, registro2.materias, registro2.estatus)
print(registro3.id_registro, registro3.nombre, registro3.grado, 
      registro3.carrera, registro3.materias, registro3.estatus)

registro1.baja_escolar()