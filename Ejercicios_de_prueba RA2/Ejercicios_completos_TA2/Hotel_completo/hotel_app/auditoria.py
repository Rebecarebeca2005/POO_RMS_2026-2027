class Auditoria:
    def __init__(self, ruta):
        self.ruta = ruta
        self.archivo = None

    def __enter__(self):
        self.archivo = open(self.ruta, 'a', encoding='utf-8')
        return self

    def escribir(self, mensaje):
        if self.archivo is None or self.archivo.closed:
            raise RuntimeError('Archivo no abierto')
        self.archivo.write(mensaje + '\n')
        self.archivo.flush()

    def __exit__(self, exc_type, exc, tb):
        self.archivo.close()
        return False

    def __del__(self):
        f = getattr(self, 'archivo', None)
        if f is not None and not f.closed:
            print('Aviso: archivo abierto')
