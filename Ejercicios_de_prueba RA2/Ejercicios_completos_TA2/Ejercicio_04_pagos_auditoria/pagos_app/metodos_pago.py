"""Métodos de pago mediante tarjeta, transferencia y efectivo."""

from abc import ABC, abstractmethod


class MetodoPago(ABC):
    """Clase abstracta que define el comportamiento de los pagos."""

    @abstractmethod
    def pagar(self, importe: float) -> str:
        """Realiza un pago y devuelve un mensaje descriptivo."""
        pass


class Tarjeta(MetodoPago):
    """Representa un método de pago mediante tarjeta bancaria."""

    def __init__(self, numero: str, titular: str) -> None:
        """Inicializa los datos de la tarjeta."""

        self._numero = numero
        self.titular = titular
        self.__pin = "1234"

    @property
    def numero(self) -> str:
        """Devuelve el número ocultando los primeros dígitos."""
        return "****" + self._numero[-4:]

    def pagar(self, importe: float) -> str:
        """Valida el importe y devuelve el mensaje del pago."""

        if importe <= 0:
            raise ValueError("Importe incorrecto")

        return f"Pago de {importe} € con tarjeta {self.numero}"


class Transferencia(MetodoPago):
    """Representa un método de pago mediante transferencia."""

    def __init__(self, iban: str) -> None:
        """Inicializa el IBAN de la cuenta de destino."""
        self.iban = iban

    def pagar(self, importe: float) -> str:
        """Valida el importe y devuelve el mensaje del pago."""

        if importe <= 0:
            raise ValueError("Importe incorrecto")

        return f"Transferencia de {importe} € a {self.iban}"


class PagoEfectivo:
    """Representa un pago en efectivo mediante duck typing."""

    def pagar(self, importe: float) -> str:
        """Valida el importe y devuelve el mensaje del pago."""

        if importe <= 0:
            raise ValueError("Importe incorrecto")

        return f"Pago en efectivo de {importe} €"