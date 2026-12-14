class Cuenta:
    def __init__(self, saldo):
        self.saldo = saldo

    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valor):
        if valor < 0:
            raise ValueError("Saldo negativo")
        self._saldo = valor

cuenta = Cuenta(100)
print(cuenta.saldo)
cuenta.saldo = 50
