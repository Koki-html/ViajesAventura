class Paquete:
    def __init__(self, nombre, descripcion, precio, id=None, destinos=None):

        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio
        self.destinos = list(destinos) if destinos is not None else []