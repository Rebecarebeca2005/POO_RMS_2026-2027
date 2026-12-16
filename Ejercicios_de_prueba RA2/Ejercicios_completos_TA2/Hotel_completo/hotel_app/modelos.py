class Habitacion:
    def __init__(self, codigo, precio_noche, capacidad):
        if not isinstance(codigo, str):
            raise ValueError('Código inválido')
        codigo = codigo.strip().upper()
        if (len(codigo) != 5 or not codigo.startswith('H-')
                or not codigo[2:].isascii() or not codigo[2:].isdigit()):
            raise ValueError('Código inválido')
        if type(capacidad) is not int or not 1 <= capacidad <= 6:
            raise ValueError('Capacidad inválida')
        self.codigo = codigo
        self.precio_noche = precio_noche
        self.capacidad = capacidad
        self.disponible = True

    @property
    def precio_noche(self):
        return self.__precio_noche

    @precio_noche.setter
    def precio_noche(self, valor):
        if valor <= 0:
            raise ValueError('Precio inválido')
        self.__precio_noche = valor

    @property
    def precio_final(self):
        return self.precio_noche

    def mostrar_info(self):
        return f'{self.codigo} | {self.precio_noche} | {self.capacidad} | {self.disponible}'

    def ocupar(self):
        if not self.disponible:
            raise ValueError('Habitación ocupada')
        self.disponible = False

    def liberar(self):
        if self.disponible:
            raise ValueError('Habitación ya disponible')
        self.disponible = True

    @classmethod
    def from_dict(cls, datos):
        return cls(datos['codigo'], datos['precio_noche'], datos['capacidad'])

    def __str__(self):
        return self.mostrar_info()


class Suite(Habitacion):
    def __init__(self, codigo, precio_noche, capacidad, suplemento):
        super().__init__(codigo, precio_noche, capacidad)
        if suplemento < 0:
            raise ValueError('Suplemento negativo')
        self.suplemento = suplemento

    @property
    def precio_final(self):
        return self.precio_noche + self.suplemento

    def mostrar_info(self):
        return super().mostrar_info() + f' | Suplemento: {self.suplemento}'

    @classmethod
    def from_dict(cls, datos):
        return cls(datos['codigo'], datos['precio_noche'],
                   datos['capacidad'], datos['suplemento'])


class Cliente:
    def __init__(self, nombre, dni, saldo):
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError('Nombre inválido')
        if not isinstance(dni, str):
            raise ValueError('DNI inválido')
        dni = dni.strip().upper()
        if (len(dni) != 9 or not dni[:8].isascii()
                or not dni[:8].isdigit() or not 'A' <= dni[-1] <= 'Z'):
            raise ValueError('DNI inválido')
        self.nombre = nombre.strip()
        self.dni = dni
        self.saldo = saldo

    @property
    def saldo(self):
        return self.__saldo

    @saldo.setter
    def saldo(self, valor):
        if valor < 0:
            raise ValueError('Saldo negativo')
        self.__saldo = valor

    @classmethod
    def from_dict(cls, datos):
        return cls(datos['nombre'], datos['dni'], datos['saldo'])

    @classmethod
    def from_string(cls, texto):
        partes = texto.split(';')
        if len(partes) != 3:
            raise ValueError('Se requieren tres campos')
        return cls(partes[0], partes[1], float(partes[2]))


class Direccion:
    def __init__(self, calle, ciudad, codigo_postal):
        if (not isinstance(codigo_postal, str) or len(codigo_postal) != 5
                or not codigo_postal.isascii() or not codigo_postal.isdigit()):
            raise ValueError('Código postal inválido')
        self.calle = calle
        self.ciudad = ciudad
        self.codigo_postal = codigo_postal

    def mostrar_info(self):
        return f'{self.calle}, {self.ciudad}, {self.codigo_postal}'


class Hotel:
    def __init__(self, nombre, calle, ciudad, codigo_postal):
        self.nombre = nombre
        self.direccion = Direccion(calle, ciudad, codigo_postal)
        self.habitaciones = []

    def agregar(self, habitacion):
        if not isinstance(habitacion, Habitacion):
            raise ValueError('Habitación inválida')
        if self.buscar(habitacion.codigo) is not None:
            raise ValueError('Código duplicado')
        self.habitaciones.append(habitacion)

    def buscar(self, codigo):
        for h in self.habitaciones:
            if h.codigo == codigo.strip().upper():
                return h
        return None

    def listar_disponibles(self):
        return [h for h in self.habitaciones if h.disponible]

    def contar_ocupadas(self):
        return sum(1 for h in self.habitaciones if not h.disponible)

    def eliminar(self, codigo):
        h = self.buscar(codigo)
        if h is None or not h.disponible:
            raise ValueError('No se puede eliminar')
        self.habitaciones.remove(h)
