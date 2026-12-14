from src.connector.db import connect_to_database
from src.models.usuario import Usuario


class UsuariosDAO:
    def __init__(self):
        self.connection = connect_to_database()
        self.cursor = self.connection.cursor(dictionary=True)

    def _row_to_user(self, row):
        if row is None:
            return None

        return Usuario(
            nombre=row["nombre"],
            contrasena=row["contraseña"],
            correo=row["correo"],
            rol=row["rol"],
            id=row["id"],
        )

    def get_all_users(self):
        query = "SELECT * FROM usuarios"
        self.cursor.execute(query)
        rows = self.cursor.fetchall()
        return [self._row_to_user(row) for row in rows]

    def get_user_by_id(self, user_id):
        query = "SELECT * FROM usuarios WHERE id = %s"
        self.cursor.execute(query, (user_id,))
        return self._row_to_user(self.cursor.fetchone())

    def get_user_by_email(self, correo):
        query = "SELECT * FROM usuarios WHERE correo = %s"
        self.cursor.execute(query, (correo,))
        return self._row_to_user(self.cursor.fetchone())

    def create_user(self, user):
        query = (
            "INSERT INTO usuarios (nombre, `contraseña`, correo, rol) "
            "VALUES (%s, %s, %s, %s)"
        )
        self.cursor.execute(
            query,
            (user.nombre, user.contrasena, user.correo, user.rol),
        )
        self.connection.commit()
        user.id = self.cursor.lastrowid
        return user

    def update_user(self, user):
        query = (
            "UPDATE usuarios "
            "SET nombre = %s, `contraseña` = %s, correo = %s, rol = %s "
            "WHERE id = %s"
        )
        self.cursor.execute(
            query,
            (
                user.nombre,
                user.contrasena,
                user.correo,
                user.rol,
                user.id,
            ),
        )
        self.connection.commit()
        return self.cursor.rowcount > 0

    def delete_user(self, user_id):
        query = "DELETE FROM usuarios WHERE id = %s"
        self.cursor.execute(query, (user_id,))
        self.connection.commit()
        return self.cursor.rowcount > 0

    def __del__(self):
        self.cursor.close()
        self.connection.close()