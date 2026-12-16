import hotel_app as app
from pathlib import Path


def main():
    hotel = app.Hotel('Hotel Central', 'Calle Mayor', 'Salamanca', '37001')
    normal = app.Habitacion('H-101', 50, 2)
    suite = app.Suite.from_dict({'codigo': 'H-202', 'precio_noche': 80,
                                'capacidad': 4, 'suplemento': 20})
    hotel.agregar(normal)
    hotel.agregar(suite)
    cliente = app.Cliente.from_string('Ana;12345678Z;500')
    tarjeta = app.Tarjeta('4123456789012346', 'Ana', '0123')
    transferencia = app.Transferencia('ES' + '1' * 22)
    efectivo = app.PagoEfectivo()
    ruta = Path(__file__).resolve().parent / 'reservas.txt'
    with app.Auditoria(ruta) as auditoria:
        gestor = app.GestorReservas(hotel, auditoria)
        print(gestor.reservar('H-101', cliente, tarjeta, 3, 2))
        try:
            gestor.reservar('H-101', cliente, tarjeta, 1, 1)
        except ValueError as e:
            print(e)
        gestor.finalizar_reserva('H-101')
        print(gestor.reservar('H-202', cliente, transferencia, 2, 3))
        try:
            gestor.reservar('H-101', cliente, tarjeta, 1, 5)
        except ValueError as e:
            print(e)
        try:
            gestor.reservar('H-101', cliente, tarjeta, 4, 1)
        except ValueError as e:
            print(e)
        print(gestor.reservar('H-101', cliente, efectivo, 1, 1))
    print(f'Saldo final: {cliente.saldo:.2f}')
    print('Ocupadas:', hotel.contar_ocupadas())
    print('Disponibles:', hotel.listar_disponibles())
    print('Cerrado:', auditoria.archivo.closed)


if __name__ == '__main__':
    main()
