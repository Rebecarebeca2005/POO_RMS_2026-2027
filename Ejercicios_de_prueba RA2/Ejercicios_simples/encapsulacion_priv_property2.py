class CuentaBancaria:
    def __init__(self, titular: str, saldo: float):
        self.titular = titular
        self.saldo = saldo

    @property
    def saldo(self):
        return self.__saldo

    @saldo.setter
    def saldo(self, valor):
        if valor < 0:
          raise ValueError("No puede ser negativo")
        self.__saldo = valor

    @property
    def saldo_doble(self):
        return self.saldo * 2

    def mostrar_info(self):
        return f"{self.titular} | {self.saldo}"

c = CuentaBancaria("Rebeca", 100)

print(c.saldo)

c.saldo = 200

print(c.mostrar_info())
print(c.saldo_doble)

try:
    c.saldo = -50
except ValueError as e:
    print(e)

try:
    c2 = CuentaBancaria("Ana", -100)
except ValueError as e:
    print(e)  



    

