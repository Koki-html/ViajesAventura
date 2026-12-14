from src.connector.db import connect_to_database


class ReservasDAO:
    def __init__(self):
        self.connection = connect_to_database()
        self.cursor = self.connection.cursor(dictionary=True)

    def get_all_reservations(self):
        query = (
            "SELECT reservas.id, reservas.cliente_id, "
            "clientes.nombre AS cliente_nombre, reservas.paquete_id, "
            "paquetes.nombre AS paquete_nombre, reservas.fecha_reserva "
            "FROM reservas "
            "JOIN clientes ON clientes.id = reservas.cliente_id "
            "JOIN paquetes ON paquetes.id = reservas.paquete_id "
            "ORDER BY reservas.fecha_reserva DESC"
        )
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def get_reservation_by_id(self, reservation_id):
        query = "SELECT * FROM reservas WHERE id = %s"
        self.cursor.execute(query, (reservation_id,))
        return self.cursor.fetchone()

    def create_reservation(self, client_id, package_id):
        query = (
            "INSERT INTO reservas (cliente_id, paquete_id) "
            "VALUES (%s, %s)"
        )
        self.cursor.execute(query, (client_id, package_id))
        self.connection.commit()
        return self.cursor.lastrowid

    def update_reservation(
        self, reservation_id, client_id=None, package_id=None
    ):
        updates = []
        params = []

        if client_id is not None:
            updates.append("cliente_id = %s")
            params.append(client_id)

        if package_id is not None:
            updates.append("paquete_id = %s")
            params.append(package_id)

        if not updates:
            return False

        params.append(reservation_id)
        query = f"UPDATE reservas SET {', '.join(updates)} WHERE id = %s"
        self.cursor.execute(query, tuple(params))
        self.connection.commit()
        return self.cursor.rowcount > 0

    def delete_reservation(self, reservation_id):
        query = "DELETE FROM reservas WHERE id = %s"
        self.cursor.execute(query, (reservation_id,))
        self.connection.commit()
        return self.cursor.rowcount > 0

    def __del__(self):
        self.cursor.close()
        self.connection.close()