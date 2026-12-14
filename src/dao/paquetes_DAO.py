import mysql.connector

from src.connector.db import connect_to_database


class PaquetesDAO:
    def __init__(self):
        self.connection = connect_to_database()
        self.cursor = self.connection.cursor(dictionary=True)

    def get_all_packages(self):
        query = "SELECT * FROM paquetes"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def get_package_by_id(self, package_id):
        query = "SELECT * FROM paquetes WHERE id = %s"
        self.cursor.execute(query, (package_id,))
        return self.cursor.fetchone()

    def create_package(self, name, description, price):
        query = (
            "INSERT INTO paquetes (nombre, descripcion, precio) "
            "VALUES (%s, %s, %s)"
        )
        self.cursor.execute(query, (name, description, price))
        self.connection.commit()
        return self.cursor.lastrowid

    def update_package(
        self, package_id, name=None, description=None, price=None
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

        params.append(package_id)
        query = f"UPDATE paquetes SET {', '.join(updates)} WHERE id = %s"
        self.cursor.execute(query, tuple(params))
        self.connection.commit()
        return self.cursor.rowcount > 0

    def delete_package(self, package_id):
        try:
            self.cursor.execute(
                "DELETE FROM paquetes_destinos WHERE paquete_id = %s",
                (package_id,),
            )
            self.cursor.execute(
                "DELETE FROM paquetes WHERE id = %s",
                (package_id,),
            )
            deleted = self.cursor.rowcount > 0
            self.connection.commit()
            return deleted
        except mysql.connector.Error:
            self.connection.rollback()
            raise

    def __del__(self):
        self.cursor.close()
        self.connection.close()