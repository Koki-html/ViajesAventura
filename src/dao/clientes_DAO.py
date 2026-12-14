from src.connector.db import connect_to_database


class ClientesDAO:
    def __init__(self):
        self.connection = connect_to_database()
        self.cursor = self.connection.cursor(dictionary=True)

    def get_all_clients(self):
        query = "SELECT * FROM clientes"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def get_client_by_id(self, client_id):
        query = "SELECT * FROM clientes WHERE id = %s"
        self.cursor.execute(query, (client_id,))
        return self.cursor.fetchone()

    def create_client(self, name, email, phone):
        query = (
            "INSERT INTO clientes (nombre, correo, telefono) "
            "VALUES (%s, %s, %s)"
        )
        self.cursor.execute(query, (name, email, phone))
        self.connection.commit()
        return self.cursor.lastrowid

    def update_client(self, client_id, name=None, email=None, phone=None):
        updates = []
        params = []

        if name is not None:
            updates.append("nombre = %s")
            params.append(name)

        if email is not None:
            updates.append("correo = %s")
            params.append(email)

        if phone is not None:
            updates.append("telefono = %s")
            params.append(phone)

        if not updates:
            return False

        params.append(client_id)
        query = f"UPDATE clientes SET {', '.join(updates)} WHERE id = %s"
        self.cursor.execute(query, tuple(params))
        self.connection.commit()
        return self.cursor.rowcount > 0

    def delete_client(self, client_id):
        query = "DELETE FROM clientes WHERE id = %s"
        self.cursor.execute(query, (client_id,))
        self.connection.commit()
        return self.cursor.rowcount > 0

    def __del__(self):
        self.cursor.close()
        self.connection.close()