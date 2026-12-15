class Producto:
    def __init__(self, nombre: str, precio: float, stock: int):

        self.nombre = nombre
        self.precio = precio
        self.stock = stock

        @property
        def precio(self):
            return self.__precio

        @precio.setter
        def precio(self, valor):
            if valor < 0:
                raise ValueError("El precio no puede ser negativo")
            self.__precio = valor

        @property
        def stock(self):
            return self.__stock

        @stock.setter
        def stock(self, valor):
            if valor < 0:
                raise ValueError("El stock no puede ser negativo")
            self.__stock = valor
            
    @property
    def valor_total(self):
        return self.__precio * self.__stock

    def mostrar_info(self):
        return f"{self.nombre} | {self.precio} | {self.stock} | {self.valor_total}"



