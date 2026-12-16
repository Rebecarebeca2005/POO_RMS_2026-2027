class Animal:
    def sonido(self):
        return "..."

class Perro(Animal):
    def sonido(self):
        return "Guau"

class Motor:
    pass

class Coche:
    def __init__(self):
        self.motor = Motor()

class Veterinaria:
    def __init__(self):
        self.animales = []

    def agregar(self, animal):
        self.animales.append(animal)

vet = Veterinaria()
vet.agregar(Perro())