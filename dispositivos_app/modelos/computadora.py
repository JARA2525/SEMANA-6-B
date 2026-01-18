from modelos.dispositivo import Dispositivo

class Computadora(Dispositivo):
    def __init__(self, marca, modelo, precio, ram):
        super().__init__(marca, modelo, precio)
        self.ram = ram

    def descripcion(self):
        return f"Computadora {self.get_marca()} con {self.ram}GB de RAM"
