
class CuentaBancaria:
    """
    Atributos de clase:
        entidad (str): nombre de la entidad bancaria
        total_cuentas (int): Contador global de cuentas creadas
    """

    entidad = "BancoFP"
    total_cuentas = 0

    def __init__(
        self,
        titular: str,
        iban: str,
        saldo_inicial: float = 0.0,
        ruta_auditoria: str | None = None,
    ) -> None:
        """

        Args:
            titular: Nombre completo del titular de la cuenta.
            iban: Código IBAN español
            saldo_inicial: Saldo de apertura
            ruta_auditoria: Ruta opcional del fichero de auditoría.

        Raises:
            ValueError: Si algún dato inicial no supera las validaciones.
        """
        if not isinstance(titular, str) or not titular.strip():
            raise ValueError("El titular no puede estar vacío.")

        iban_limpio = iban.strip().upper() if isinstance(iban, str) else ""
        if not self.es_iban_valido(iban_limpio):
            raise ValueError("IBAN no válido. Debe empezar por ES y tener 24 caracteres.")

        if (
            not isinstance(saldo_inicial, (int, float))
            or isinstance(saldo_inicial, bool)
            or saldo_inicial < 0
        ):
            raise ValueError("El saldo inicial debe ser un número mayor o igual a 0.")

        self.__titular = titular.strip()
        self.__iban = iban_limpio
        self.__saldo = float(saldo_inicial)
        self.__activa = True
        self.__historial: list[str] = []

        self._ruta_auditoria = ruta_auditoria or f"auditoria_{self.__iban}.log"
        self._fichero_auditoria = None
        self._auditoria_cerrada = True

        CuentaBancaria.total_cuentas += 1
        self._registrar(f"Apertura de cuenta con saldo {self.formatear_cantidad(self.__saldo)}")

    @property
    def titular(self) -> str:
        """Devuelve el nombre del titular de la cuenta."""
        return self.__titular

    @titular.setter
    def titular(self, nuevo_titular: str) -> None:
        """Actualiza el titular validando que sea una cadena no vacía."""
        if not isinstance(nuevo_titular, str) or not nuevo_titular.strip():
            raise ValueError("El nuevo titular no puede estar vacío.")
        anterior = self.__titular
        self.__titular = nuevo_titular.strip()
        self._registrar(f"Cambio de titular: '{anterior}' -> '{self.__titular}'")

    @property
    def iban(self) -> str:
        """devuelve el código IBAN de la cuenta."""
        return self.__iban

    @property
    def saldo(self) -> float:
        """devuelve el saldo actual de la cuenta."""
        return self.__saldo

    @property
    def activa(self) -> bool:
        """Indica si la cuenta está operativa."""
        return self.__activa

    @activa.setter
    def activa(self, estado: bool) -> None:
        """Modifica el estado de activación aceptando únicamente booleanos."""
        if not isinstance(estado, bool):
            raise ValueError("El estado 'activa' debe ser un valor booleano.")
        self.__activa = estado
        texto_estado = "activada" if estado else "desactivada"
        self._registrar(f"Cuenta {texto_estado}")

    def consultar_saldo(self) -> float:
        return self.__saldo

    def esta_activa(self) -> bool:
        return self.__activa

    def historial_operaciones(self) -> tuple[str, ...]:
        return tuple(self.__historial)

    def es_saldo_suficiente(self, cantidad: float) -> bool:
        self._validar_cantidad(cantidad)
        return self.__saldo >= cantidad

    def ingresar(self, cantidad: float) -> None:
        """Incrementa el saldo de la cuenta si está activa y la cantidad es válida."""
        self._comprobar_activa()
        self._validar_cantidad(cantidad)
        self.__saldo += float(cantidad)
        self._registrar(f"Ingreso: +{self.formatear_cantidad(cantidad)}")

    def retirar(self, cantidad: float) -> None:
        """Disminuye el saldo si la cuenta está activa y hay fondos suficientes."""
        self._comprobar_activa()
        self._validar_cantidad(cantidad)
        if not self.es_saldo_suficiente(cantidad):
            raise ValueError("Saldo insuficiente para realizar la retirada.")
        self.__saldo -= float(cantidad)
        self._registrar(f"Retirada: -{self.formatear_cantidad(cantidad)}")

    def activar(self) -> None:
        self.activa = True

    def desactivar(self) -> None:
        self.activa = False

    def cambiar_titular(self, nuevo_titular: str) -> None:
        """Cambia el titular de la cuenta aplicando validación."""
        self.titular = nuevo_titular

    def registrar_auditoria(self, evento: str) -> None:
        """Escribe una línea en el fichero de auditoría abierto con with."""
        if self._fichero_auditoria is None or self._auditoria_cerrada:
            raise RuntimeError("La auditoría no está abierta mediante un bloque with.")
        self._fichero_auditoria.write(f"[{self.__iban}] {evento}\n")

    def __enter__(self) -> "CuentaBancaria":
        """Abre el fichero de auditoría al entrar en el bloque with."""
        self._fichero_auditoria = open(self._ruta_auditoria, "a", encoding="utf-8")
        self._auditoria_cerrada = False
        self._fichero_auditoria.write(
            f"--- Inicio auditoría | Titular: {self.__titular} | IBAN: {self.__iban} ---\n"
        )
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        """cierra el fichero de auditoría al salir del bloque with"""
        if self._fichero_auditoria is not None and not self._auditoria_cerrada:
            if exc_type is None:
                self._fichero_auditoria.write("--- Fin auditoría sin incidencias ---\n")
            else:
                self._fichero_auditoria.write(
                    f"--- Fin auditoría con error: {exc_type.__name__} ---\n"
                )
            self._fichero_auditoria.close()
            self._auditoria_cerrada = True
        return False

    @classmethod
    def desde_dict(cls, datos: dict) -> "CuentaBancaria":
        if not isinstance(datos, dict):
            raise ValueError("Se esperaba un diccionario de datos.")
        try:
            return cls(
                titular=datos["titular"],
                iban=datos["iban"],
                saldo_inicial=datos.get("saldo_inicial", 0.0),
            )
        except KeyError as error:
            raise ValueError(f"Falta el campo obligatorio: {error}") from error

    @staticmethod
    def es_iban_valido(iban: str) -> bool:
        """Valida si una cadena cumple el formato de IBAN español (ES + 22 dígitos)."""
        return (
            isinstance(iban, str)
            and len(iban) == 24
            and iban.startswith("ES")
            and iban[2:].isdigit()
        )

    @staticmethod
    def formatear_cantidad(cantidad: float) -> str:
        """formatea una cantidad numérica"""
        formateado = f"{cantidad:,.2f}"
        espanol = formateado.replace(",", "X").replace(".", ",").replace("X", ".")
        return f"{espanol} €"

    def __str__(self) -> str:
        """da una representación legible de la cuenta para usuarios."""
        estado = "Activa" if self.__activa else "Inactiva"
        return (
            f"Cuenta de {self.__titular} ({self.__iban}) | "
            f"Saldo: {self.formatear_cantidad(self.__saldo)} [{estado}]"
        )

    def __repr__(self) -> str:
        """da una representación técnica inequívoca de la instancia."""
        return (
            f"CuentaBancaria(titular={self.__titular!r}, iban={self.__iban!r}, "
            f"saldo_inicial={self.__saldo!r})"
        )

    def __eq__(self, otro: object) -> bool:
        """compara dos cuentas bancarias por igualdad de su IBAN."""
        if not isinstance(otro, CuentaBancaria):
            return NotImplemented
        return self.__iban == otro.__iban

    def __hash__(self) -> int:
        return hash(self.__iban)

    def _validar_cantidad(self, cantidad: float) -> None:
        if (
            not isinstance(cantidad, (int, float))
            or isinstance(cantidad, bool)
            or cantidad <= 0
        ):
            raise ValueError("La cantidad debe ser un número positivo.")

    def _registrar(self, descripcion: str) -> None:
        self.__historial.append(descripcion)

    def _comprobar_activa(self) -> None:
        if not self.__activa:
            raise ValueError("Operación denegada: la cuenta está desactivada.")


