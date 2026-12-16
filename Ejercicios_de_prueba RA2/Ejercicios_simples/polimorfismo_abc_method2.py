from abc import ABC, abstractmethod


class Figura(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def area(self):
        pass

class Cuadrado(Figura):
    def __init__(self, lado):
        super().__init__()
        self.lado = lado

    def area(self):
        return self.lado * self.lado

class Rectangulo(Figura):
    def __init__(self, base, altura):
        super().__init__()
        self.base = base
        self.altura = altura
        

    def area(self):
        return self.base * self.altura

class Triangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
       return self.base * self.altura / 2

c = Cuadrado(5)
r = Rectangulo(4, 3)
t = Triangulo(6, 4)

figuras = [c, r, t]

for F in figuras:
    print(F.area())