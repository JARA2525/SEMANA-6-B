class Inventario:
    def __init__(self):
        self.dispositivos = []

    def agregar_dispositivo(self, dispositivo):
        self.dispositivos.append(dispositivo)

    def mostrar_dispositivos(self):
        for d in self.dispositivos:
            print(d.descripcion())
