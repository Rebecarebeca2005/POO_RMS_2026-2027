class Vehiculo:
    def __init__(self, codigo, marca, precio_dia):
        if not codigo.strip():
            raise ValueError("Codigo vacío")
        if not marca.strip():
            raise ValueError("Marca vacío")
        
        self.codigo = codigo
        self.marca = marca
        self.precio_dia = precio_dia
        self.disponible = True

    @property
    def precio_dia(self):
            return self._precio_dia
        
    @precio_dia.setter
    def precio_dia(self, valor):
            if valor < 0:
                raise ValueError("Salgo negativo")
            self._precio_dia = valor

    def mostrar_info(self):
            return f"{self.codigo} | {self.marca} | {self.precio_dia}"

    @classmethod
    def from_dict(cls, d):
            return cls(d["codigo"], d["marca"], d["precio_dia"])

class Coche(Vehiculo):
    def __init__(self, codigo, marca, precio_dia, plazas):
        super().__init__(codigo, marca, precio_dia)
    
        if type(plazas) is not int or plazas <= 0:
            raise ValueError("Plazas inválidas")
        self.plazas = plazas

    def mostrar_info(self):
        return super().mostrar_info() + f" | {self.plazas} plazas"

    @classmethod
    def from_dict(cls, d):
        return cls(d["codigo"], d["marca"], d["precio_dia"], d["plazas"])

class Cliente:
    def __init__(self, nombre, saldo):
        if not nombre.strip():
            raise ValueError("Nombre vacío")

        self.nombre = nombre
        self.saldo = saldo

    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valor):
        if valor < 0:
            raise ValueError("No puede ser negativo")
        self._saldo = valor

    @classmethod
    def from_dict(cls, d):
        return cls(d["nombre"], d["saldo"])

class Direccion:
    def __init__(self, calle, ciudad):
        self.calle = calle
        self.ciudad = ciudad

class Agencia:
    def __init__(self, nombre, calle, ciudad):
        self.nombre = nombre
        self.direccion = Direccion(calle, ciudad)
        self.vehiculos = []

    def buscar(self, codigo):
        for v in self.vehiculos:
            if v.codigo == codigo.strip().upper():
                return v
        return None

    def agregar(self, vehiculo):
        if not isinstance(vehiculo, Vehiculo):
            raise ValueError("Vehiculo inválido") 
        if self.buscar(vehiculo.codigo) is not None:
            raise ValueError("Codigo duplicado")
        self.vehiculos.append(vehiculo)

    
        


    

        
            

    