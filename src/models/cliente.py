class Cliente:
    def __init__(self, nombre, correo, telefono, id=None):
        self.id = id
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono