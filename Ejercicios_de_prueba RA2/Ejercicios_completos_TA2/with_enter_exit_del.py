class Registro:
    def __init__(self, nombre_archivo):
        self.nombre_archivo = nombre_archivo
        self.archivo = None

    def __enter__(self):
        self.archivo = open(self.nombre_archivo, "a", encoding="utf-8")
        print("Archivo abierto")
        return self
    
    def escribir(self, mensaje):
        self.archivo.write(mensaje + "\n")
        print(f"Registrado: {mensaje}")

    def __exit__(self, exc_type, exc, tb):
        self.archivo.close()
        print("Archivo cerrado")
        return False

def __del__(self):
    if getattr(self, "archivo", None) is not None:
        if not self.archivo.closed:
            print("Advertencia: el archivo sigue abierto")

try:
    with Registro("registro.txt") as r:
        r.escribir("Inicio de actividad")
        raise ValueError("Ha ocurrido un error")

except ValueError as e:
    print(e)

print("Fin del programa")  
