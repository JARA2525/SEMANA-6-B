class Dispositivo:
    def __init__(self, marca, modelo, precio):
        self.__marca = marca      # atributo privado
        self.__modelo = modelo
        self.__precio = precio

    # Getters (encapsulación)
    def get_marca(self):
        return self.__marca

    def get_modelo(self):
        return self.__modelo

    def get_precio(self):
        return self.__precio

    # Método que será sobrescrito (polimorfismo)
    def descripcion(self):
        return "Dispositivo electrónico"
