"""Módulo de demostración de clases abstractas, polimorfismo y duck typing."""

from abc import ABC, abstractmethod

class MetodoPago(ABC):
    """Clase abstracta que define el contrato de los métodos de pago."""

    @abstractmethod
    def pagar(self, importe: float) -> str:
        """Contrato que deben cumplir los métodos de pago."""
        raise NotImplementedError


class Tarjeta(MetodoPago):
    """Método de pago mediante tarjeta bancaria."""

    def __init__(self, numero: str, titular: str) -> None:
        self._numero = numero      # protegido por convención
        self.titular = titular
        self.__pin = "1234"        # privado (name mangling: _Tarjeta__pin)

    @property
    def numero(self) -> str:
        return "****" + self._numero[-4:]

    def pagar(self, importe: float) -> str:
        if importe <= 0:
            raise ValueError("El importe debe ser positivo")
        return f"Pago de {importe:.2f} € con tarjeta {self.numero}"


class Transferencia(MetodoPago):
    """Método de pago mediante transferencia bancaria."""

    def __init__(self, iban: str) -> None:
        self.iban = iban

    def pagar(self, importe: float) -> str:
        if importe <= 0:
            raise ValueError("El importe debe ser positivo")
        return f"Transferencia de {importe:.2f} € a {self.iban}"


class PagoEfectivo:
    """No hereda de MetodoPago, pero cumple el contrato por duck typing."""

    def pagar(self, importe: float) -> str:
        if importe <= 0:
            raise ValueError("El importe debe ser positivo")
        return f"Pago en efectivo de {importe:.2f} €"


class CuentaBancaria:
    """Cuenta bancaria capaz de cobrar usando distintos métodos de pago."""

    def __init__(self, titular: str, saldo_inicial: float = 0.0) -> None:
        self.titular = titular
        self._saldo = 0.0
        self.saldo = saldo_inicial  # usa el setter para validar

    @property
    def saldo(self) -> float:
        return self._saldo

    @saldo.setter
    def saldo(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("El saldo no puede ser negativo")
        self._saldo = float(valor)

    def cobrar(self, metodo: MetodoPago, importe: float) -> str:
        if importe > self._saldo:
            raise ValueError("Saldo insuficiente")
        resultado = metodo.pagar(importe)  # polimorfismo
        self.saldo -= importe              # usa el setter
        return resultado


def procesar_pago(metodo: object, importe: float) -> str:
    """Duck typing: no exige herencia, solo que exista el método pagar()."""
    return metodo.pagar(importe)


def main() -> None:
    cuenta = CuentaBancaria("Ana", 100)
    tarjeta = Tarjeta("1234567890123456", "Ana")

    print(cuenta.cobrar(tarjeta, 30))
    print(cuenta.saldo)
    print(procesar_pago(Transferencia("ES001234567890"), 10))
    print(procesar_pago(PagoEfectivo(), 5))

    # Acceso al atributo privado por name mangling (mala práctica)
    # print(tarjeta.__pin)  # Lanza AttributeError
    print(tarjeta._Tarjeta__pin)


if __name__ == "__main__":
    main()