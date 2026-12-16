class Empleado:
    def __init__(self, nombre, salario):
        if salario < 0:
            raise ValueError("Salario negativo")
        self.nombre = nombre
        self.salario = salario

    @classmethod
    def from_dics(cls, datos):
        return cls(datos["nombre"], datos["salario"])

    @classmethod
    def from_string(cls, texto):
        nombre, salario = texto.split(";")
        return cls(nombre.strip(), float(salario))

e = Empleado.from_string("Ana", "30000")
print(e.salario)