def main() -> None:
    """Ejecuta pruebas integrales sobre la clase CuentaBancaria."""
    iban_uno = "ES1234567890123456789012"
    iban_dos = "ES9876543210987654321098"

    cb1 = CuentaBancaria("Miguel", iban_uno, 1000.0)
    cb2 = CuentaBancaria("Rebeca", iban_dos, 2500.5)

    cb3 = CuentaBancaria.desde_dict(
        {"titular": "Miguel Clon", "iban": iban_uno, "saldo_inicial": 50.0}
    )
    cb4 = CuentaBancaria.desde_dict(
        {"titular": "Carlos", "iban": "ES1111222233334444555566"}
    )

    print("type(cb1):", type(cb1))
    print("isinstance(cb1, CuentaBancaria):", isinstance(cb1, CuentaBancaria))
    print("ID cb1:", id(cb1), "| ID cb3:", id(cb3))
    print("cb1 is cb3 (distinta instancia):", cb1 is cb3)
    print("cb1 == cb3 (mismo IBAN):", cb1 == cb3)
    print("cb1 == cb2 (distinto IBAN):", cb1 == cb2)
    print("hash(cb1) == hash(cb3):", hash(cb1) == hash(cb3))

    print("str(cb1):", str(cb1))
    print("repr(cb1):", repr(cb1))

    print("Total cuentas creadas (clase):", CuentaBancaria.total_cuentas)
    print("Saldo cb1 (instancia):", cb1.consultar_saldo())
    print("Saldo cb2 (instancia):", cb2.consultar_saldo())

    cb1.titular = "Miguel"
    print("Nuevo titular cb1:", cb1.titular)

    try:
        cb1.titular = "   "
    except ValueError as error:
        print("Error controlado en setter titular:", error)

    try:
        cb1.activa = "si"  
    except ValueError as error:
        print("Error controlado en setter activa:", error)

    try:
        cb1.saldo = 9999.0
    except AttributeError as error:
        print("Error controlado al intentar modificar saldo:", error)

    if cb1.esta_activa() and cb1.es_saldo_suficiente(234.56):
        cb1.retirar(234.56)
    cb1.ingresar(500.0)
    print("Saldo actualizado cb1:", CuentaBancaria.formatear_cantidad(cb1.consultar_saldo()))
    print("Historial cb1:", cb1.historial_operaciones())
    
    with cb1 as cuenta_auditada:
        cuenta_auditada.registrar_auditoria("Revisión trimestral de movimientos")
        cuenta_auditada.registrar_auditoria(
            f"Saldo verificado: {CuentaBancaria.formatear_cantidad(cuenta_auditada.consultar_saldo())}"
        )

    try:
        with cb2 as cuenta_error:
            cuenta_error.registrar_auditoria("Inicio de transferencia internacional")
            raise ValueError("Fallo de conexión con pasarela SEPA")
    except ValueError as error:
        print("Excepción capturada fuera del bloque with:", error)


if __name__ == "__main__":
    main()