class Empleado:
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self.salario = salario

    def mostrar_info(self):
        return f"{self.nombre} - {self.salario}"


class Programador(Empleado):
    def __init__(self, nombre, salario, lenguaje):
        super().__init__(nombre, salario)
        self.lenguaje = lenguaje

    def mostrar_info(self):
        return super().mostrar_info() + f" - {self.lenguaje}"


class Tester(Empleado):
    def __init__(self, nombre, salario, herramienta):
        super().__init__(nombre, salario)
        self.herramienta = herramienta

    def mostrar_info(self):
        return super().mostrar_info() + f" - {self.herramienta}"


e = Empleado("Pedro", 1500)
p = Programador("Ana", 2000, "Python")
t = Tester("Rebeca", 1800, "Selenium")

print(e.mostrar_info())
print(p.mostrar_info())
print(t.mostrar_info())