"""Pruebas manuales de validación y gestión de recursos."""

import pagos_app as app


def main() -> None:
    """Ejecuta diferentes pruebas manuales del sistema."""

    # Prueba de titular vacío.
    try:
        app.Cuenta("", 100)
    except ValueError as error:
        print("CP02:", error)

    # Prueba de titular incorrecto.
    try:
        app.Cuenta(123, 100)
    except TypeError as error:
        print("CP03:", error)

    # Prueba de saldo negativo.
    try:
        app.Cuenta("Rebeca", -100)
    except ValueError as error:
        print("CP04:", error)

    # Prueba de crédito negativo.
    try:
        app.CuentaPremium("Rebeca", 100, -500)
    except ValueError as error:
        print("CP07:", error)

    cuenta = app.Cuenta("Rebeca", 100)
    efectivo = app.PagoEfectivo()

    with app.Auditoria("log_pruebas.txt") as auditoria:

        procesador = app.ProcesadorPagos(cuenta, auditoria)

        # Prueba de importe negativo.
        try:
            procesador.cobrar(efectivo, -20)
        except ValueError as error:
            print("CP11:", error)

        # Prueba de saldo insuficiente.
        try:
            procesador.cobrar(efectivo, 200)
        except ValueError as error:
            print("CP12:", error)

    # Comprobación del cierre del fichero.
    print("CP15 - Fichero cerrado:", auditoria.archivo.closed)

    # Comprobación del cierre ante una excepción.
    try:
        with app.Auditoria("log_pruebas.txt") as auditoria:
            raise ValueError("Error de prueba")
    except ValueError as error:
        print("CP16:", error)

    print("CP16 - Fichero cerrado:", auditoria.archivo.closed)


if __name__ == "__main__":
    main()