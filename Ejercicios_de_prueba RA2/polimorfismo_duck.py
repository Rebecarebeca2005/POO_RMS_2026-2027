class Tarjeta:
    def pagar(self, importe):
        return f"Tarjeta: {importe}"
    
class Efectivo:
    def pagar(self, importe):
        return f"Efectivo: {importe}"
    
def cobrar(metodo, importe):
        return metodo.pagar(importe)
    
for metodo in [Tarjeta(), Efectivo()]:
    print(cobrar(metodo, 10))