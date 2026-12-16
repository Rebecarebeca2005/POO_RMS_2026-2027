from abc import ABC, abstractmethod


class Notificacion(ABC):

    def __init__(self, destinatario):
        self.destinatario = destinatario

    @abstractmethod
    def enviar(self, mensaje):
        pass


class Email(Notificacion):

    def enviar(self, mensaje):
        return f"Email enviado a {self.destinatario}: {mensaje}"


class SMS(Notificacion):

    def enviar(self, mensaje):
        return f"SMS enviado a {self.destinatario}: {mensaje}"


class WhatsApp:

    def __init__(self, destinatario):
        self.destinatario = destinatario

    def enviar(self, mensaje):
        return f"WhatsApp enviado a {self.destinatario}: {mensaje}"


class GestorNotificaciones:

    def __init__(self):
        self.notificaciones = []

    def agregar(self, notificacion):
        self.notificaciones.append(notificacion)

    def enviar_todas(self, mensaje):
        for N in self.notificaciones:
            print(N.enviar(mensaje))


e = Email("ana@gmail.com")
s = SMS("612345678")
w = WhatsApp("698765432")

gestor = GestorNotificaciones()

gestor.agregar(e)
gestor.agregar(s)
gestor.agregar(w)

gestor.enviar_todas("Hola")