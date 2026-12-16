from abc import ABC, abstractmethod

class Tarifa(ABC):
    @abstractmethod
    def calcular(self, precio_dia, dias):
        pass

class Normal(Tarifa):
    def calcular(self, precio_dia, dias):
         return precio_dia * dias

class Descuento(Tarifa):
    def calcular(self, precio_dia, dias):
        return round(precio_dia * dias * 0.9, 2)

class FinDeSemana:
    def calcular(self, precio_dia, dias):
     return round(precio_dia * dias * 0.8, 2)   

           

