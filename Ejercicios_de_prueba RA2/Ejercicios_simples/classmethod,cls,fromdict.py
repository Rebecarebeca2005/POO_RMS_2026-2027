class Alumno:
    def __init__(self, nombre: str, curso: str, edad: int):
        self.nombre = nombre
        self.curso = curso
        self.edad = edad

    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, valor):
        if valor <= 0:
            raise ValueError("La edad debe ser positiva")
        self.__edad = valor

    @classmethod
    def from_dict(cls, datos):
        return cls(datos["nombre"], datos["curso"], datos["edad"])

    @classmethod
    def from_string(cls, texto):
        nombre, curso, edad = texto.split(";")
        return cls(nombre.strip(), curso.strip(), int(edad))
    
    def mostrar_info(self):
        return f"{self.nombre} | {self.curso} | {self.edad}"

a1 = Alumno("Rebeca", "Python", 21)

print(a1.mostrar_info())

datos = {
    "nombre": "Ana",
    "curso": "Python",
    "edad": 22
}

a2 = Alumno.from_dict(datos)

print(a2.mostrar_info())

a3 = Alumno.from_string("Pedro;Java;25")

print(a3.mostrar_info())
print(type(a3.edad))

try:
    a4 = Alumno.from_string("Laura;Python;-5")
except ValueError as e:
    print(e)

try:
    a1.edad = 0
except ValueError as e:
    print(e)

alumnos = [a1, a2, a3]

for A in alumnos:
    print(A.mostrar_info())