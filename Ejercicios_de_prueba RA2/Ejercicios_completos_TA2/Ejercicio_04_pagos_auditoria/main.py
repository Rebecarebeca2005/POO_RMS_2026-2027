"""Punto de entrada y demostración del sistema de pagos."""

import pagos_app as app


def main() -> None:
    """Crea una cuenta, realiza tres pagos y muestra el saldo final."""

    cuenta = app.Cuenta.from_dict({
        "titular": "Rebeca",
        "saldo": 100,
    })

    tarjeta = app.Tarjeta("1234567890123456", "Rebeca")
    transferencia = app.Transferencia("ES001234567890")
    efectivo = app.PagoEfectivo()

    # Los pagos se registran mientras el fichero está abierto.
    with app.Auditoria("log.txt") as auditoria:

        procesador = app.ProcesadorPagos(cuenta, auditoria)

        print(procesador.cobrar(tarjeta, 30))
        print(procesador.cobrar(transferencia, 20))
        print(procesador.cobrar(efectivo, 10))

    print(f"Saldo final: {cuenta.saldo} €")


if __name__ == "__main__":
    main()