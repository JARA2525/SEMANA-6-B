from modelos.computadora import Computadora
from modelos.telefono import Telefono
from servicios.inventario import Inventario  # <- coincide EXACTO

inventario = Inventario()

pc = Computadora("Dell", "Inspiron", 800, 16)
tel = Telefono("Samsung", "A10", 300, "0999999999")

inventario.agregar_dispositivo(pc)
inventario.agregar_dispositivo(tel)

inventario.mostrar_dispositivos()
from modelos.computadora import Computadora
from modelos.telefono import Telefono
from servicios.inventario import Inventario  # <- coincide EXACTO

inventario = Inventario()

pc = Computadora("Dell", "Inspiron", 800, 16)
tel = Telefono("Samsung", "A10", 300, "0999999999")

inventario.agregar_dispositivo(pc)
inventario.agregar_dispositivo(tel)

inventario.mostrar_dispositivos()
