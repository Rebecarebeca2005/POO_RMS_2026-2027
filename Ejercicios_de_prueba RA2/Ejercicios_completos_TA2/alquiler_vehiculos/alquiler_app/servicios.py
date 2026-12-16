from .modelos import Agencia
from .auditoria import Auditoria

class GestorAlquiler:
    def __init__(self, agencia: Agencia, auditoria: Auditoria):
        self.agencia = agencia
        self.auditoria = auditoria

    def alquilar(self, codigo, cliente, tarifa, dias):
        if type(dias) is not int or dias <= 0:
            raise ValueError("Dias inválidos")
        
        v = self.agencia.buscar(codigo)
        if v is None:
            raise ValueError("No existe")
        
        if not v.disponible:
            raise ValueError("No disponible")
        
        coste = tarifa.calcular(v.precio_dia, dias)
        if coste <= 0:
            raise ValueError("Coste inválido")
        
        if coste > cliente.saldo:
            raise ValueError("Saldo insuficiente")
        
        cliente.saldo -= coste
        v.disponible = False

        mensaje = f"Alquiler {v.codigo}: {coste:.2f} euros"
        self.auditoria.escribir(mensaje)
        return mensaje

    def devolver(self, codigo):
            v = self.agencia.buscar(codigo)
            if v is None:
                raise ValueError("No existe")
            
            if v.disponible:
                raise ValueError("No está alquilado")
            v.disponible = True

            self.auditoria.escribir(f"Devolución {v.codigo}")

        