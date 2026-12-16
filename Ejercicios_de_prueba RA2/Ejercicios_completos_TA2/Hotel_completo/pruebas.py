import hotel_app as a
from tempfile import TemporaryDirectory
from pathlib import Path

def error(fn, tipo=ValueError):
    try:
        fn()
    except tipo:
        return
    raise AssertionError('Se esperaba una excepción')

error(lambda: a.Habitacion('H-ABC', 50, 2))
assert a.Habitacion(' h-101 ', 50, 2).codigo == 'H-101'
error(lambda: a.Habitacion('H-101', 0, 2))
error(lambda: a.Habitacion('H-101', 50, True))
error(lambda: a.Suite('H-101', 50, 2, -1))
error(lambda: a.Cliente('Ana', '123456789', 100))
error(lambda: a.Cliente('Ana', '12345678Z', -1))
error(lambda: a.Cliente.from_string('Ana;12345678Z'))
error(lambda: a.Direccion('Mayor', 'Salamanca', '3700A'))
h = a.Hotel('Central', 'Mayor', 'Salamanca', '37001')
r = a.Habitacion('H-101', 50, 2)
h.agregar(r)
error(lambda: h.agregar(r))
error(lambda: a.Tarjeta('4123456789012345', 'Ana', '1234'))
error(lambda: a.Tarjeta('4123456789012346', 'Ana', '123'))
error(lambda: a.Transferencia('ES' + '1' * 21 + 'A'))
error(lambda: a.PagoEfectivo().pagar(301))
with TemporaryDirectory() as carpeta:
    au = a.Auditoria(Path(carpeta) / 'log.txt')
    error(lambda: au.escribir('fuera'), RuntimeError)
    c = a.Cliente('Ana', '12345678Z', 500)
    t = a.Tarjeta('4123456789012346', 'Ana', '1234')
    with au:
        g = a.GestorReservas(h, au)
        error(lambda: g.reservar('H-101', c, t, 0, 1))
        error(lambda: g.reservar('H-101', c, a.PagoEfectivo(), 7, 1))
        assert c.saldo == 500 and r.disponible
        g.reservar('H-101', c, t, 7, 1)
        assert c.saldo == 185
        error(lambda: h.eliminar('H-101'))
    def fallo():
        with au:
            raise ValueError('Prueba')
    error(fallo)
    assert au.archivo.closed
print('19 casos superados y comprobación extra de pago fallido')
