from src.connector.db import connect_to_database


class DestinosDAO:
    def __init__(self):
        self.connection = connect_to_database()
        self.cursor = self.connection.cursor(dictionary=True)

    def get_all_destinations(self):
        query = "SELECT * FROM destinos"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def get_destination_by_id(self, destination_id):
        query = "SELECT * FROM destinos WHERE id = %s"
        self.cursor.execute(query, (destination_id,))
        return self.cursor.fetchone()

    def create_destination(self, name, description, price):
        query = (
            "INSERT INTO destinos (nombre, descripcion, precio) "
            "VALUES (%s, %s, %s)"
        )
        self.cursor.execute(query, (name, description, price))
        self.connection.commit()
        return self.cursor.lastrowid

    def update_destination(
        self, destination_id, name=None, description=None, price=None
    ):
        updates = []
        params = []

        if name is not None:
            updates.append("nombre = %s")
            params.append(name)

        if description is not None:
            updates.append("descripcion = %s")
            params.append(description)

        if price is not None:
            updates.append("precio = %s")
            params.append(price)

        if not updates:
            return False

        params.append(destination_id)
        query = f"UPDATE destinos SET {', '.join(updates)} WHERE id = %s"
        self.cursor.execute(query, tuple(params))
        self.connection.commit()
        return self.cursor.rowcount > 0

    def delete_destination(self, destination_id):
        query = "DELETE FROM destinos WHERE id = %s"
        self.cursor.execute(query, (destination_id,))
        self.connection.commit()
        return self.cursor.rowcount > 0

    def __del__(self):
        self.cursor.close()
        self.connection.close()