class Material:
    def __init__(self, codigo: str, titulo: str, anio: int) -> None:
        if not codigo.strip():
            raise ValueError("El código no puede estar vacío")
        if not titulo.strip():
            raise ValueError("El título no puede estar vacío")
        if not isinstance(anio, int) or isinstance(anio, bool) or anio <= 0:
            raise ValueError("El año debe ser un entero positivo")
        self.codigo = codigo.strip().upper()
        self.titulo = titulo.strip()
        self.anio = anio
        self.disponible = True

    def descripcion(self) -> str:
        return f"[{self.codigo}] {self.titulo} ({self.anio})"
    def esta_disponible(self) -> bool:
        return self.disponible
    def marcar_prestado(self) -> None:
        if not self.disponible:
            raise ValueError(f"'{self.titulo}' ya está prestado")
        self.disponible = False
    def marcar_disponible(self) -> None:
        if self.disponible:
            raise ValueError(f"'{self.titulo}' ya está disponible")
        self.disponible = True
    def __str__(self) -> str:
        estado = "disponible" if self.disponible else "prestado"
        return f"{self.descripcion()} - {estado}"

class Libro(Material):
    def __init__(
        self, codigo: str, titulo: str, anio: int, autor: str, isbn: str
    ) -> None:
        super().__init__(codigo, titulo, anio)
        if not autor.strip():
            raise ValueError("El autor no puede estar vacío")
        if not isbn.strip():
            raise ValueError("El ISBN no puede estar vacío")
        self.autor = autor.strip()
        self.isbn = isbn.strip()

    def descripcion(self) -> str:
        base = super().descripcion()
        return f"{base} | Libro de {self.autor} | ISBN {self.isbn}"

class Revista(Material):
    def __init__(self, codigo: str, titulo: str, anio: int, numero: int, periodicidad: str) -> None:
        super().__init__(codigo, titulo, anio)
        if (not isinstance(numero, int) or isinstance(numero, bool) or numero <= 0):
            raise ValueError("El número debe ser un entero positivo")
        if not periodicidad.strip():
            raise ValueError("La periodicidad no puede estar vacía")
        self.numero = numero
        self.periodicidad = periodicidad.strip()
        
    def descripcion(self) -> str:
        base = super().descripcion()
        return (
            f"{base} | Revista nº {self.numero} "
            f"({self.periodicidad})"
        )

class LibroDigital(Libro):
    def __init__(self, codigo: str, titulo: str, anio: int, autor: str, isbn: str, formato: str, tamano_mb: float):
        super().__init__(codigo, titulo, anio, autor, isbn)
        if not formato.strip():
            raise ValueError("El formato no puede estar vacío")
        if tamano_mb <= 0:
            raise ValueError("El tamaño debe ser positivo")
        self.formato = formato.strip().upper()
        self.tamano_mb = float(tamano_mb)

    def descripcion(self) -> str:
        base = super().descripcion()
        return f"{base} | Digital: {self.formato}, {self.tamano_mb:.1f} MB"

class Usuario:
    def __init__(self, nombre:str) -> None:
        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self.nombre = nombre.strip()
        self.materiales_prestados: list[Material] = []

    def recibir_material(self, material: Material) -> None:
        self.materiales_prestados.append(material)

    def devolver_material(self, material: Material) -> None:
        if material not in self.materiales_prestados:
             raise ValueError(
                f"{self.nombre} no tiene prestado '{material.titulo}'"
            )
        self.materiales_prestados.remove(material)

    def mostrar_prestamos(self) -> None:
      if not self.materiales_prestados:
            print("  (ninguno)")
      for material in self.materiales_prestados:
            print(f"  - {material.descripcion()}")     

class Biblioteca:
    def __init__(self, nombre: str) -> None:
        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")
        self.nombre = nombre.strip()
        self.materiales: list[Material] = []

    def agregar_material(self, material: Material):
        if not isinstance(material, Material):
            raise TypeError("Solo se pueden agregar objetos Material")
        if self.buscar_material(material.codigo) is not None:
            raise ValueError(f"Ya existe el código {material.codigo}")
        self.materiales.append(material)

    def buscar_material(self, codigo: str) -> Material | None:
        codigo = codigo.strip().upper()
        for material in self.materiales:
            if material.codigo == codigo:
                return material
            return None

    def buscar_por_titulo(self, texto: str) -> list[Material]:
        texto = texto.strip().lower()
        return [m for m in self.materiales if texto in m.titulo.lower()]

    def listar_materiales(self) -> None:
        print(f"Fondos de {self.nombre}:")
        for material in self.materiales:
            print(f"  {material}")

    def prestar(self, usuario: Usuario, codigo: str) -> None:
        material = self.buscar_material(codigo)
        if material is None:
            raise ValueError(f"No existe el material {codigo}")
        material.marcar_prestado()
        usuario.recibir_material(material)

    def devolver(self, usuario: Usuario, codigo: str) -> None:
        material = self.buscar_material(codigo)
        if material is None:
            raise ValueError(f"No existe el material {codigo}")
        usuario.devolver_material(material)
        material.marcar_disponible()

def main() -> None:
    libro = Libro(
        "L001", "Cien años de soledad", 1967,
        "Gabriel García Márquez", "978-0307474728",
    )
    revista = Revista("R001", "Nature", 2024, 7, "mensual")
    digital = LibroDigital(
        "D001", "Fluent Python", 2022,
        "Luciano Ramalho", "978-1492056355", "pdf", 12.5,
    )

    print("--- Jerarquía y MRO ---")
    print("MRO de LibroDigital:", [c.__name__ for c in LibroDigital.__mro__])
    print("¿LibroDigital es un Libro?", isinstance(digital, Libro))
    print("¿LibroDigital es un Material?", isinstance(digital, Material))
    print(digital.descripcion())

    biblioteca = Biblioteca("Biblioteca del Centro de FP")
    for material in (libro, revista, digital):
        biblioteca.agregar_material(material)
    ana = Usuario("Ana")
    luis = Usuario("Luis")

    print("\n--- Estado inicial ---")
    biblioteca.listar_materiales()

    print("\n--- Búsqueda por título ('python') ---")
    for material in biblioteca.buscar_por_titulo("python"):
        print(" ", material.descripcion())

    print("\n--- Préstamos ---")
    biblioteca.prestar(ana, "L001")
    biblioteca.prestar(ana, "D001")
    biblioteca.prestar(luis, "R001")
    ana.mostrar_prestamos()
    luis.mostrar_prestamos()

    print("\n--- Errores controlados ---")
    for accion in (
        lambda: biblioteca.prestar(luis, "L001"),    # ya prestado
        lambda: biblioteca.prestar(luis, "X999"),    # no existe
        lambda: biblioteca.devolver(luis, "L001"),   # no es suyo
    ):
        try:
            accion()
        except ValueError as error:
            print("Error:", error)

    print("\n--- Devoluciones ---")
    biblioteca.devolver(ana, "L001")
    biblioteca.devolver(luis, "R001")

    print("\n--- Estado final ---")
    biblioteca.listar_materiales()
    ana.mostrar_prestamos()
    luis.mostrar_prestamos()


if __name__ == "__main__":
    main()


        






    