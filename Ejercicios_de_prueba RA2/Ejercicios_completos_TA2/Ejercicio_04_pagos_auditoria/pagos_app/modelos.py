"""Modelos de cuentas bancarias y gestión del saldo."""


class Cuenta:
    """Representa una cuenta bancaria con un saldo no negativo."""

    def __init__(self, titular: str, saldo: float) -> None:
        """Inicializa la cuenta y valida el titular y el saldo."""

        if not isinstance(titular, str):
            raise TypeError("El titular debe de ser una cadena")

        if titular.strip() == "":
            raise ValueError("El titular no puede estar vacio")

        self.titular = titular
        self.saldo = saldo

    @property
    def saldo(self) -> float:
        """Devuelve el saldo actual de la cuenta."""
        return self._saldo

    @saldo.setter
    def saldo(self, valor: float) -> None:
        """Modifica el saldo comprobando que no sea negativo."""

        if valor < 0:
            raise ValueError("Saldo negativo")

        self._saldo = valor

    @classmethod
    def from_dict(cls, datos: dict) -> "Cuenta":
        """Crea una cuenta a partir de un diccionario."""
        return cls(datos["titular"], datos["saldo"])


class CuentaPremium(Cuenta):
    """Representa una cuenta con un límite de crédito adicional."""

    def __init__(
        self, titular: str, saldo: float, limite_credito: float
    ) -> None:
        """Inicializa la cuenta y valida el límite de crédito."""

        super().__init__(titular, saldo)

        if limite_credito < 0:
            raise ValueError("Limite de credito negativo")

        self.limite_credito = limite_credito

    @classmethod
    def from_dict(cls, datos: dict) -> "CuentaPremium":
        """Crea una cuenta premium a partir de un diccionario."""

        return cls(
            datos["titular"],
            datos["saldo"],
            datos["limite_credito"],
        )