class Registro:
    def __init__(self, ruta):
        self.ruta = ruta
        self._fichero = None

    def __enter__(self):
        self._fichero = open(self.ruta, "a",encoding="utf-8")
        return self

    def escribir(self, mensaje):
        self._fichero.write(mensaje + "\n")

    def __exit__(self, exc_type, exc, tb):
        self._fichero.close()
        self._fichero = None
        return False

    def __del__(self):
        if getattr(self, "_fichero", None) is not None:
            print("Aviso: recurso sin cerrar")

with Registro("log.txt") as r:
    r.escribir("Pago realizado")
