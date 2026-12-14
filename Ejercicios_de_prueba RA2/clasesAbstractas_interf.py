from abc import ABC, abstractmethod

class MetodoPago(ABC):
    @abstractmethod
    def pagar(self, importe):
        raise NotImplementedError

class Tarjeta(MetodoPago):
    def pagar(self, importe):
        return f"Pago de {importe} con tarjeta"

class Transferencia(MetodoPago):
    def pagar(self, importe):
        return f"Transferencia de {importe}"
    
for metodo in [Tarjeta(), Transferencia()]:
    print(metodo.pagar(20))