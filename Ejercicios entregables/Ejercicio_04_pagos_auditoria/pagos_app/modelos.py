class Cuenta:
    def __init__(self, titular, saldo):

        if not isinstance(titular, str):
            raise TypeError("El titular debe de ser una cadena")

        if titular.strip() == "":
            raise ValueError("El titular no puede estar vacio")

        self.titular = titular
        self.saldo = saldo

    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valor):
        if valor < 0:
            raise ValueError("Saldo negativo")

        self._saldo = valor

    @classmethod
    def from_dict(cls, datos):
        return cls(datos["titular"], datos["saldo"])

class CuentaPremium(Cuenta):
    def __init__(self, titular, saldo, limite_credito):
        super().__init__(titular, saldo)

        if limite_credito < 0:
            raise ValueError("Limite de credito negativo")

        self.limite_credito = limite_credito

    @classmethod
    def from_dict(cls, datos):
        return cls(
            datos["titular"],
            datos["saldo"],
            datos["limite_credito"]
        )
        