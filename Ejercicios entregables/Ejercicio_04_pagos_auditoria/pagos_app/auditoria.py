"""Gestor de contexto para registrar las operaciones en un fichero."""

from types import TracebackType


class Auditoria:
    """Gestiona la apertura, escritura y cierre del fichero de log."""

    def __init__(self, ruta: str) -> None:
        """Inicializa la ruta del fichero de auditoría."""

        self.ruta = ruta
        self.archivo = None

    def __enter__(self) -> "Auditoria":
        """Abre el fichero en modo añadir y devuelve el gestor."""

        self.archivo = open(self.ruta, "a", encoding="utf-8")
        return self

    def escribir(self, mensaje: str) -> None:
        """Escribe un mensaje en el fichero de auditoría."""

        self.archivo.write(mensaje + "\n")
        self.archivo.flush()

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> bool:
        """Cierra el fichero sin suprimir posibles excepciones."""

        self.archivo.close()
        return False

    def __del__(self) -> None:
        """Muestra una advertencia si el fichero sigue abierto."""

        if self.archivo is not None:
            if not self.archivo.closed:
                print("Advertencia: archivo sin cerrar")