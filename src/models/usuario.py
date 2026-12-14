class Usuario:
    def __init__(self, nombre, contrasena, correo, rol="Agente", id=None):
        self.id = id
        self.nombre = nombre
        self.contrasena = contrasena
        self.correo = correo
        self.rol = rol