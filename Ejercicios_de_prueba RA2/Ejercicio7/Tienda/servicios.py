from .modelos import Producto

class Tienda:

    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        if not isinstance(producto, Producto):
            raise TypeError("Debe ser un producto")

        self.productos.append(producto)

    def listar_productos(self):
        for p in self.productos:
            print(p.mostrar_info())

    def calcular_total(self):
        total = 0

        for p in self.productos:
            total += p.precio

        return total