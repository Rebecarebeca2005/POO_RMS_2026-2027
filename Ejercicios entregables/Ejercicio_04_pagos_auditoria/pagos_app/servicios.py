from .modelos import Cuenta
from .auditoria import Auditoria

class ProcesadorPagos:
    def __init__(self, cuenta: Cuenta, gestor_auditoria: Auditoria):
        self.cuenta = cuenta
        self.gestor_auditoria = gestor_auditoria

    def cobrar(self, metodo, importe):
        if importe <= 0:
            raise ValueError("El importe debe ser positivo")

        if importe > self.cuenta.saldo:
            raise ValueError("Saldo insuficiente")

        resultado = metodo.pagar(importe)

        self.cuenta.saldo -= importe
        self.gestor_auditoria.escribir(resultado)
        return resultado