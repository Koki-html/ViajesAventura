import mysql.connector

from src.connector.db import connect_to_database


class PaquetesDestinosDAO:
    def __init__(self):
        self.connection = connect_to_database()
        self.cursor = self.connection.cursor(dictionary=True)

    def get_all_package_destinations(self):
        query = "SELECT * FROM paquetes_destinos"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def get_destinations_for_package(self, package_id):
        query = (
            "SELECT destinos.* FROM destinos "
            "JOIN paquetes_destinos "
            "ON paquetes_destinos.destino_id = destinos.id "
            "WHERE paquetes_destinos.paquete_id = %s"
        )
        self.cursor.execute(query, (package_id,))
        return self.cursor.fetchall()

    def add_destination_to_package(self, package_id, destination_id):
        query = (
            "INSERT INTO paquetes_destinos (paquete_id, destino_id) "
            "VALUES (%s, %s)"
        )
        self.cursor.execute(query, (package_id, destination_id))
        self.connection.commit()
        return self.cursor.rowcount > 0

    def update_package_destination(
        self, package_id, old_destination_id, new_destination_id
    ):
        query = (
            "UPDATE paquetes_destinos SET destino_id = %s "
            "WHERE paquete_id = %s AND destino_id = %s"
        )
        self.cursor.execute(
            query,
            (new_destination_id, package_id, old_destination_id),
        )
        self.connection.commit()
        return self.cursor.rowcount > 0

    def remove_destination_from_package(self, package_id, destination_id):
        query = (
            "DELETE FROM paquetes_destinos "
            "WHERE paquete_id = %s AND destino_id = %s"
        )
        self.cursor.execute(query, (package_id, destination_id))
        self.connection.commit()
        return self.cursor.rowcount > 0

    def replace_destinations_for_package(self, package_id, destination_ids):
        try:
            self.cursor.execute(
                "DELETE FROM paquetes_destinos WHERE paquete_id = %s",
                (package_id,),
            )
            for destination_id in destination_ids:
                self.cursor.execute(
                    "INSERT INTO paquetes_destinos (paquete_id, destino_id) "
                    "VALUES (%s, %s)",
                    (package_id, destination_id),
                )
            self.connection.commit()
        except mysql.connector.Error:
            self.connection.rollback()
            raise

    def __del__(self):
        self.cursor.close()
        self.connection.close()