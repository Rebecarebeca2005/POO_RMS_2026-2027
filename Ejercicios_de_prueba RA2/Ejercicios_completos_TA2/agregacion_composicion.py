class Desarrollador:
    def __init__(self, nombre: str, lenguaje: str):
        self.nombre = nombre
        self.lenguaje = lenguaje

    def mostrar_info(self):
        return f"{self.nombre} | {self.lenguaje}"


class Proyecto:
    def __init__(self, nombre: str, descripcion: str):
        self.nombre = nombre
        self.descripcion = descripcion

    def mostrar_info(self):
        return f"{self.nombre} | {self.descripcion}"


class Equipo:
    def __init__(self, nombre, nombre_proyecto, descripcion_proyecto):
        self.nombre = nombre

        # Agregación
        self.desarrolladores = []

        # Composición
        self.proyecto = Proyecto(nombre_proyecto, descripcion_proyecto)

    def agregar_desarrollador(self, desarrollador):
        self.desarrolladores.append(desarrollador)

    def listar_desarrolladores(self):
        for D in self.desarrolladores:
            print(D.mostrar_info())

    def mostrar_proyecto(self):
        print(self.proyecto.mostrar_info())

d1 = Desarrollador("Ana", "Python")
d2 = Desarrollador("Pedro", "Java")
d3 = Desarrollador("Rebeca", "JavaScript")

equipo = Equipo("Equipo Alfa", "Nexo", "Aplicación de gestión de citas")

equipo.agregar_desarrollador(d1)
equipo.agregar_desarrollador(d2)
equipo.agregar_desarrollador(d3)

print("Equipo:", equipo.nombre)

print("\nDesarrolladores:")
equipo.listar_desarrolladores()

print("\nProyecto:")
equipo.mostrar_proyecto()