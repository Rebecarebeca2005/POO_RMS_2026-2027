class Material:
    def __init__(self, titulo):
        self.titulo = titulo

    def descripcion(self):
        return self.titulo

class Libro(Material):
    def __init__(self, titulo, autor):
        super().__init__(titulo)
        self.autor = autor
    
    def descripcion(self):
        base = super().descripcion()
        return f"{base} - {self.autor}"
    
libro = Libro("1951", "Orwell")
print(libro.descripcion())