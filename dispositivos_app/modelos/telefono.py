from modelos.dispositivo import Dispositivo

class Telefono(Dispositivo):
    def __init__(self, marca, modelo, precio, numero):
        super().__init__(marca, modelo, precio)
        self.numero = numero

    def descripcion(self):
        return f"Teléfono {self.get_marca()} - Número: {self.numero}"
