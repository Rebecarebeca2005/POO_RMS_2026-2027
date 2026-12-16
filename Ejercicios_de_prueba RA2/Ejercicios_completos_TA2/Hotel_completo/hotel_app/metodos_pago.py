from abc import ABC, abstractmethod


class MetodoPago(ABC):
    @abstractmethod
    def pagar(self, importe):
        pass


class Tarjeta(MetodoPago):
    def __init__(self, numero, titular, pin):
        if (not isinstance(numero, str) or len(numero) != 16
                or not numero.isascii() or not numero.isdigit()
                or numero[0] not in '45' or int(numero[-1]) % 2 != 0):
            raise ValueError('Tarjeta inválida')
        if not isinstance(titular, str) or not titular.strip():
            raise ValueError('Titular inválido')
        if (not isinstance(pin, str) or len(pin) != 4
                or not pin.isascii() or not pin.isdigit()):
            raise ValueError('PIN inválido')
        self._numero = numero
        self.titular = titular
        self.__pin = pin

    @property
    def numero(self):
        return '*' * 12 + self._numero[-4:]

    def pagar(self, importe):
        if importe <= 0:
            raise ValueError('Importe inválido')
        return f'Pago de {importe:.2f} euros con tarjeta {self.numero}'


class Transferencia(MetodoPago):
    def __init__(self, iban):
        if not isinstance(iban, str):
            raise ValueError('IBAN inválido')
        iban = iban.strip().upper()
        if (len(iban) != 24 or not iban.startswith('ES')
                or not iban[2:].isascii() or not iban[2:].isdigit()):
            raise ValueError('IBAN inválido')
        self.iban = iban

    def pagar(self, importe):
        if importe <= 0:
            raise ValueError('Importe inválido')
        return f'Transferencia de {importe:.2f} euros'


class PagoEfectivo:
    def pagar(self, importe):
        if not 0 < importe <= 300:
            raise ValueError('Importe en efectivo inválido')
        return f'Pago en efectivo de {importe:.2f} euros'
