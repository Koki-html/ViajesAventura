class Reserva:
    def __init__(self, cliente_id, paquete_id, id=None, fecha_reserva=None):
        self.id = id
        self.cliente_id = cliente_id
        self.paquete_id = paquete_id
        self.fecha_reserva = fecha_reserva