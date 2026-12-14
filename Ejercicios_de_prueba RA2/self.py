class Cuenta:
    banco = "Mi banco"

    def __init__(self, saldo):
        self.saldo = saldo

    def ingresar(self, cantidad):
        self.saldo += cantidad

    def retirar(self, cantidad):
        if cantidad <= 0 or cantidad > self.saldo:
            raise ValueError("Cantidad incorrecta")
        self.saldo -= cantidad

    def transferir(self, otra, cantidad):
        self.retirar(cantidad)
        otra.ingresar(cantidad)

a = Cuenta(100)
b = Cuenta(20)
a.transferir(b, 30)
print(a.saldo, b.saldo)