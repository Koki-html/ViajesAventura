from src.connector.db import connect_to_database


class HistorialDAO:
    def __init__(self):
        self.connection = connect_to_database()
        self.cursor = self.connection.cursor(dictionary=True)

    def get_all_accesses(self):
        query = (
            "SELECT historial_acceso.id, usuarios.nombre, usuarios.correo, "
            "historial_acceso.fecha_acceso "
            "FROM historial_acceso "
            "JOIN usuarios ON usuarios.id = historial_acceso.usuario_id "
            "ORDER BY historial_acceso.fecha_acceso DESC"
        )
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def get_access_by_id(self, access_id):
        query = (
            "SELECT historial_acceso.id, usuarios.nombre, usuarios.correo, "
            "historial_acceso.fecha_acceso "
            "FROM historial_acceso "
            "JOIN usuarios ON usuarios.id = historial_acceso.usuario_id "
            "WHERE historial_acceso.id = %s"
        )
        self.cursor.execute(query, (access_id,))
        return self.cursor.fetchone()

    def create_access_record(self, user_id):
        query = (
            "INSERT INTO historial_acceso (usuario_id) "
            "VALUES (%s)"
        )
        self.cursor.execute(query, (user_id,))
        self.connection.commit()
        return self.cursor.lastrowid

    def __del__(self):
        self.cursor.close()
        self.connection.close()
