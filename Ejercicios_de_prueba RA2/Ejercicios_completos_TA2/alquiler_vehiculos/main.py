import alquiler_app as app
from pathlib import Path

def main():
    cliente = app.Cliente.from_dict({"nombre": "ana", "saldo": 200})
    coche = app.Coche.from_dict({"codigo": "C1", "marca": "seat", "precio_dia": 50, "plazas": 5})

    agencia = app.Agencia("Centro", "Mayor", "Salamanca")
    agencia.agregar(coche)
    ruta = Path(__file__).resolve().parent / "log.txt"

    with app.Auditoria(ruta) as auditoria:
        gestor = app.GestorAlquiler(agencia, auditoria)
        print(gestor.alquilar("C1", cliente, app.Descuento(), 2))
        try:
            gestor.alquilar("C1", cliente, app.Normal(), 1)
        except ValueError as e:
            print(e)
        gestor.devolver("C1")
        print(gestor.alquilar("C1", cliente, app.FinDeSemana(), 1))
    print(f"Saldo: {cliente.saldo: .2f}")
    print(auditoria.archivo.closed)

if __name__ == "__main__":
    main()