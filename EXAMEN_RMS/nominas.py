from abc import ABC, abstractmethod


class Trabajador(ABC):
    def __init__(self, nombre: str, dni: str, salario_base: float):
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("Nombre inválido")

        if not isinstance(dni, str):
            raise ValueError("DNI inválido")

        dni = dni.strip().upper()

        if (len(dni) != 9 or not dni[:8].isascii()
                or not dni[:8].isdigit()
                or not "A" <= dni[-1] <= "Z"):
            raise ValueError("DNI inválido")

        self.nombre = nombre
        self.dni = dni
        self.salario_base = salario_base

    @property
    def salario_base(self):
        return self.__salario_base

    @salario_base.setter
    def salario_base(self, valor):
        if type(valor) not in (int, float) or valor < 0:
            raise ValueError("Salario base inválido")

        self.__salario_base = float(valor)

    @abstractmethod
    def calcular_pago(self):
        pass

    def descripcion(self):
        return f"{self.nombre} | {self.dni} | {self.calcular_pago()}"

    @classmethod
    def from_dict(cls, d):
        return cls(d["nombre"], d["dni"], d["salario_base"])


class TrabajadorFijo(Trabajador):
    def __init__(self, nombre, dni, salario_base):
        super().__init__(nombre, dni, salario_base)

    def calcular_pago(self):
        return self.salario_base


class TrabajadorPorHoras(Trabajador):
    def __init__(self, nombre, dni, tarifa, horas):
        super().__init__(nombre, dni, 0)

        if type(tarifa) not in (int, float) or tarifa < 0:
            raise ValueError("Tarifa inválida")

        if type(horas) is not int or horas < 0:
            raise ValueError("Horas inválidas")

        self.tarifa = tarifa
        self.horas = horas

    def calcular_pago(self):
        return self.tarifa * self.horas

    @classmethod
    def from_dict(cls, d):
        return cls(
            d["nombre"],
            d["dni"],
            d["tarifa"],
            d["horas"]
        )

    def descripcion(self):
        return super().descripcion() + f" | {self.tarifa} | {self.horas}"


class Empresa:
    def __init__(self):
        self.trabajadores = []

    def agregar_trabajador(self, trabajador: Trabajador):
        if not isinstance(trabajador, Trabajador):
            raise ValueError("Trabajador inválido")

        if self.buscar_por_dni(trabajador.dni) is not None:
            raise ValueError("DNI duplicado")

        self.trabajadores.append(trabajador)

    def total_nomina(self):
        total = 0

        for t in self.trabajadores:
            total += t.calcular_pago()

        return total

    def listar(self):
        for t in self.trabajadores:
            print(t.descripcion())

    def buscar_por_dni(self, dni):
        dni = dni.strip().upper()

        for t in self.trabajadores:
            if t.dni == dni:
                return t

        return None


class ServicioExterno:
    def __init__(self, nombre, importe):
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("Nombre inválido")

        if type(importe) not in (int, float) or importe < 0:
            raise ValueError("Importe inválido")

        self.nombre = nombre
        self.importe = importe

    def calcular_pago(self):
        return self.importe

    def descripcion(self):
        return f"{self.nombre} | {self.calcular_pago()}"


def gasto_total(objetos):
    total = 0

    for objeto in objetos:
        total += objeto.calcular_pago()

    return total


def main():
    t1 = TrabajadorFijo("Rebeca", "12345678Z", 1500)

    t2 = TrabajadorPorHoras("Ana", "87654321A", 15, 80)

    servicio = ServicioExterno("Limpieza", 300)

    empresa = Empresa()

    empresa.agregar_trabajador(t1)
    empresa.agregar_trabajador(t2)

    print("Plantilla de trabajadores:")
    empresa.listar()

    print(f"Total nómina: {empresa.total_nomina()}")

    encontrado = empresa.buscar_por_dni("12345678Z")

    if encontrado is not None:
        print(encontrado.descripcion())
    else:
        print("Trabajador no encontrado")

    print(f"Gasto trabajadores: {gasto_total([t1, t2])}")

    print(f"Gasto total: {gasto_total([t1, t2, servicio])}")

    try:
        TrabajadorFijo("Pedro", "11223344B", -100)
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()