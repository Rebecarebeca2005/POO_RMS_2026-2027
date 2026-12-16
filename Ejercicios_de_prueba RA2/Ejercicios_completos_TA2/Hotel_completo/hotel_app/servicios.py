from .modelos import Hotel
from .auditoria import Auditoria


class GestorReservas:
    def __init__(self, hotel: Hotel, auditoria: Auditoria):
        self.hotel = hotel
        self.auditoria = auditoria

    def reservar(self, codigo, cliente, metodo, noches, personas):
        if type(noches) is not int or not 1 <= noches <= 30:
            raise ValueError('Noches inválidas')
        if type(personas) is not int or personas <= 0:
            raise ValueError('Personas inválidas')
        h = self.hotel.buscar(codigo)
        if h is None:
            raise ValueError('Habitación inexistente')
        if not h.disponible:
            raise ValueError('Habitación ocupada')
        if personas > h.capacidad:
            raise ValueError('Capacidad insuficiente')
        importe = h.precio_final * noches
        if noches >= 7:
            importe *= 0.9
        importe = round(importe, 2)
        if importe > cliente.saldo:
            raise ValueError('Saldo insuficiente')
        pago = metodo.pagar(importe)
        cliente.saldo -= importe
        h.ocupar()
        mensaje = f'Reserva {h.codigo}: {importe:.2f} euros'
        self.auditoria.escribir(mensaje + ' | ' + pago)
        return mensaje

    def finalizar_reserva(self, codigo):
        h = self.hotel.buscar(codigo)
        if h is None:
            raise ValueError('Habitación inexistente')
        h.liberar()
        self.auditoria.escribir(f'Fin de reserva {h.codigo}')
