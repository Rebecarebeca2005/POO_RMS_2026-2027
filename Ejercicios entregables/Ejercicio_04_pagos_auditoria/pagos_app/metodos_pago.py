from abc import ABC, abstractmethod

class MetodoPago(ABC):

    @abstractmethod
    def pagar(self, importe):
        pass

class Tarjeta(MetodoPago):
    def __init__(self, numero, titular):
        self._numero = numero
        self.tiular = titular
        self.__pin = "1234"

    @property
    def numero(self):
        return "****" + self._numero[-4:]
        
    def pagar(self, importe):
        if importe <= 0:
            raise ValueError("Importe incorrecto")

        return f"Pago de {importe} € con tarjeta {self.numero}"

class Transferencia(MetodoPago):
    def __init__(self, iban):
        self.iban = iban

    def pagar(self, importe):
        if importe <= 0:
            raise ValueError("Importe incorrecto")

        return f"Transferencia de {importe} € a {self.iban}"

class PagoEfectivo:
    def  pagar(self, importe):
        if importe <= 0:
            raise ValueError("Importe incorrecto")
        
        return f"Pago en efectivo de {importe} €"
        