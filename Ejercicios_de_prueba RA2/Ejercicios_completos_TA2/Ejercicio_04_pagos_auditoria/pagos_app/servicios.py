"""Servicio encargado de procesar y registrar los pagos."""

from .modelos import Cuenta
from .auditoria import Auditoria
from .metodos_pago import MetodoPago, PagoEfectivo


class ProcesadorPagos:
    """Gestiona los pagos de una cuenta y registra sus operaciones."""

    def __init__(
        self, cuenta: Cuenta, gestor_auditoria: Auditoria
    ) -> None:
        """Recibe la cuenta y el gestor de auditoría."""

        self.cuenta = cuenta
        self.gestor_auditoria = gestor_auditoria

    def cobrar(
        self, metodo: MetodoPago | PagoEfectivo, importe: float
    ) -> str:
        """Valida, procesa y registra un pago.

        Lanza ValueError si el importe no es positivo
        o si la cuenta no dispone de saldo suficiente.
        """

        if importe <= 0:
            raise ValueError("El importe debe ser positivo")

        if importe > self.cuenta.saldo:
            raise ValueError("Saldo insuficiente")

        resultado = metodo.pagar(importe)

        self.cuenta.saldo -= importe
        self.gestor_auditoria.escribir(resultado)

        return resultado