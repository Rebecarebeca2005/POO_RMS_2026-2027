class Auditoria:
    def __init__(self, ruta):
        self.ruta = ruta
        self.archivo = None

    def __enter__(self):
        self.archivo = open(self.ruta, "a", encoding="utf-8")
        return self

    def escribir(self, mensaje):
        self.archivo.write(mensaje + "\n")
        self.archivo.flush()

    def __exit__(self, exc_type, exc, tb):
        self.archivo.close()
        return False

    def __del__(self):
        if self.archivo is not None:
            if not self.archivo.closed:
                print("Advertencia: archivo sin cerrar")