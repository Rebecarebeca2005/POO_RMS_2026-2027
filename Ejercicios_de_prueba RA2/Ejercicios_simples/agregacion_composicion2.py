class Libro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
    def mostrar_info(self):
        return f"{self.titulo} | {self.autor}"

class Direccion:
    def __init__(self, calle, ciudad):
        self.calle = calle
        self.ciudad = ciudad
    def mostrar_info(self):
        return f"{self.calle} | {self.ciudad}"

class Biblioteca:
    def __init__(self, nombre, calle, ciudad):
        self.nombre = nombre
        self.libros = []
        self.direccion = Direccion(calle, ciudad)

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def listar_libros(self):
        for L in self.libros:
            print(L.mostrar_info())

    def mostrar_direccion(self):
        print(self.direccion.mostrar_info())

l1 = Libro("Harry Potter", "J.K. Rowling")
l2 = Libro("El Hobbit", "Tolkien")

b = Biblioteca("Biblioteca Central", "Calle Mayor", "Salamanca")

b.agregar_libro(l1)
b.agregar_libro(l2)

b.listar_libros()
b.mostrar_direccion()